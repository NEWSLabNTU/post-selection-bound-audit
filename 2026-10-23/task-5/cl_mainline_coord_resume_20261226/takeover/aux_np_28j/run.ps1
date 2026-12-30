$ErrorActionPreference='Stop'
$to=Join-Path $PSScriptRoot 'records\checks.txt'
if(Test-Path -LiteralPath $to){throw 'prior output'}
function Test-NdpPins {
    foreach($line in Get-Content -LiteralPath "$PSScriptRoot\records\pins.txt"){
        $expected,$name=$line -split '  '
        $actual=(Get-FileHash -LiteralPath (Join-Path $PSScriptRoot $name)).Hash.ToLowerInvariant()
        "$name expected=$expected observed=$actual"
        if($actual -cne $expected){throw $name}
    }
}
Get-Date -Format o
Test-NdpPins
python -B -S -X utf8 "$PSScriptRoot\checks.py" *> $to
$status=$LASTEXITCODE
"expected exit=0 observed exit=$status"
Test-NdpPins
Get-Date -Format o
if($status -ne 0){throw 'mismatch'}
Get-Content -LiteralPath $to -Tail 1
