$ErrorActionPreference = 'Stop'

$root = 'D:\Codex\Skillformer'
$tools = Join-Path $root 'aris-handoff\tools'
$evidence = Join-Path $PSScriptRoot 'LOCAL_SYNTHETIC_TEST_ATTEMPT1'
$windowsPython = 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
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

function Invoke-EvidenceProcess {
    param(
        [string]$Label,
        [string]$FileName,
        [string]$Arguments,
        [string]$WorkingDirectory
    )
    $info = New-Object System.Diagnostics.ProcessStartInfo
    $info.FileName = $FileName
    $info.Arguments = $Arguments
    $info.WorkingDirectory = $WorkingDirectory
    $info.UseShellExecute = $false
    $info.CreateNoWindow = $true
    $info.RedirectStandardOutput = $true
    $info.RedirectStandardError = $true
    $process = New-Object System.Diagnostics.Process
    $process.StartInfo = $info
    if (-not $process.Start()) {
        throw "failed to start $Label"
    }
    $stdout = $process.StandardOutput.ReadToEnd()
    $stderr = $process.StandardError.ReadToEnd()
    $process.WaitForExit()
    [System.IO.File]::WriteAllText(
        (Join-Path $evidence ($Label + '.stdout.txt')), $stdout, $utf8)
    [System.IO.File]::WriteAllText(
        (Join-Path $evidence ($Label + '.stderr.txt')), $stderr, $utf8)
    [System.IO.File]::WriteAllText(
        (Join-Path $evidence ($Label + '.exit_code.txt')),
        ([string]$process.ExitCode + "`n"), $utf8)
    return $process.ExitCode
}

$results = @()
foreach ($test in $tests) {
    $stem = [System.IO.Path]::GetFileNameWithoutExtension($test)
    $windowsCode = Invoke-EvidenceProcess `
        -Label ('windows_' + $stem) `
        -FileName $windowsPython `
        -Arguments ('-B "' + (Join-Path $tools $test) + '"') `
        -WorkingDirectory $tools
    $wslCode = Invoke-EvidenceProcess `
        -Label ('wsl_' + $stem) `
        -FileName 'C:\Windows\System32\wsl.exe' `
        -Arguments ('-d Ubuntu-22.04 -- ' + $wslPython + ' -B ' + $wslTools + '/' + $test) `
        -WorkingDirectory $root
    $results += [ordered]@{
        test = $test
        windows_exit_code = $windowsCode
        wsl_exit_code = $wslCode
    }
}

$failed = @($results | Where-Object {
    $_.windows_exit_code -ne 0 -or $_.wsl_exit_code -ne 0
}).Count -gt 0
$summary = [ordered]@{
    schema = 'skillformer_k_a4_local_synthetic_test_summary_v1'
    status = if ($failed) { 'FAILED' } else { 'PASS' }
    scope = 'LOCAL_SYNTHETIC_ONLY'
    windows_interpreter = $windowsPython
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

if ($summary.status -ne 'PASS') {
    exit 1
}
exit 0
