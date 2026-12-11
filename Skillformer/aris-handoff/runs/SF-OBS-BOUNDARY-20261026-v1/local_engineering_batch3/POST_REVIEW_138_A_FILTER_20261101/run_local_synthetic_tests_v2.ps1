$ErrorActionPreference = 'Stop'

$root = 'D:\Codex\Skillformer'
$tools = Join-Path $root 'aris-handoff\tools'
$test = Join-Path $tools 'test_formal_a_lidar_filter_v1.py'
$evidence = Join-Path $root 'aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_REVIEW_138_A_FILTER_20261101\LOCAL_SYNTHETIC_TEST_ATTEMPT2'
$windowsPython = 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
$wslPython = '/home/thsxw/skillformer_envs/sf_server_cu128/bin/python'
$wslTest = '/mnt/d/Codex/Skillformer/aris-handoff/tools/test_formal_a_lidar_filter_v1.py'

if (Test-Path -LiteralPath $evidence) {
    throw 'unique evidence directory already exists'
}
$null = New-Item -ItemType Directory -Path $evidence

& $windowsPython --version 1> (Join-Path $evidence 'windows_python_version.txt') 2>&1
& $windowsPython -I -B $test 1> (Join-Path $evidence 'windows_stdout.txt') 2> (Join-Path $evidence 'windows_stderr.txt')
$windowsExit = $LASTEXITCODE
[IO.File]::WriteAllText((Join-Path $evidence 'windows_exit_code.txt'), "$windowsExit`n", [Text.Encoding]::ASCII)

& wsl.exe -e $wslPython --version 1> (Join-Path $evidence 'wsl_python_version.txt') 2>&1
& wsl.exe -e $wslPython -I -B $wslTest 1> (Join-Path $evidence 'wsl_stdout.txt') 2> (Join-Path $evidence 'wsl_stderr.txt')
$wslExit = $LASTEXITCODE
[IO.File]::WriteAllText((Join-Path $evidence 'wsl_exit_code.txt'), "$wslExit`n", [Text.Encoding]::ASCII)

$summary = [ordered]@{
    schema = 'skillformer_a_lidar_filter_local_test_summary_v1'
    attempt = 2
    prior_attempt_preserved = $true
    prior_attempt_disposition = 'HARNESS_IMPORT_PATH_AND_HOST_WSL_ACCESS_FAILURE'
    windows_exit_code = $windowsExit
    wsl_exit_code = $wslExit
    server_connection = $false
    real_or_mini_data_read = $false
    numeric_array_read = $false
    gpu = $false
}
[IO.File]::WriteAllText((Join-Path $evidence 'summary.json'), ($summary | ConvertTo-Json -Compress) + "`n", [Text.UTF8Encoding]::new($false))

if ($windowsExit -ne 0 -or $wslExit -ne 0) {
    exit 1
}
exit 0
