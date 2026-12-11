$ErrorActionPreference = 'Stop'
$python = 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
$tools = 'D:\Codex\Skillformer\aris-handoff\tools'
$evidence = 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_REVIEW_093_LOCAL_REPAIRS_20261031\WINDOWS_DRIVER_TEST_ATTEMPT2'
if (Test-Path -LiteralPath $evidence) { throw 'evidence directory already exists' }
New-Item -ItemType Directory -Path $evidence | Out-Null
$utf8 = New-Object System.Text.UTF8Encoding($false)
& $python --version 1> (Join-Path $evidence 'runtime.stdout.bin') 2> (Join-Path $evidence 'runtime.stderr.bin')
if ($LASTEXITCODE -ne 0) {
    [System.IO.File]::WriteAllText((Join-Path $evidence 'exit_code.txt'), "$LASTEXITCODE`n", $utf8)
    exit $LASTEXITCODE
}
$env:PYTHONDONTWRITEBYTECODE = '1'
Push-Location -LiteralPath $tools
try {
    & $python -B -m unittest -v test_formal_scaleout_driver_v3.py 1> (Join-Path $evidence 'stdout.bin') 2> (Join-Path $evidence 'stderr.bin')
    $code = $LASTEXITCODE
} finally {
    Pop-Location
}
[System.IO.File]::WriteAllText((Join-Path $evidence 'exit_code.txt'), "$code`n", $utf8)
exit $code

