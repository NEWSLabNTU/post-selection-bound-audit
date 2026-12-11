$ErrorActionPreference = 'Stop'

$root = 'D:\Codex\Skillformer'
$evidence = Join-Path $PSScriptRoot 'LOCAL_SYNTHETIC_TEST_ATTEMPT2'
$wslPython = '/home/thsxw/skillformer_envs/sf_server_cu128/bin/python'
$wslTools = '/mnt/d/Codex/Skillformer/aris-handoff/tools'
$tests = @(
    'test_formal_a_lidar_filter_v3.py',
    'test_formal_a_lidar_filter_v4.py',
    'test_formal_k_a_filter_integration_v1.py',
    'test_formal_a4_calibration_plan_gate_v1.py'
)

if (Test-Path -LiteralPath $evidence) {
    throw "evidence directory already exists: $evidence"
}
[void](New-Item -ItemType Directory -Path $evidence)
$utf8 = New-Object System.Text.UTF8Encoding($false)
$results = @()

foreach ($test in $tests) {
    $stem = [System.IO.Path]::GetFileNameWithoutExtension($test)
    $label = 'wsl_' + $stem
    $info = New-Object System.Diagnostics.ProcessStartInfo
    $info.FileName = 'C:\Windows\System32\wsl.exe'
    $info.Arguments = ('-d Ubuntu-22.04 -- ' + $wslPython +
        ' -B ' + $wslTools + '/' + $test)
    $info.WorkingDirectory = $root
    $info.UseShellExecute = $false
    $info.CreateNoWindow = $true
    $info.RedirectStandardOutput = $true
    $info.RedirectStandardError = $true
    $process = New-Object System.Diagnostics.Process
    $process.StartInfo = $info
    if (-not $process.Start()) {
        throw "failed to start $label"
    }
    $stdout = $process.StandardOutput.ReadToEnd()
    $stderr = $process.StandardError.ReadToEnd()
    $process.WaitForExit()
    [System.IO.File]::WriteAllText(
        (Join-Path $evidence ($label + '.stdout.txt')), $stdout, $utf8)
    [System.IO.File]::WriteAllText(
        (Join-Path $evidence ($label + '.stderr.txt')), $stderr, $utf8)
    [System.IO.File]::WriteAllText(
        (Join-Path $evidence ($label + '.exit_code.txt')),
        ([string]$process.ExitCode + "`n"), $utf8)
    $results += [ordered]@{
        test = $test
        wsl_exit_code = $process.ExitCode
    }
}

$failed = @($results | Where-Object { $_.wsl_exit_code -ne 0 }).Count -gt 0
$summary = [ordered]@{
    schema = 'skillformer_k_a4_local_synthetic_test_summary_v1'
    attempt = 2
    status = if ($failed) { 'FAILED' } else { 'PASS' }
    prior_attempt_preserved = $true
    prior_attempt_disposition = 'WINDOWS_PASS_WSL_STARTUP_E_ACCESSDENIED'
    scope = 'LOCAL_SYNTHETIC_ONLY'
    wsl_interpreter = $wslPython
    results = $results
    server_connection = $false
    network = $false
    real_or_mini_data_read = $false
    numeric_array_file_opened = $false
    future_or_target_read = $false
    gpu = $false
    install = $false
    actual_K_run = $false
    actual_K_frozen = $false
    A4_run = $false
}
[System.IO.File]::WriteAllText(
    (Join-Path $evidence 'summary.json'),
    (($summary | ConvertTo-Json -Depth 8 -Compress) + "`n"), $utf8)

if ($failed) { exit 1 }
exit 0
