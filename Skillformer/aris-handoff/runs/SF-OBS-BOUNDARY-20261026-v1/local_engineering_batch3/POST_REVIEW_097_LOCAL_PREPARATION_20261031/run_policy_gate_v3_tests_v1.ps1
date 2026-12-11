$ErrorActionPreference = 'Stop'

$work = Split-Path -Parent $MyInvocation.MyCommand.Path
$python = 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
$synthetic = Join-Path $work 'SYNTHETIC_POLICY_GATE_V3_TEST_ATTEMPT1'
$realCopy = Join-Path $work 'REAL_POLICY_COPY_GATE_V3_TEST_ATTEMPT1'
$realPolicy = (Resolve-Path (Join-Path $work '..\..\..\..\config\execution_policy.json')).Path

if (Test-Path -LiteralPath $synthetic) { throw 'synthetic evidence directory already exists' }
if (Test-Path -LiteralPath $realCopy) { throw 'real-policy-copy evidence directory already exists' }

$realBefore = (Get-FileHash -Algorithm SHA256 -LiteralPath $realPolicy).Hash.ToLowerInvariant()

$env:SYNTHETIC_POLICY_V3_TEST_ROOT = $synthetic
$syntheticProcess = Start-Process -FilePath $python -ArgumentList @(
    '-B', (Join-Path $work 'test_update_execution_policy_target_v3_synthetic.py')
) -WorkingDirectory $work -NoNewWindow -Wait -PassThru `
    -RedirectStandardOutput (Join-Path $work 'synthetic_stdout.bin') `
    -RedirectStandardError (Join-Path $work 'synthetic_stderr.bin')
[IO.File]::WriteAllText(
    (Join-Path $work 'synthetic_exit_code.txt'),
    [string]$syntheticProcess.ExitCode,
    [Text.UTF8Encoding]::new($false))

$env:REAL_POLICY_COPY_V3_TEST_ROOT = $realCopy
$realCopyProcess = Start-Process -FilePath $python -ArgumentList @(
    '-B', (Join-Path $work 'test_update_execution_policy_target_v3_real_policy_copy.py')
) -WorkingDirectory $work -NoNewWindow -Wait -PassThru `
    -RedirectStandardOutput (Join-Path $work 'real_copy_stdout.bin') `
    -RedirectStandardError (Join-Path $work 'real_copy_stderr.bin')
[IO.File]::WriteAllText(
    (Join-Path $work 'real_copy_exit_code.txt'),
    [string]$realCopyProcess.ExitCode,
    [Text.UTF8Encoding]::new($false))

$realAfter = (Get-FileHash -Algorithm SHA256 -LiteralPath $realPolicy).Hash.ToLowerInvariant()
$unchanged = [ordered]@{
    real_policy_path = $realPolicy
    sha256_before = $realBefore
    sha256_after = $realAfter
    unchanged = ($realBefore -eq $realAfter)
    synthetic_exit_code = $syntheticProcess.ExitCode
    real_policy_copy_exit_code = $realCopyProcess.ExitCode
}
[IO.File]::WriteAllText(
    (Join-Path $work 'REAL_POLICY_UNCHANGED_AFTER_V3_TESTS.json'),
    (($unchanged | ConvertTo-Json -Depth 4) + "`n"),
    [Text.UTF8Encoding]::new($false))

if ($syntheticProcess.ExitCode -ne 0) { exit $syntheticProcess.ExitCode }
if ($realCopyProcess.ExitCode -ne 0) { exit $realCopyProcess.ExitCode }
if ($realBefore -ne $realAfter) { exit 3 }
exit 0
