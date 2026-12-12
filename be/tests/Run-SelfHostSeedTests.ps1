$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot '../../deploy/SelfHostDemo.Seed.ps1')

# No Docker, real HTTP server, credentials or business database is used here.
Add-Type -ReferencedAssemblies System.Net.Http -TypeDefinition @'
using System;
using System.Net;
using System.Net.Http;
using System.Collections.Generic;
using System.Threading;
using System.Threading.Tasks;
public sealed class DemoSeedTestHandler : HttpMessageHandler {
    public readonly Queue<HttpResponseMessage> Responses = new Queue<HttpResponseMessage>();
    public readonly List<string> Requests = new List<string>();
    public readonly List<string> Bodies = new List<string>();
    public void Enqueue(int code, string body, string mime, int retryAfter) {
        var response = new HttpResponseMessage((HttpStatusCode)code);
        response.Content = new StringContent(body, System.Text.Encoding.UTF8, mime);
        if (retryAfter > 0) response.Headers.RetryAfter = new System.Net.Http.Headers.RetryConditionHeaderValue(TimeSpan.FromSeconds(retryAfter));
        Responses.Enqueue(response);
    }
    protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken ct) {
        Requests.Add(request.Method.Method + " " + request.RequestUri.PathAndQuery);
        Bodies.Add(request.Content == null ? "" : await request.Content.ReadAsStringAsync());
        if (Responses.Count == 0) throw new InvalidOperationException("Unexpected test request");
        return Responses.Dequeue();
    }
}
'@

function Assert-SeedTest([bool]$Condition, [string]$Description) {
    if (-not $Condition) { throw ('FAIL: ' + $Description) }
    Write-Output ('PASS: ' + $Description)
}
function New-SeedTestClient($Handler) {
    $client = New-Object Net.Http.HttpClient($Handler)
    $client.BaseAddress = [Uri]'http://127.0.0.1:65535/'
    return $client
}

$failed = $false
try { [void](Open-DemoSeedSession 'https://example.invalid/' 'test@example.test' 'synthetic-test-only') }
catch { $failed = $_.Exception.Message -eq 'Seed logins must use the verified loopback demo origin.' }
Assert-SeedTest $failed 'external origin is rejected before sending credentials'

$handler = New-Object DemoSeedTestHandler
$first = @{ items=@(1..50 | ForEach-Object { @{id=$_} }); totalCount=51 } | ConvertTo-Json -Depth 4 -Compress
$handler.Enqueue(200,$first,'application/json',0)
$handler.Enqueue(200,'{"items":[{"id":51}],"totalCount":51}','application/json',0)
$client = New-SeedTestClient $handler
try {
    $items = @(Get-DemoSeedPages $client '/api/v1/public/knowledge?dataset=demo')
    Assert-SeedTest ($items.Count -eq 51 -and $handler.Requests.Count -eq 2 -and $handler.Requests[1].Contains('&pageSize=50&page=2')) 'pagination obeys the community 50-row limit and reads every page'
}
finally { $client.Dispose() }

$handler = New-Object DemoSeedTestHandler
$handler.Enqueue(200,'{"unexpected":true}','application/json',0)
$client = New-SeedTestClient $handler
try {
    $failed=$false
    try { [void](Get-DemoSeedPages $client '/api/v1/tickets') } catch { $failed=$_.Exception.Message -eq 'Unexpected paginated demo API response.' }
    Assert-SeedTest $failed 'malformed success payload cannot be treated as an empty dataset'
}
finally { $client.Dispose() }

$handler = New-Object DemoSeedTestHandler
$handler.Enqueue(400,'{"detail":"SYNTHETIC_SECRET_MUST_NOT_BE_LOGGED"}','application/problem+json',0)
$client = New-SeedTestClient $handler
try {
    $failed=$false
    try { [void](Invoke-DemoSeedRequest -Client $client -Method POST -Path '/api/v1/tickets' -Body @{ title='test' }) }
    catch { $failed=$_.Exception.Message.Contains('HTTP 400') -and -not $_.Exception.Message.Contains('SYNTHETIC_SECRET') }
    if (-not $failed -or $handler.Requests.Count -ne 1) { throw 'API error redaction or POST retry behavior failed.' }
    $handler.Enqueue(200,'{"broken":SYNTHETIC_SECRET_MUST_NOT_BE_LOGGED','application/json',0)
    $failed=$false
    try { [void](Invoke-DemoSeedRequest -Client $client -Method GET -Path '/api/v1/tickets') }
    catch { $failed=$_.Exception.Message.StartsWith('Unexpected JSON response') -and -not $_.Exception.Message.Contains('SYNTHETIC_SECRET') }
    Assert-SeedTest $failed 'errors and malformed JSON redact bodies; POST create is not retried'
}
finally { $client.Dispose() }

$handler = New-Object DemoSeedTestHandler
$handler.Enqueue(200,'{"items":[],"totalCount":0}','application/json',0)
$handler.Enqueue(201,'{"id":"file-1"}','application/json',0)
$handler.Enqueue(200,'synthetic file bytes','text/plain',0)
$client = New-SeedTestClient $handler
try {
    $session = [pscustomobject]@{ Client=$client; User=@{ id='author-1' } }
    $bytes = [Text.Encoding]::UTF8.GetBytes('synthetic file bytes')
    $file = Ensure-DemoSeedAttachment -Session $session -TicketId 'ticket-1' -FileName 'demo.txt' -Mime 'text/plain' -Bytes $bytes -CommentId 'comment-1' -Internal $true
    $body=$handler.Bodies[1]
    Assert-SeedTest ($file.id -eq 'file-1' -and $body.Contains('commentId') -and -not $body.Contains('isInternal') -and $handler.Requests.Count -eq 3) 'comment multipart inherits visibility and download hash matches'
}
finally { $client.Dispose() }

$handler = New-Object DemoSeedTestHandler
$handler.Enqueue(200,'{"items":[{"id":"file-1","fileName":"demo.txt","uploadedByUserId":"author-1","commentId":"comment-1"}],"totalCount":1}','application/json',0)
$handler.Enqueue(200,'synthetic file bytes','text/plain',0)
$client = New-SeedTestClient $handler
try {
    $session = [pscustomobject]@{ Client=$client; User=@{ id='author-1' } }
    [void](Ensure-DemoSeedAttachment -Session $session -TicketId 'ticket-1' -FileName 'demo.txt' -Mime 'text/plain' -Bytes ([Text.Encoding]::UTF8.GetBytes('synthetic file bytes')) -CommentId 'comment-1' -Internal $true)
    Assert-SeedTest ($handler.Requests.Count -eq 2 -and @($handler.Requests | Where-Object { $_.StartsWith('POST') }).Count -eq 0) 'partial rerun reuses an existing file without another upload'
}
finally { $client.Dispose() }

$handler = New-Object DemoSeedTestHandler
$handler.Enqueue(429,'{}','application/problem+json',1)
$handler.Enqueue(204,'','text/plain',0)
$client = New-SeedTestClient $handler
try {
    [void](Invoke-DemoSeedRequest -Client $client -Method POST -Path '/api/v1/auth/logout' -Body @{ refreshToken='synthetic-test-only' } -RetryLogoutRateLimit)
    Assert-SeedTest ($handler.Requests.Count -eq 2) 'logout waits for a known 429 once and then closes the session'
}
finally { $client.Dispose() }

Write-Output 'All 7 self-host seed checks passed. No real application data was changed.'
