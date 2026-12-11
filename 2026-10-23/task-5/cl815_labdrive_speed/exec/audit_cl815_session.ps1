param([Parameter(Mandatory)] [string] $Transcript)

$ErrorActionPreference = 'Stop'
$marker = '9bccda88208246ac1639d95388741b15598ce88b4e55ff71d531383a6cb6cabe'
$records = Join-Path $PSScriptRoot 'records'
$rawLines = Get-Content -LiteralPath $Transcript -Encoding UTF8
$start = 0
$callCount = 0
$flagged = 0
$escaped = 0
$last = 0

"OBSERVED_AT=$([DateTimeOffset]::UtcNow.ToOffset([TimeSpan]::FromHours(8)).ToString('o'))"
"SOURCE=$Transcript"
for ($i = 0; $i -lt $rawLines.Count; $i++) {
    $line = $rawLines[$i]
    if (-not $start) {
        if ($line.Contains($marker)) {
            $entry = $line | ConvertFrom-Json
            if ($entry.type -eq 'response_item' -and $entry.payload.role -eq 'user') { $start = $i + 1 }
        }
        continue
    }
    if ($line -notmatch '"type":"(function_call|custom_tool_call)"') { continue }
    $entry = $line | ConvertFrom-Json
    if ($entry.type -ne 'response_item' -or $entry.payload.type -notin @('function_call', 'custom_tool_call')) { continue }
    $last = $i + 1
    $callCount++
    $body = $entry.payload.input
    if ($null -eq $body) { $body = $entry.payload.arguments }
    $kind = 'tool'
    if ($body -match 'tools\.exec_command\(') { $kind = 'shell' }
    if ($body -match 'tools\.apply_patch\(') { $kind = 'local_patch' }
    "TOOL_CALL line=$last name=$($entry.payload.name) kind=$kind"
    if ($kind -eq 'shell' -and $body -match 'require_escalated') {
        $escaped++
        "ELEVATED_CANDIDATE line=$last $body"
    }
    if ($kind -eq 'shell' -and $body -match '(?i)(?<![\w-])(sudo|umount|rm|rmdir|kill|stop-process|remove-item|mv)(?=[ \t]+[-\w/])') {
        $flagged++
        "DESTRUCTIVE_CANDIDATE line=$last $body"
    }
}
if (-not $start) { throw 'User dispatch marker not found in this Codex transcript' }
"SCOPE lines=$start-$($rawLines.Count) latest_tool_call=$last calls=$callCount"
"DESTRUCTIVE_REGEX_CANDIDATES=$flagged ELEVATED_SHELL_CALLS=$escaped"
"MANUAL_COVERAGE=Wrapper effects, patch contents, and earlier context reads require direct file/command inspection."

foreach ($name in @('step1_nvidia_smi.txt','preflight_118.txt','benchmark_118.txt','benchmark_read_only_r2_118.txt','benchmark_read_only_r3_118.txt')) {
    $file = Join-Path $records $name
    if (-not (Test-Path -LiteralPath $file -PathType Leaf)) { "RECORD_ABSENT $file"; continue }
    $content = @(Get-Content -LiteralPath $file -Encoding UTF8)
    "SSH_RECORD path=$file lines=1-$($content.Count)"
    for ($i = 0; $i -lt $content.Count; $i++) {
        if ($content[$i] -match '^(START_TAIPEI=|COMMAND=|END_TAIPEI=|SSH_EXIT=)|^\{"event":"(directory_created|write_start|round_start|round_end|phase_start|phase_end|benchmark_complete)"') {
            "EVIDENCE line=$($i + 1) $($content[$i])"
        }
    }
}

foreach ($name in @('benchmark_118.py','benchmark_read_only_r2.py','benchmark_read_only_r3.py')) {
    "WRITE_SURFACE source=$name"
    $benchmark = Join-Path $PSScriptRoot $name
    Select-String -LiteralPath $benchmark -Pattern 'os\.mkdir\(|os\.open\(|os\.write\(|os\.fsync\(|os\.stat\(|subprocess\.(run|Popen)\(|\.kill\(|\.terminate\(' | ForEach-Object {
        "SOURCE_LINE $($_.LineNumber) $($_.Line.Trim())"
    }
}
