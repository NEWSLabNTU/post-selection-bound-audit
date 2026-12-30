$ErrorActionPreference='Stop'
$root=$PSScriptRoot
$out=Join-Path $root 'records\first.txt'
if(Test-Path -LiteralPath $out){throw 'output exists'}
function Confirm-NdpIntegration {
    foreach($line in Get-Content -LiteralPath (Join-Path $root 'records\pins.txt')){
        $ref,$rel=$line -split '  '
        $value=(Get-FileHash -LiteralPath (Join-Path $root $rel)).Hash.ToLowerInvariant()
        "$rel expected=$ref observed=$value"
        if ($value -cne $ref){throw 'digest'}
    }
}
Get-Date -Format o
Confirm-NdpIntegration
python -IB -X utf8 (Join-Path $root 'verify_join.py') *> $out
$result=$LASTEXITCODE
"expected=0 observed=$result"
Confirm-NdpIntegration
Get-Date -Format o
if ($result -ne 0){exit $result}
