# Shared seed operations. Tokens and credentials must never be written to output.
Add-Type -AssemblyName System.Net.Http

function Invoke-DemoSeedRequest {
    param($Client, [string]$Method, [string]$Path, $Body, $Content, [switch]$RetryLogoutRateLimit)
    $request = New-Object Net.Http.HttpRequestMessage((New-Object Net.Http.HttpMethod($Method)), $Path)
    $response = $null
    try {
        if ($null -ne $Content) { $request.Content = $Content }
        elseif ($null -ne $Body) {
            $request.Content = New-Object Net.Http.StringContent(($Body | ConvertTo-Json -Depth 12 -Compress), [Text.Encoding]::UTF8, 'application/json')
        }
        try { $response = $Client.SendAsync($request).GetAwaiter().GetResult() }
        catch { throw ('Demo API request could not complete: ' + $Method + ' ' + $Path + '. No automatic POST retry was made; rerun to reconcile existing data.') }
        if ($RetryLogoutRateLimit -and [int]$response.StatusCode -eq 429 -and $Method -eq 'POST' -and $Path -eq '/api/v1/auth/logout') {
            $delay = 60
            if ($null -ne $response.Headers.RetryAfter -and $null -ne $response.Headers.RetryAfter.Delta) {
                $delay = [int][Math]::Ceiling($response.Headers.RetryAfter.Delta.TotalSeconds)
            }
            if ($delay -ge 1 -and $delay -le 60) {
                $response.Dispose(); $response=$null
                Write-Host ('Waiting ' + $delay + ' seconds for the authentication rate window before closing the seed session...')
                Start-Sleep -Seconds $delay
                # Logout is idempotent, and 429 confirms the command was not admitted.
                # Never retry an ambiguous upload/create or retry logout indefinitely.
                return Invoke-DemoSeedRequest -Client $Client -Method $Method -Path $Path -Body $Body
            }
        }
        $bytes = $response.Content.ReadAsByteArrayAsync().GetAwaiter().GetResult()
        $json = $null
        if ($response.Content.Headers.ContentType.MediaType -in @('application/json', 'application/problem+json')) {
            try { $json = [Text.Encoding]::UTF8.GetString($bytes) | ConvertFrom-Json -ErrorAction Stop }
            catch { throw ('Unexpected JSON response from the demo API: ' + $Method + ' ' + $Path + '. Response contents were not printed.') }
        }
        if (-not $response.IsSuccessStatusCode) {
            # Do not include response bodies, headers or input in diagnostic output.
            throw ('Demo API rejected ' + $Method + ' ' + $Path + ' (HTTP ' + [int]$response.StatusCode + '). Existing data was not reset.')
        }
        return [pscustomobject]@{ Status = [int]$response.StatusCode; Json = $json; Bytes = $bytes }
    }
    finally {
        if ($null -ne $response) { $response.Dispose() }
        $request.Dispose()
    }
}

function Open-DemoSeedSession([string]$Origin, [string]$Email, [string]$Password) {
    $uri = [Uri]$Origin
    if (-not $uri.IsLoopback -or $uri.Scheme -ne 'http' -or $uri.AbsolutePath -ne '/') {
        throw 'Seed logins must use the verified loopback demo origin.'
    }
    $handler = New-Object Net.Http.HttpClientHandler
    $handler.AllowAutoRedirect = $false
    $handler.UseProxy = $false
    $client = New-Object Net.Http.HttpClient($handler)
    $client.BaseAddress = $uri
    $client.Timeout = [TimeSpan]::FromSeconds(60)
    try {
        $login = (Invoke-DemoSeedRequest -Client $client -Method POST -Path '/api/v1/auth/login' -Body @{ email = $Email; password = $Password }).Json
        if (-not $login.accessToken -or -not $login.refreshToken -or -not $login.user.id) { throw 'Unexpected demo login response.' }
        $client.DefaultRequestHeaders.Authorization = New-Object Net.Http.Headers.AuthenticationHeaderValue('Bearer', $login.accessToken)
        return [pscustomobject]@{ Client = $client; RefreshToken = $login.refreshToken; User = $login.user }
    }
    catch { $client.Dispose(); throw }
}

function Close-DemoSeedSession($Session) {
    if ($null -eq $Session) { return }
    try { [void](Invoke-DemoSeedRequest -Client $Session.Client -Method POST -Path '/api/v1/auth/logout' -Body @{ refreshToken = $Session.RefreshToken } -RetryLogoutRateLimit) }
    catch { Write-Warning 'A seed verification session could not be logged out; it expires under the normal session policy.' }
    finally { $Session.Client.Dispose(); $Session.RefreshToken = $null }
}

