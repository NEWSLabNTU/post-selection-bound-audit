$ErrorActionPreference='Stop'
$to=Join-Path $PSScriptRoot 'records\boundary.txt'
if(Test-Path -LiteralPath $to){throw 'prior output'}
function Test-OccupancyPins {
    foreach($line in Get-Content -LiteralPath "$PSScriptRoot\records\pins.txt"){
        $expected,$name=$line -split '  '
        $actual=(Get-FileHash -LiteralPath (Join-Path $PSScriptRoot $name)).Hash.ToLowerInvariant()
        "$name expected=$expected observed=$actual"
        if($actual -cne $expected){throw $name}
    }
}
Get-Date -Format o
Test-OccupancyPins
python -B -S -X utf8 "$PSScriptRoot\boundary.py" *> $to
$status=$LASTEXITCODE
"expected exit=0 observed exit=$status"
Test-OccupancyPins
Get-Date -Format o
if($status -ne 0){throw 'boundary mismatch'}
Get-Content -LiteralPath $to -Tail 1
