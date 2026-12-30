$ErrorActionPreference='Stop'
$to=Join-Path $PSScriptRoot 'records\keys.txt'
if(Test-Path -LiteralPath $to){throw 'prior output'}
function Test-NdpKeyPins {
    foreach($line in Get-Content -LiteralPath "$PSScriptRoot\records\pins.txt"){
        $expected,$name=$line -split '  '
        $actual=(Get-FileHash -LiteralPath (Join-Path $PSScriptRoot $name)).Hash.ToLowerInvariant()
        "$name expected=$expected observed=$actual"
        if($actual -cne $expected){throw $name}
    }
}
Get-Date -Format o
Test-NdpKeyPins
python -B -I -X utf8 "$PSScriptRoot\verify_keys.py" *> $to
$status=$LASTEXITCODE
"expected exit=0 observed exit=$status"
Test-NdpKeyPins
Get-Date -Format o
if($status -ne 0){throw 'mismatch'}
Get-Content -LiteralPath $to -Tail 1