function Get-DemoSeedPages($Client, [string]$Path) {
    $separator = if ($Path.Contains('?')) { '&' } else { '?' }
    for ($page = 1; $page -le 100; $page++) {
        $result = (Invoke-DemoSeedRequest -Client $Client -Method GET -Path ($Path + $separator + 'pageSize=50&page=' + $page)).Json
        if ($null -eq $result.items -or $null -eq $result.totalCount -or $result.totalCount -lt 0) { throw 'Unexpected paginated demo API response.' }
        foreach ($item in @($result.items)) { $item }
        if ($page * 50 -ge $result.totalCount) { return }
    }
    throw 'Unexpected seed lookup size. No unbounded lookup or write was attempted.'
}

function Get-DemoSeedDigest([byte[]]$Bytes) {
    $sha = [Security.Cryptography.SHA256]::Create()
    try { return ([BitConverter]::ToString($sha.ComputeHash($Bytes))).Replace('-', '').ToLowerInvariant() }
    finally { $sha.Dispose() }
}

function Ensure-DemoSeedComment($Session, [string]$TicketId, [string]$Text, [bool]$Internal) {
    $comments = @(Get-DemoSeedPages $Session.Client ('/api/v1/tickets/' + $TicketId + '/comments?isInternal=' + $Internal.ToString().ToLowerInvariant()))
    $existing = @($comments | Where-Object { $_.authorId -eq $Session.User.id -and $_.content -eq $Text })
    if ($existing.Count -gt 1) { throw 'Duplicate reserved demo comment found. Inspect before retrying.' }
    if ($existing.Count -eq 1) { return $existing[0] }
    return (Invoke-DemoSeedRequest -Client $Session.Client -Method POST -Path ('/api/v1/tickets/' + $TicketId + '/comments') -Body @{ content = $Text; isInternal = $Internal }).Json
}

function Ensure-DemoSeedAttachment {
    param($Session, [string]$TicketId, [string]$FileName, [string]$Mime, [byte[]]$Bytes, [string]$CommentId, [bool]$Internal)
    $path = '/api/v1/tickets/' + $TicketId + '/attachments'
    $lookup = $path + '?isInternal=' + $Internal.ToString().ToLowerInvariant()
    if ($CommentId) { $lookup += '&commentId=' + $CommentId }
    $existingAttachments = @(Get-DemoSeedPages $Session.Client $lookup | Where-Object {
        $_.fileName -eq $FileName -and $_.uploadedByUserId -eq $Session.User.id -and [string]$_.commentId -eq $CommentId
    })
    if ($existingAttachments.Count -gt 1) { throw 'Duplicate reserved demo attachment found. Inspect before retrying.' }
    if ($existingAttachments.Count -eq 1) { $attachment = $existingAttachments[0] }
    else {
        $multipart = New-Object Net.Http.MultipartFormDataContent
        $file = New-Object Net.Http.ByteArrayContent(, $Bytes)
        $file.Headers.ContentType = New-Object Net.Http.Headers.MediaTypeHeaderValue($Mime)
        $multipart.Add($file, 'file', $FileName)
        if ($CommentId) { $multipart.Add((New-Object Net.Http.StringContent($CommentId)), 'commentId') }
        else { $multipart.Add((New-Object Net.Http.StringContent($Internal.ToString().ToLowerInvariant())), 'isInternal') }
        $attachment = (Invoke-DemoSeedRequest -Client $Session.Client -Method POST -Path $path -Content $multipart).Json
    }
    $download = Invoke-DemoSeedRequest -Client $Session.Client -Method GET -Path ($path + '/' + $attachment.id + '/download')
    if ((Get-DemoSeedDigest $download.Bytes) -ne (Get-DemoSeedDigest $Bytes)) {
        throw 'Reserved demo attachment contents differ. Existing file was not overwritten.'
    }
    return $attachment
}

