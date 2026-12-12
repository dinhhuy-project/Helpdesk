[CmdletBinding()]
param()

. (Join-Path $PSScriptRoot 'deploy/SelfHostDemo.Common.ps1')
. (Join-Path $PSScriptRoot 'deploy/SelfHostDemo.Seed.ps1')
Assert-DemoEngine
$configuration = Get-DemoConfiguration
Set-DemoPrivatePermissions
Assert-DemoDatabaseInitialized
$dataDirectory = Join-Path $demoPrivate 'demo-data'
[void][IO.Directory]::CreateDirectory($dataDirectory)
$credentialFile = Join-Path $dataDirectory 'credentials.txt'
$utf8 = New-Object Text.UTF8Encoding($false)
$lease = New-Object IO.FileStream((Join-Path $demoPrivate 'seed-data.lock'), [IO.FileMode]::OpenOrCreate, [IO.FileAccess]::ReadWrite, [IO.FileShare]::None)
$resumeAgent = $false
$manager = Join-Path $PSScriptRoot 'Start-SelfHostAutoDeploy.ps1'
$processPath = Join-Path $PSScriptRoot '.local/self-host-auto-deploy/process.json'
$environmentKeys = @('DemoWeekSeed__Enabled','DemoWeekSeed__Password','CommunityDemoSeed__Enabled','KnowledgeDraftSeed__Enabled')
$previous = @{}
foreach ($key in $environmentKeys) { $previous[$key] = [Environment]::GetEnvironmentVariable($key, 'Process') }

function Invoke-SeedSql([string]$Sql) {
    $result = Invoke-DemoDocker -Arguments ($demoCompose + @('exec','-T','postgres','psql','-X','-U','helpdesk_demo','-d','helpdesk_demo','-tA','-v','ON_ERROR_STOP=1','-c',$Sql))
    if ($result.ExitCode -ne 0) { throw 'Dedicated demo database operation failed. No Development database was targeted.' }
    return ($result.Lines -join "`n").Trim()
}

function Invoke-SeedCommand([string]$Command, [string[]]$EnvironmentNames) {
    $arguments = $demoCompose + @('run','--rm','--no-deps','--pull','never')
    foreach ($name in $EnvironmentNames) { $arguments += @('-e',$name) }
    $result = Invoke-DemoDocker -Arguments ($arguments + @('api',$Command))
    [IO.File]::WriteAllText((Join-Path $dataDirectory ($Command + '.log')), ($result.Lines -join "`n"), $utf8)
    if ($result.ExitCode -ne 0) { throw ('Seed step failed: ' + $Command + '. Inspect its private log in ' + $dataDirectory + '. Backup and credentials were preserved; no automatic migration/reset was attempted.') }
}

