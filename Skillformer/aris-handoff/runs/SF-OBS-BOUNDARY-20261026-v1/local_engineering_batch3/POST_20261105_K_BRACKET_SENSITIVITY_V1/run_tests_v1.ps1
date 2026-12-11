$ErrorActionPreference = 'Stop'
$python = 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
$tests = @(
    'test_k_bracket_sensitivity_v1.py',
    'test_k_bracket_worker_v1.py',
    'test_k_bracket_gate_runner_v1.py'
)
foreach ($test in $tests) {
    & $python -I -B (Join-Path $PSScriptRoot $test)
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
