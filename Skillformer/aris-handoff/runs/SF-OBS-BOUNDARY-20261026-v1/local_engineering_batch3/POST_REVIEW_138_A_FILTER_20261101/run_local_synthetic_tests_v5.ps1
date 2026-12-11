$ErrorActionPreference = 'Stop'

$root = 'D:\Codex\Skillformer'
$tools = Join-Path $root 'aris-handoff\tools'
$test = Join-Path $tools 'test_formal_a_lidar_filter_v3.py'
$evidence = Join-Path $root 'aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_REVIEW_138_A_FILTER_20261101\LOCAL_SYNTHETIC_TEST_ATTEMPT5'
$windowsPython = 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
$wslPython = '/home/thsxw/skillformer_envs/sf_server_cu128/bin/python'
$wslTest = '/mnt/d/Codex/Skillformer/aris-handoff/tools/test_formal_a_lidar_filter_v3.py'

if (Test-Path -LiteralPath $evidence) {
    throw 'unique evidence directory already exists'
}
$null = New-Item -ItemType Directory -Path $evidence

& $windowsPython --version 1> (Join-Path $evidence 'windows_python_version.txt') 2>&1
& $windowsPython -I -B $test 1> (Join-Path $evidence 'windows_stdout.txt') 2> (Join-Path $evidence 'windows_stderr.txt')
$windowsExit = $LASTEXITCODE
[IO.File]::WriteAllText(
    (Join-Path $evidence 'windows_exit_code.txt'),
    "$windowsExit" + [Environment]::NewLine,
    [Text.Encoding]::ASCII)

& wsl.exe -e $wslPython --version 1> (Join-Path $evidence 'wsl_python_version.txt') 2>&1
& wsl.exe -e $wslPython -I -B $wslTest 1> (Join-Path $evidence 'wsl_stdout.txt') 2> (Join-Path $evidence 'wsl_stderr.txt')
$wslExit = $LASTEXITCODE
[IO.File]::WriteAllText(
    (Join-Path $evidence 'wsl_exit_code.txt'),
    "$wslExit" + [Environment]::NewLine,
    [Text.Encoding]::ASCII)

$summary = [ordered]@{
    schema = 'skillformer_a_lidar_filter_local_test_summary_v3'
    attempt = 5
    implementation = 'formal_a_lidar_filter_v3.py'
    prior_attempts_preserved = $true
    review_140_disposition = 'BLOCK_REPAIRED_IN_VERSIONED_V2'
    review_142_disposition = 'B1_REPAIRED_IN_VERSIONED_V3'
    independent_record_id_vector = $true
    real_anchors_sample_grid_tests = $true
    windows_exit_code = $windowsExit
    wsl_exit_code = $wslExit
    server_connection = $false
    real_or_mini_data_read = $false
    numeric_array_read = $false
    gpu = $false
}
[IO.File]::WriteAllText(
    (Join-Path $evidence 'summary.json'),
    ($summary | ConvertTo-Json -Compress) + [Environment]::NewLine,
    [Text.UTF8Encoding]::new($false))

if ($windowsExit -ne 0 -or $wslExit -ne 0) {
    exit 1
}
exit 0


