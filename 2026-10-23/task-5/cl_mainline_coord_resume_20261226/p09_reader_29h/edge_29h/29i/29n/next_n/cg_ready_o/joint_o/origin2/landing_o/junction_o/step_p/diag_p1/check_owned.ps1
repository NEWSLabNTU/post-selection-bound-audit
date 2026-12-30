$ErrorActionPreference='Stop'
$old=Join-Path (Split-Path -Parent $PSScriptRoot) 'records'
$source=Get-Content -LiteralPath "$old/whole-source/20261006.send" -Raw | ConvertFrom-Json
$exitRecord=Get-Content -LiteralPath "$old/whole-watch/20261006.observed" -Raw | ConvertFrom-Json
$ids=@([int]$source[3],[int]$exitRecord.pid)
if($ids[0] -eq $ids[1] -or $ids[0] -le 0 -or $ids[1] -le 0){throw 'unknown identity'}
foreach($number in $ids) {
    try {
        $item=Get-Process -Id $number -ErrorAction Stop
        if($null -ne $item) {Write-Output "$number observed present or reused expected absent";exit 2}
    } catch {
        if($_.FullyQualifiedErrorId -notlike 'NoProcessFoundForGivenId,*'){throw}
        Write-Output "$number observed NoProcessFoundForGivenId expected NoProcessFoundForGivenId"
    }
}
Write-Output "receiver observed $($exitRecord.exit) expected retained 1"
Write-Output "No recorded process ID found at check. No inferred sender return."
