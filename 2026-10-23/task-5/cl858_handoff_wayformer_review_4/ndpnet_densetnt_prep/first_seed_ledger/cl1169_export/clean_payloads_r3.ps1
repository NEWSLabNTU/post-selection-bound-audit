param([ValidateSet('06','07','08')][string]$Seed,[string]$Tag,[string]$ReceiptHash)
$ErrorActionPreference='Stop'
if ($Tag -notmatch '^[a-z0-9_]+$' -or $ReceiptHash -notmatch '^[0-9a-f]{64}$'){throw 'invalid input'}
$root=(Resolve-Path -LiteralPath $PSScriptRoot).Path
$local=(Resolve-Path -LiteralPath (Join-Path $root 'relay_pc')).Path
$logs=(Resolve-Path -LiteralPath 'cl131_post_seed2_tools\phase_b\ssh_log').Path
if ($root -ne 'D:\Codex\2026-10-23\task-5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export' -or $local -ne "$root\relay_pc" -or $logs -ne 'D:\Codex\2026-10-23\task-5\cl131_post_seed2_tools\phase_b\ssh_log'){throw 'directory mismatch'}
$manifest=Join-Path $root "records\cleanup_$($Seed)_$Tag.json"
if((Get-FileHash -LiteralPath $manifest).Hash -ne $ReceiptHash){throw 'wrong manifest'}
$plan=Get-Content -LiteralPath $manifest -Raw | ConvertFrom-Json
if($plan.seed -ne $Seed -or $plan.size -ne 9676711982 -or $plan.parts.Count -ne 145){throw 'wrong seed or count'}
$end=Join-Path $local "ndpnet_202610$Seed.bin.cleaned"
if(Test-Path -LiteralPath $end){throw 'already cleaned'}
$before=(Get-PSDrive D).Free
$targets=@()
$prior=0
foreach ($entry in $plan.items) {
    if(-not (Test-Path -LiteralPath $entry.path)){
        if($Seed -notin @('07','08')){throw 'unexpected seed'}
        $prior++
        continue
    }
    $path=(Resolve-Path -LiteralPath $entry.path).Path
    $file=Get-Item -LiteralPath $path
    if ($path -cne $entry.path -or $file.PSIsContainer -or $file.Attributes.HasFlag([IO.FileAttributes]::ReparsePoint) -or $file.Directory.Attributes.HasFlag([IO.FileAttributes]::ReparsePoint) -or $file.Length -ne $entry.size) {throw "unexpected file $path"}
    $allowed=($entry.kind -eq 'wire' -and $file.DirectoryName -eq $local -and $file.Name -match "^ndpnet_202610$Seed\.bin\.\d+\.wire$") -or ($file.Directory.Parent.FullName -eq $logs -and (($entry.kind -eq 'stdout' -and $file.Name -eq 'stdout.txt' -and $file.Directory.Name -match '^\d+_10\.4\.42\.243$') -or ($entry.kind -eq 'request' -and $file.Name -eq 'request.txt' -and $file.Directory.Name -match '^\d+_10\.4\.42\.241$')))
    if(-not $allowed){throw "not authorized $path"}
    if ((Get-FileHash -LiteralPath $path).Hash -ne $entry.sha){throw "changed $path"}
    $targets+=$path
}
if ($plan.items.Count -ne ($targets.Count+$prior)) {throw 'wrong count'}
Write-Output "Seed $Seed authorized PC bulk payload paths $($targets.Count) before $before"
foreach ($path in $targets){
    for ($attempt=1;$attempt -le 15;$attempt++){
        try {Remove-Item -LiteralPath $path -ErrorAction Stop;break}
        catch [System.IO.IOException] {
            if($attempt -ge 2){Write-Output "Deferred $path";break}
            Write-Output "Temporary lock at $path, retry $attempt"
            Start-Sleep -Seconds 2
        }
    }
}
$pending=@($plan.items | Where-Object {Test-Path -LiteralPath $_.path})
if ($pending.Count -gt 0){Write-Output "Still locked $($pending.Count)";exit 3}
$after=(Get-PSDrive D).Free
$line="CLEANED $Seed $($plan.items.Count) previously_absent $prior after $after delta $($after-$before) manifest $ReceiptHash"
[IO.File]::WriteAllText($end,$line)
Write-Output $line
