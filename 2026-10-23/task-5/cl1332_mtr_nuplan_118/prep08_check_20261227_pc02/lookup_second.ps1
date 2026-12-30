$ErrorActionPreference = 'Stop'
$log = [System.IO.StreamWriter]::new([System.IO.File]::Open((Join-Path $PSScriptRoot 'records\lookup_second.txt'),[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write))
try {
    $rows = Select-String -LiteralPath cl1332_mtr_nuplan_118/exec/score_gates/remote/START_T124_r1.sh -Pattern '^cat > |^[ A-Z_0-9]+/.*T124.json'
    $ok = $?
    $log.WriteLine("Select-String success observed $ok expected True")
    foreach ($item in $rows) { $log.WriteLine("$($item.LineNumber) $($item.Line)") }
    if (-not $ok) { exit 1 }
} catch { $log.WriteLine($_.ToString()); throw } finally { $log.Dispose() }
