# Parse command text as data. This entry never invokes it.
$ErrorActionPreference='Stop'
$utf=[System.Text.UTF8Encoding]::new($false)
$records=Join-Path $PSScriptRoot 'records'
$logfile=Join-Path $records 'scan_shared.txt'
$stream=[System.IO.File]::Open($logfile,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
$report=[IO.StreamWriter]::new($stream,$utf)
$report.AutoFlush=$true
function Confirm-ScanValue([string]$Key,[string]$Seen,[string]$Wanted) {
    $report.WriteLine("$Key observed [$Seen] expected [$Wanted]")
    if ($Seen -cne $Wanted) {throw "Mismatch $Key"}
}
function ConvertTo-ScanHash([string]$Value) {
    [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($utf.GetBytes($Value))).ToLowerInvariant()
}
try {
    $src=Join-Path $records 'check_pc.txt'
    $raw=Get-Content -LiteralPath $src -Encoding utf8
    Confirm-ScanValue 'unchanged C2028' (Get-FileHash -LiteralPath $src).Hash.ToLowerInvariant() 'd93a41babfd6bc18db564f9cf9deda52a6927e3313bf54ea6196c1157ea3ea66'
    $reader=Join-Path $PSScriptRoot 'check_pc.py'
    Confirm-ScanValue 'unchanged C2027' (Get-FileHash -LiteralPath $reader).Hash.ToLowerInvariant() 'f7698c5776df9a0dd53937b5e13ae8a9d336132ea55a451fbd9763b9060c0ba7'
    $prior=[ordered]@{}
    foreach ($row in $raw) {
        if ($row -cmatch '^(\d+) ([0-9a-f]{64}) heads ') {$prior[$Matches[1]]=$row}
    }
    Confirm-ScanValue 'same old count' $prior.Count 21
    $deniedLine=Get-Content -LiteralPath $reader -Encoding utf8 | Where-Object { $_.Trim().StartsWith('forbidden=set(') }
    $words=([regex]::Match($deniedLine,"set\('([^']+)'\.split")).Groups[1].Value
    Confirm-ScanValue 'same words' $words 'rm del erase remove-item rmdir rd mv move move-item rename-item clear-content set-content stop-process kill taskkill shutdown scp ssh ssh.exe curl invoke-expression invoke-webrequest git'
    $forbidden=$words.Split(' ')
    $roll=Join-Path $HOME '.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl'
    $report.WriteLine($roll)
    $lineNumber=0
    $visited=@()
    $flagged=@()
    $suspects=@()
    $sharedFile=[IO.File]::Open($roll,[IO.FileMode]::Open,[IO.FileAccess]::Read,[IO.FileShare]::ReadWrite)
    $sharedReader=[IO.StreamReader]::new($sharedFile,$utf)
    try {
    while ($lineNumber -lt 17832 -and $null -ne ($original=$sharedReader.ReadLine())) {
        $lineNumber++
        if ($lineNumber -lt 17672) {continue}
        if ($lineNumber -gt 17832) {break}
        $eventRow=ConvertFrom-Json -InputObject $original -AsHashtable -DateKind String
        if ($eventRow.type -cne 'response_item' -or $eventRow.payload.type -cnotin @('function_call','custom_tool_call')) {continue}
        $toolText=[string]$eventRow.payload.input
        if (!$toolText) {$toolText=[string]$eventRow.payload.arguments}
        $key=[string]$lineNumber
        $visited+=$key
        $reference=$prior[$key]
        Confirm-ScanValue "line $key" (ConvertTo-ScanHash $toolText) ($reference.Split(' ')[1])
        $report.WriteLine("old "+$reference)
        $snips=[regex]::Matches($toolText,'(?s)eval\(load\([''"]local142[''"]\)\)\(\x60((?:\\.|[^\x60])*)\x60')
        $oldnames=@()
        $names=@()
        foreach ($snip in $snips) {
            $shell=$snip.Groups[1].Value
            $found=[regex]::Matches($shell,'(?:^|[;\n|&])\s*([a-zA-Z][\w.-]*)')
            $cmd=$shell.Replace('\\','\').Replace(('\'+[char]96),[string][char]96)
            $tokens=$null
            $faults=$null
            $tree=[System.Management.Automation.Language.Parser]::ParseInput($cmd,[ref]$tokens,[ref]$faults)
            if ($faults.Count) {throw ($faults -join ' ')}
            $commands=$tree.FindAll({param($a) $a -is [System.Management.Automation.Language.CommandAst]},$true)
            foreach ($node in $commands) {
                $word=$node.GetCommandName()
                if (!$word) {throw "Unresolved command at $key"}
                $names+=$word
                if ($word -in $forbidden) {$flagged+=("$key "+$word)}
            }
            foreach ($hit in $found) {
                $word=$hit.Groups[1].Value
                $oldnames+=$word
                if ($word -notin $forbidden) {continue}
                $suspects+=("$key "+$word)
                $start=$shell.Substring(0,$hit.Groups[1].Index).Replace('\\','\').Replace(('\'+[char]96),[string][char]96).Length
                $at=@($tokens | Where-Object {$_.Extent.StartOffset -le $start -and $_.Extent.EndOffset -gt $start})
                if ($at.Count -ne 1) {throw "Unresolved syntax token at $key"}
                $report.WriteLine("source "+$cmd)
                $report.WriteLine("prior hit $word token "+$at[0].Kind+" extent "+$at[0].Text)
                $isHead=@($commands | Where-Object {$_.CommandElements[0].Extent.StartOffset -eq $start})
                $report.WriteLine("matched command positions "+$isHead.Count)
                if ($isHead.Count) {throw "Actual forbidden command at $key"}
            }
        }
        $serialized='['+(($oldnames | ForEach-Object {"'"+$_+"'"}) -join ', ')+']'
        Confirm-ScanValue 'kept old matches' $serialized ([regex]::Match($reference,' heads (\[.*?\]) PC ').Groups[1].Value)
        $report.WriteLine('actual command heads '+($names -join ', '))
    }
    } finally { $sharedReader.Dispose() }
    Confirm-ScanValue 'same range and ordered calls 17672..17832' ($visited -join ' ') ($prior.Keys -join ' ')
    Confirm-ScanValue 'original suspects' ($suspects -join ',') '17703 SSH'
    Confirm-ScanValue 'actual forbidden heads' $flagged.Count 0
    $report.WriteLine('Earlier non-scan evidence is C2028 through the pre-scan checks. No remote or administrative query by this script.')
    $report.WriteLine('PASS PC SCOPE ONLY')
}
catch {
    $report.WriteLine($_.ToString())
    $report.WriteLine($_.ScriptStackTrace)
    throw
}
finally {$report.Dispose()}
