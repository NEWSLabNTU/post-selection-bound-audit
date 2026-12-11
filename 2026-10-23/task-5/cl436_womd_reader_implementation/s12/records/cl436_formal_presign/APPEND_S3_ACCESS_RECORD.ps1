param(
    [Parameter(Mandatory)]
    [ValidateSet('intent','result')]
    [string]$Step
)

$ErrorActionPreference = 'Stop'
$t5 = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../../../..')).Path
$log = Join-Path $t5 'cl250_womd_eval_ledger_forward/WOMD_EVAL_TRUTH_ACCESS_LOG.md'
$utf8 = [System.Text.UTF8Encoding]::new($false, $true)
$receipt = Join-Path $PSScriptRoot "S3_LOG_${Step}_RECEIPT.json"
$intentPath = Join-Path $PSScriptRoot 'S3_LOG_intent_RECEIPT.json'
$bindings = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'S3_REQUEST_BINDINGS.json') | ConvertFrom-Json

function Get-Digest([byte[]]$Data) {
    return [Convert]::ToHexString([System.Security.Cryptography.SHA256]::HashData($Data)).ToLowerInvariant()
}

function Write-New([string]$Path, [byte[]]$Data) {
    $sink = [System.IO.File]::Open($Path, 'CreateNew', 'Write', 'None')
    try {
        $sink.Write($Data, 0, $Data.Length)
        $sink.Flush($true)
    } finally {
        $sink.Dispose()
    }
}

function Preserve-Conflict([byte[]]$Original, [byte[]]$Observed) {
    $tag = [Guid]::NewGuid().ToString('N')
    $priorPath = Join-Path $PSScriptRoot "S3_LOG_CONFLICT_${tag}_prior.bin"
    $otherPath = Join-Path $PSScriptRoot "S3_LOG_CONFLICT_${tag}_observed.bin"
    Write-New $priorPath $Original
    Write-New $otherPath $Observed
    throw "Shared access log changed. Both snapshots retained at $priorPath and $otherPath. No append."
}

function Get-NextNumber([string]$Text) {
    $entries = [regex]::Matches($Text, '(?m)^#{1,6}\s+(?<n>[1-9][0-9]*)[.、)]\s+|^\s*\|\s*(?<n>[1-9][0-9]*)\s*\|')
    $maximum = 0
    foreach ($entry in $entries) {
        $maximum = [Math]::Max($maximum, [int]$entry.Groups['n'].Value)
    }
    return $maximum + 1
}

function Read-Handle([System.IO.FileStream]$Handle) {
    $Handle.Position = 0
    $buffer = [System.IO.MemoryStream]::new()
    try {
        $Handle.CopyTo($buffer)
        return ,$buffer.ToArray()
    } finally {
        $buffer.Dispose()
    }
}

if ([System.IO.File]::Exists($receipt)) { throw 'Record receipt already exists' }
if ($bindings.files -ne 5867 -or $bindings.script_sha256 -ne
    '7a2ea553a686f67c41452ba3ff40c02a5765a2bcb3573d5558259792f574184d') {
    throw 'S3 bindings do not match the reviewed script'
}
$result = $null
$intent = $null
if ($Step -eq 'result') {
    $intent = Get-Content -Raw -LiteralPath $intentPath | ConvertFrom-Json
    $result = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'S3_RESULT_FOR_LOG.json') | ConvertFrom-Json
}

[byte[]]$snapshot = [System.IO.File]::ReadAllBytes($log)
$snapshotSha = Get-Digest $snapshot
if ($Step -eq 'result' -and $snapshotSha -ne $intent.after_sha256) {
    [byte[]]$prior = [System.IO.File]::ReadAllBytes($intent.private_snapshot_path)
    if ((Get-Digest $prior) -ne $intent.after_sha256) { throw 'Saved intent snapshot identity differs' }
    Preserve-Conflict $prior $snapshot
}

$target = [System.IO.File]::Open($log, 'Open', 'ReadWrite', 'None')
try {
    [byte[]]$locked = Read-Handle $target
    if ((Get-Digest $locked) -ne $snapshotSha) { Preserve-Conflict $snapshot $locked }
    $text = $utf8.GetString($locked)
    $number = Get-NextNumber $text
    $time = [System.DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('yyyy-MM-ddTHH:mm:ss.fffzzz')
    $nl = "`n"
    if ($text.Contains("`r`n")) { $nl = "`r`n" }
    if ($Step -eq 'intent') {
        if ($text -match '(?m)^##\s+\d+\. CL436 S3 意图\s*$') { throw 'Existing S3 intent found' }
        $title = "## $number. CL436 S3 意图"
        $body = "${time}　用途：S3 摘要计算，不解码，不是真值读取。范围：S1 点名的 5,867 个转换文件。脚本 SHA-256：$($bindings.script_sha256)。执行主机：241。"
    } else {
        if ($number -ne ([int]$intent.entry_number + 1) -or $text -match '(?m)^##\s+\d+\. CL436 S3 结果\s*$') {
            throw 'Result is not the next entry after the verified S3 intent'
        }
        $title = "## $number. CL436 S3 结果"
        $body = "${time}　意图编号：$($intent.entry_number)。完成文件数：$($result.completed_files)/5,867。摘要登记表 SHA-256：$($result.registry_sha256)。文件前后 stat：$($result.stat_disposition)。退出码：$($result.exit_code)。"
        if ($result.failure_position) { $body += " 停步：$($result.failure_position)。" }
    }
    $append = $nl + $title + $nl + $nl + $body + $nl
    [byte[]]$appendBytes = $utf8.GetBytes($append)
    [byte[]]$expected = $locked + $appendBytes
    $target.Position = $target.Length
    $target.Write($appendBytes, 0, $appendBytes.Length)
    $target.Flush($true)
    [byte[]]$after = Read-Handle $target
    $afterSha = Get-Digest $after
    if ($afterSha -ne (Get-Digest $expected)) {
        Preserve-Conflict $expected $after
    }

    $privateSnapshot = $null
    if ($Step -eq 'intent') {
        $privateSnapshot = Join-Path ([System.IO.Path]::GetTempPath()) ("cl436_s3_access_" + [Guid]::NewGuid().ToString('N') + '.bin')
        Write-New $privateSnapshot $after
    }
    $record = [ordered]@{
        step = $Step; entry_number = $number; previous_max_number = $number-1
        at_taipei = $time; before_sha256 = $snapshotSha; after_sha256 = $afterSha
        before_bytes = $locked.Length; after_bytes = $after.Length
        entry_sha256 = (Get-Digest $appendBytes); script_sha256 = $bindings.script_sha256
        private_snapshot_path = $privateSnapshot; entry_title = $title; entry_body = $body
    }
    $json = ($record | ConvertTo-Json -Depth 5) + "`n"
    Write-New $receipt ($utf8.GetBytes($json))
    $json
} finally {
    $target.Dispose()
}
