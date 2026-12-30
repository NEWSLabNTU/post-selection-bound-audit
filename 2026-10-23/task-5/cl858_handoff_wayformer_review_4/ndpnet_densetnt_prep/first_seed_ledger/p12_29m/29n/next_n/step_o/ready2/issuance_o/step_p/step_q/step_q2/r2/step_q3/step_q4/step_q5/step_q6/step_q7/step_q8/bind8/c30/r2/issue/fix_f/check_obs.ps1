param([string]$Holder)
$ErrorActionPreference='Stop'
$p=Join-Path $PSScriptRoot 'read06.ps1'
$src=Join-Path $PSScriptRoot 'observe06.sh'
function Test-ObsPins{
 if((Get-FileHash $p).Hash -ne '0724c038a76bafb56d9e733aaa93924f23bf526a47b7d007a6d332ad2b373d5b' -or (Get-FileHash $src).Hash -ne '12f339302fecac9e6d6861a56a5a4ea473cac462272cf4e08e344157ee88e448'){throw 'pins'}
}
Test-ObsPins
$e=$null
$null=[System.Management.Automation.Language.Parser]::ParseFile($p,[ref]$null,[ref]$e)
if($e.Count){throw 'parse'}
$bodyF=([IO.File]::ReadAllLines($src))[5..([IO.File]::ReadAllLines($src).Length-2)]
$bodyF | python -IB -X utf8 -m ast -m exec > $null
if($LASTEXITCODE){throw 'ast'}
& $p -Holder $Holder
Test-ObsPins
'preflight only, no Issue'
