$ErrorActionPreference = 'Stop'
$t5 = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$known = Join-Path $t5 'cl471_wayformer_training\remote\known_hosts_142'
$destination = Join-Path $PSScriptRoot 's05_full_01'
$remote = 'thsxw@10.2.15.142:/tmp3/thsxw_wf/cl788/full01_20261130_s05/full'
$names = @('receive.receipt.json','input_check/INPUT_PREFLIGHT.json',
            'input_check/WINDOW_COUNTS.json','input_check/SPEED_WINDOWS.json')
foreach ($name in $names) {
    $file = Join-Path $destination ([IO.Path]::GetFileName($name))
    if (Test-Path -LiteralPath $file) { throw "Existing full-cache output $file" }
}
$locations = $names | ForEach-Object { "$remote/$_" }
$locations | ForEach-Object { "FULL_OUTPUT_READBACK $_" }
& scp.exe -q -B -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o "UserKnownHostsFile=$known" @locations $destination
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