try {
    # Prevent a background image rollout from changing the API during seed/verification.
    if (Test-Path -LiteralPath $processPath) {
        $record = [IO.File]::ReadAllText($processPath) | ConvertFrom-Json
        $process = Get-CimInstance Win32_Process -Filter ('ProcessId=' + [int]$record.ProcessId) -ErrorAction SilentlyContinue
        $agentDirectory = Join-Path $PSScriptRoot '.local/self-host-auto-deploy/agent'
        $resumeAgent = $null -ne $process -and $process.CommandLine -and
            ($process.CommandLine.IndexOf((Join-Path $agentDirectory 'Watch-SelfHostDemo.ps1'),[StringComparison]::OrdinalIgnoreCase) -ge 0 -or
             $process.CommandLine.IndexOf((Join-Path $agentDirectory 'Launch-SelfHostDemoAgent.ps1'),[StringComparison]::OrdinalIgnoreCase) -ge 0)
        if ($resumeAgent) {
            & $manager -Action Stop *> (Join-Path $dataDirectory 'agent-pause.log')
            if (Test-Path -LiteralPath $processPath) { throw 'Auto deploy is finishing a rollout. Wait and rerun seed; no data was changed.' }
        }
    }
    $preflight = Invoke-DemoDocker -Arguments ($demoCompose + @('run','--rm','--no-deps','--pull','never','api','knowledge-index','check','--manifest','/tmp/seed-demo-preflight.json'))
    [IO.File]::WriteAllText((Join-Path $dataDirectory 'preflight.log'),($preflight.Lines -join "`n"),$utf8)
    if ($preflight.ExitCode -ne 0) { throw 'Demo migration/index preflight failed. Review the private preflight.log; no migration or seed was applied.' }
    $seeded = (Invoke-SeedSql "SELECT EXISTS(SELECT 1 FROM identity.identity_audit_logs WHERE action='DemoWeekSeeded' AND data->>'Batch'='helpdesk-demo-week-v1');") -eq 't'
    if ($seeded -and -not (Test-Path -LiteralPath $credentialFile)) {
        throw 'The demo week already exists but its dedicated credential file is missing. Restore that file; this seed never resets passwords or reuses Development credentials.'
    }
    if (Test-Path -LiteralPath $credentialFile) {
        $passwordLines = @([IO.File]::ReadAllLines($credentialFile) | Where-Object { $_.StartsWith('InitialPassword=') })
        if ($passwordLines.Count -ne 1) { throw 'Invalid dedicated seed credentials. The file was not replaced.' }
        $seedPassword = $passwordLines[0].Substring('InitialPassword='.Length)
        if ($seedPassword.Length -lt 24 -or $seedPassword.Length -gt 128) { throw 'Invalid seed password length; credentials were preserved.' }
    }
    else {
        $random = New-Object byte[] 32
        $generator = [Security.Cryptography.RandomNumberGenerator]::Create()
        try { $generator.GetBytes($random) } finally { $generator.Dispose() }
        $seedPassword = [Convert]::ToBase64String($random)
        $credentials = @(
            'Dedicated SELF-HOST DEMO dataset. Keep this file private; do not commit.',
            'SeedStatus=Prepared',
            ('InitialPassword=' + $seedPassword),
            'The 30 newly seeded accounts share this randomly generated initial password.',
            'admin@demo.helpdesk.example - SystemAdmin',
            'lead.it@demo.helpdesk.example | lead.hr@demo.helpdesk.example | lead.office@demo.helpdesk.example - TeamLeader',
            'agent.it.1@demo.helpdesk.example | agent.it.2@demo.helpdesk.example - SupportAgent',
            'agent.hr.1@demo.helpdesk.example | agent.hr.2@demo.helpdesk.example - SupportAgent',
            'agent.office.1@demo.helpdesk.example | agent.office.2@demo.helpdesk.example - SupportAgent',
            'requester.01@demo.helpdesk.example through requester.18@demo.helpdesk.example - Requester',
            'accounts@demo.helpdesk.example - user.manage only',
            'reports@demo.helpdesk.example - ticket.read.all only',
            'Existing bootstrap administrator and its password remain unchanged.',
            'Guide: docs/self-host-demo-data.md'
        ) -join [Environment]::NewLine
        $stream = New-Object IO.FileStream($credentialFile,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
        try { $bytes=$utf8.GetBytes($credentials); $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
    }
    Write-Output '[1/5] Backing up the dedicated helpdesk_demo database...'
    $backupName = 'before-seed-' + [DateTime]::UtcNow.ToString('yyyyMMddTHHmmssZ') + '-' + [Guid]::NewGuid().ToString('N').Substring(0,8) + '.dump'
    $temporaryBackup = '/tmp/' + $backupName
    $backup = Join-Path $dataDirectory $backupName
    $dump = Invoke-DemoDocker -Arguments ($demoCompose + @('exec','-T','postgres','pg_dump','-Fc','-U','helpdesk_demo','-d','helpdesk_demo','-f',$temporaryBackup))
    if ($dump.ExitCode -ne 0) { throw 'Database backup failed. No seed was run.' }
    try {
        $copy = Invoke-DemoDocker -Arguments ($demoCompose + @('cp',('postgres:' + $temporaryBackup),$backup))
        if ($copy.ExitCode -ne 0 -or -not (Test-Path -LiteralPath $backup) -or (Get-Item -LiteralPath $backup).Length -eq 0) { throw 'Cannot save database backup. No seed was run.' }
        $archive = Invoke-DemoDocker -Arguments ($demoCompose + @('exec','-T','postgres','pg_restore','--list',$temporaryBackup))
        if ($archive.ExitCode -ne 0) { throw 'Backup archive validation failed. No seed was run.' }
    }
    finally { [void](Invoke-DemoDocker -Arguments ($demoCompose + @('exec','-T','postgres','rm','--',$temporaryBackup))) }
    $env:DemoWeekSeed__Enabled='true'
    $env:DemoWeekSeed__Password=$seedPassword
    $env:CommunityDemoSeed__Enabled='true'
    $env:KnowledgeDraftSeed__Enabled='true'
    Write-Output '[2/5] Seeding 30 accounts, organization, 144 historical Tickets and notifications...'
    Invoke-SeedCommand 'seed-demo-week' @('DemoWeekSeed__Enabled','DemoWeekSeed__Password')
    Write-Output '[3/5] Seeding six demo guides, two incidents and eight unpublished reference drafts...'
    Invoke-SeedCommand 'seed-community-demo' @('CommunityDemoSeed__Enabled')
    Invoke-SeedCommand 'seed-knowledge-drafts' @('KnowledgeDraftSeed__Enabled')
    $completed = (Invoke-SeedSql "SELECT EXISTS(SELECT 1 FROM identity.identity_audit_logs WHERE action='SelfHostDemoSeeded' AND data->>'Batch'='self-host-demo-bundle-v1');") -eq 't'
    $origin = 'http://127.0.0.1:' + [int]$configuration.services.web.ports[0].published
    Write-Output '[4/5] Preparing active SLA policies and real public/internal MinIO attachments via the API...'
    if (-not $completed) {
        $extras = Add-DemoSeedExtras -Origin $origin -Password $seedPassword
        # Marker only: business writes above go through existing authorized API commands.
        $json = $extras | ConvertTo-Json -Depth 6 -Compress
        $hex = ([BitConverter]::ToString($utf8.GetBytes($json))).Replace('-','')
        [void](Invoke-SeedSql ("INSERT INTO identity.identity_audit_logs (id,actor_id,action,data,created_at) VALUES (gen_random_uuid(),NULL,'SelfHostDemoSeeded',convert_from(decode('" + $hex + "','hex'),'UTF8')::jsonb,now());"))
    }
    Write-Output '[5/5] Recording database totals; preserving all existing users, secrets and the tunnel...'
    $summarySql = "SELECT json_build_object('database',current_database(),'users',(SELECT count(*) FROM identity.users),'tickets',(SELECT count(*) FROM helpdesk.tickets),'departments',(SELECT count(*) FROM organization.departments),'teams',(SELECT count(*) FROM organization.support_teams),'memberships',(SELECT count(*) FROM organization.support_team_members),'categories',(SELECT count(*) FROM helpdesk.ticket_categories),'comments',(SELECT count(*) FROM helpdesk.ticket_comments),'activities',(SELECT count(*) FROM helpdesk.ticket_activities),'attachments',(SELECT count(*) FROM helpdesk.ticket_attachments),'notifications',(SELECT count(*) FROM communication.notifications),'slaSnapshots',(SELECT count(*) FROM helpdesk.ticket_slas),'activeSlaPolicies',(SELECT count(*) FROM helpdesk.sla_policies WHERE is_active),'community',(SELECT count(*) FROM helpdesk.community_entries),'bundle',(SELECT data FROM identity.identity_audit_logs WHERE action='SelfHostDemoSeeded' AND data->>'Batch'='self-host-demo-bundle-v1' LIMIT 1));"
    $summary = Invoke-SeedSql $summarySql
    [IO.File]::WriteAllText((Join-Path $dataDirectory 'summary.json'),$summary,$utf8)
    [IO.File]::WriteAllText($credentialFile,([IO.File]::ReadAllText($credentialFile).Replace('SeedStatus=Prepared','SeedStatus=Completed')),$utf8)
    Write-Output 'DEMO DATA READY'
    Write-Output ('Private demo account credentials: ' + $credentialFile)
    Write-Output ('Database backup: ' + $backup)
    Write-Output ('Counts and attachment Ticket ID: ' + (Join-Path $dataDirectory 'summary.json'))
    Write-Output 'Public knowledge/incidents use dataset=demo; reference drafts are not published as operational AI sources.'
}
finally {
    foreach ($key in $environmentKeys) { [Environment]::SetEnvironmentVariable($key,$previous[$key],'Process') }
    $seedPassword=$null
    if ($resumeAgent) {
        if (Test-Path -LiteralPath $processPath) { Remove-Item -LiteralPath (Join-Path $PSScriptRoot '.local/self-host-auto-deploy/stop.requested') -ErrorAction SilentlyContinue }
        try { & $manager *> (Join-Path $dataDirectory 'agent-resume.log') }
        catch { Write-Warning 'Data was preserved, but the auto-deploy agent could not resume. Inspect agent-resume.log privately.' }
    }
    $lease.Dispose()
}
