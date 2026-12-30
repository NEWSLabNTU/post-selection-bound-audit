$ErrorActionPreference='Stop'
$to=Join-Path $PSScriptRoot 'records\examples.txt'
if(Test-Path -LiteralPath $to){throw 'single check already recorded'}
function Test-LocalPins {
    foreach($line in Get-Content -LiteralPath "$PSScriptRoot\records\pins.txt"){
        $expected,$name=$line -split '  '
        $actual=(Get-FileHash -LiteralPath (Join-Path $PSScriptRoot $name)).Hash.ToLowerInvariant()
        "$name expected=$expected observed=$actual"
        if($actual -cne $expected){throw $name}
    }
}
Get-Date -Format o
Test-LocalPins
python -B -S -X utf8 "$PSScriptRoot\examples.py" *> $to
$status=$LASTEXITCODE
"expected exit=0 observed exit=$status"
Test-LocalPins
Get-Date -Format o
if($status -ne 0){throw 'example mismatch'}
Get-Content -LiteralPath $to -Tail 1