function Add-DemoSeedExtras([string]$Origin, [string]$Password) {
    $sessions = New-Object Collections.Generic.List[object]
    try {
        $admin = Open-DemoSeedSession $Origin 'admin@demo.helpdesk.example' $Password
        $sessions.Add($admin)
        $existingPolicies = @(Get-DemoSeedPages $admin.Client '/api/v1/admin/sla-policies')
        $policyIds = @()
        $targets = @(@(240,1440), @(120,480), @(30,180), @(15,60))
        foreach ($priority in 1..4) {
            $name = '[Demo deploy] SLA 24/7 - ' + @('Low','Normal','High','Urgent')[$priority - 1]
            $existing = @($existingPolicies | Where-Object { [int]$_.priority -eq $priority -and ($_.isActive -or $_.name -eq $name) })
            if ($existing.Count -gt 0) { $policyIds += $existing[0].id; continue }
            $policy = (Invoke-DemoSeedRequest -Client $admin.Client -Method POST -Path '/api/v1/admin/sla-policies' -Body @{
                name=$name; priority=$priority; firstResponseMinutes=$targets[$priority-1][0]; resolutionMinutes=$targets[$priority-1][1]
            }).Json
            $policyIds += $policy.id
        }
        $agent = Open-DemoSeedSession $Origin 'agent.it.1@demo.helpdesk.example' $Password
        $sessions.Add($agent)
        $tickets = @(Get-DemoSeedPages $agent.Client ('/api/v1/tickets?agentId=' + $agent.User.id))
        $ticket = $tickets | Where-Object { [int]$_.status -in @(1,2,3,7) -and $_.title.StartsWith('[Demo') } | Sort-Object createdAt -Descending | Select-Object -First 1
        if (-not $ticket) { throw 'No open demo Ticket assigned to the IT agent. No existing Ticket was reopened or reassigned.' }
        $requesterInfo = (Invoke-DemoSeedRequest -Client $admin.Client -Method GET -Path ('/api/v1/users/' + $ticket.requesterId)).Json
        if ($requesterInfo.email -notmatch '^requester\.\d{2}@demo\.helpdesk\.example$') { throw 'The selected requester is outside the reserved demo account set.' }
        $requester = Open-DemoSeedSession $Origin $requesterInfo.email $Password
        $sessions.Add($requester)
        $publicComment = Ensure-DemoSeedComment $requester $ticket.id '[Demo deploy v1] Public follow-up: attached a synthetic verification record. No real employee data.' $false
        $internalComment = Ensure-DemoSeedComment $agent $ticket.id '[Demo deploy v1] Internal lab note: synthetic support-team verification. Requesters must not receive this note or its attachment.' $true
        $utf8 = New-Object Text.UTF8Encoding($false)
        $attachments = @()
        $attachments += Ensure-DemoSeedAttachment -Session $agent -TicketId $ticket.id -FileName 'kiem-tra-vpn-demo.txt' -Mime 'text/plain' -Bytes $utf8.GetBytes('DEMO PUBLIC FILE. Check the approved VPN client, connectivity and error message. Never share passwords or OTPs.') -Internal $false
        $png = [Convert]::FromBase64String('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+a7xkAAAAASUVORK5CYII=')
        $attachments += Ensure-DemoSeedAttachment -Session $agent -TicketId $ticket.id -FileName 'anh-kiem-thu-demo.png' -Mime 'image/png' -Bytes $png -Internal $false
        $attachments += Ensure-DemoSeedAttachment -Session $requester -TicketId $ticket.id -FileName 'phan-hoi-nguoi-dung-demo.txt' -Mime 'text/plain' -Bytes $utf8.GetBytes('DEMO PUBLIC REQUESTER FILE. Lab retest record. All information is synthetic.') -CommentId $publicComment.id -Internal $false
        $privateBytes = $utf8.GetBytes('DEMO-DEPLOY-INTERNAL-ONLY. Synthetic diagnostic notes restricted to the current support-team scope.')
        $internalFile = Ensure-DemoSeedAttachment -Session $agent -TicketId $ticket.id -FileName 'ghi-chu-noi-bo-demo.txt' -Mime 'text/plain' -Bytes $privateBytes -CommentId $internalComment.id -Internal $true
        $attachments += $internalFile
        $visibleComments = @(Get-DemoSeedPages $requester.Client ('/api/v1/tickets/' + $ticket.id + '/comments'))
        $visibleFiles = @(Get-DemoSeedPages $requester.Client ('/api/v1/tickets/' + $ticket.id + '/attachments'))
        if (@($visibleComments | Where-Object isInternal).Count -or @($visibleFiles | Where-Object isInternal).Count) {
            throw 'Requester visibility verification failed.'
        }
        # A private attachment guessed by ID must be masked, including its bytes.
        foreach ($suffix in @('', '/download')) {
            $response = $requester.Client.GetAsync('/api/v1/tickets/' + $ticket.id + '/attachments/' + $internalFile.id + $suffix).GetAwaiter().GetResult()
            try { if ([int]$response.StatusCode -ne 404) { throw 'Internal attachment ACL verification failed.' } }
            finally { $response.Dispose() }
        }
        $knowledge = @(Get-DemoSeedPages $requester.Client '/api/v1/public/knowledge?dataset=demo')
        foreach ($article in @($knowledge | Select-Object -First 3)) {
            $participationPath = '/api/v1/community/knowledge/' + $article.id + '/participation'
            $current = (Invoke-DemoSeedRequest -Client $requester.Client -Method GET -Path $participationPath).Json
            if ($null -eq $current.helpful) {
                [void](Invoke-DemoSeedRequest -Client $requester.Client -Method PUT -Path $participationPath -Body @{ value=$true; solved=$true })
            }
        }
        $incidents = @(Get-DemoSeedPages $requester.Client '/api/v1/public/incidents?dataset=demo')
        foreach ($incident in @($incidents | Where-Object status -ne 'Resolved')) {
            [void](Invoke-DemoSeedRequest -Client $requester.Client -Method PUT -Path ('/api/v1/community/incidents/' + $incident.id + '/participation') -Body @{ value=$true })
        }
        return [ordered]@{ Batch='self-host-demo-bundle-v1'; TicketId=$ticket.id; AttachmentIds=@($attachments | ForEach-Object id); PolicyIds=$policyIds; InternalAclVerified=$true; Synthetic=$true }
    }
    finally { foreach ($session in $sessions) { Close-DemoSeedSession $session } }
}
