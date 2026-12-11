param(
    [Parameter(Mandatory)] [string] $SessionPath
)

$ErrorActionPreference = 'Stop'
$toolCalls = @()
$lineNumber = 0
foreach ($rawLine in (Get-Content -LiteralPath $SessionPath -Encoding UTF8)) {
    $lineNumber++
    $event = $rawLine | ConvertFrom-Json
    if ($event.type -eq 'response_item' -and $event.payload.type -in @('function_call', 'custom_tool_call')) {
        $body = $event.payload.input
        if ($null -eq $body) { $body = $event.payload.arguments }
        $toolCalls += [pscustomobject]@{
            Line = $lineNumber
            Name = $event.payload.name
            Body = [string]$body
        }
    }
}

"OBSERVED_AT=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))"
"SOURCE=$SessionPath lines=1-$lineNumber"
'SCOPE=Tool-call inputs through this snapshot, excluding the contents of apply_patch and the audit output itself'
foreach ($call in $toolCalls) {
    $kind = switch -Regex ($call.Body) {
        'tools\.apply_patch\(' { 'LOCAL_PATCH'; break }
        'tools\.exec_command\(' { 'SHELL'; break }
        default { 'TOOL' }
    }
    "TOOL_CALL log_line=$($call.Line) name=$($call.Name) kind=$kind"
}

$shell = @($toolCalls | Where-Object { $_.Body -match 'tools\.exec_command\(' })
$remotePattern = '(?i)(?<![\w.\-])(?:ssh(?:\.exe)?|scp(?:\.exe)?|sftp(?:\.exe)?|rsync|plink)(?=\s+["''\w-])|\b(?:nvidia-smi|/dev/tcp/)'
$destructivePattern = '(?i)(?<![\w.\-])(?:remove-item|move-item|stop-process|restart-computer|rm|rmdir|kill|sudo|umount)(?=\s+[-\w])'
$suspect = @($shell | Where-Object { $_.Body -match $remotePattern -or $_.Body -match $destructivePattern })
foreach ($call in $suspect) {
    "REVIEW log_line=$($call.Line) input=$($call.Body)"
}
"DESTRUCTIVE_OR_REMOTE_COMMAND_CANDIDATES expected=0_or_manually_reviewed observed=$($suspect.Count)"
'MANUAL_COVERAGE=Review executed PowerShell sources and local-file writes separately; this regex cannot establish effects of invoked scripts.'
