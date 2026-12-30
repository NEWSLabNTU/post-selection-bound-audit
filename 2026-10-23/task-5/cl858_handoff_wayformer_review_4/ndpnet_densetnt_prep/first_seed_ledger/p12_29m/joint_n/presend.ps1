$ErrorActionPreference='Stop'
function Confirm-Now($k,$x,$y){"$k observed=$x expected=$y";if($x -cne $y){throw $k}}
Confirm-Now 'validation' (Get-FileHash "$o\records\first.txt").Hash 'EB1B3D0BD3CDEFBE4C2025BF926AF8B4997084D38C97E33E7AC42F00D888C568'
Confirm-Now 'run' (Get-FileHash "$o\records\run.txt").Hash 'C904E53A0E548B844102F729F3667FC44B90C10053D5CD7AEA27D332CAFCCA1D'
Confirm-Now 'zero' (Get-FileHash "$o\records\admin_zero.txt").Hash '711E598FA27944970D97D7951FF89815063B5902D14676CFE071FEE7317FAB2E'
Confirm-Now 'validation result' (Get-Content "$o\records\first.txt" -Tail 1) 'RESULT: PASS'
& "$o\admin_zero.ps1"
$names=@(Get-ChildItem -LiteralPath 'cl131_post_seed2_tools\phase_b\ssh_log' -Directory -Name)
$n=$names.Count+1
$used=@($names|Where-Object {$_ -match "^0*$($n)_"}).Count
Confirm-Now "number=$n used" $used 0
Confirm-Now 'sequential' (@($names|Where-Object {$_ -match '^(\d+)_' -and [int]$Matches[1] -ge $n}).Count) 0
$now=Get-Date -Format o
Confirm-Now "instant=$now" ($now -match '^2026-12-29T13:[0-5][0-9]:.+\+08:00$') $true
Confirm-Now 'prior invocation' (Test-Path "$o\records\sent.txt") $false
'READY'
