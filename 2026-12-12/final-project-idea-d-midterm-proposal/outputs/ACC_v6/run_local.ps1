# Run this file in the user's ordinary local Windows PowerShell after extracting the package.
# No changes to MATLAB preferences, security settings, or existing result folders.
param([switch]$Rerun)
$ErrorActionPreference = 'Stop'
$matlab = 'D:\Matlab\bin\matlab.exe'
$parent = 'D:\汽车动力学与控制\final project'
$source = (Get-Item -LiteralPath $PSScriptRoot).FullName
$target = Join-Path $parent 'ACC_v6'
if ($Rerun -and -not (Test-Path -LiteralPath $matlab -PathType Leaf)) { throw "MATLAB not found: $matlab" }
if ($source -ne $target) {
    if (Test-Path -LiteralPath $target) { throw "Destination already exists. Nothing overwritten. Run from the existing project or move that folder first: $target" }
    if (-not (Test-Path -LiteralPath $parent -PathType Container)) { throw "Missing parent: $parent" }
    New-Item -Path $target -ItemType Directory -ErrorAction Stop | Out-Null
    $items = 'run_acc.m','protocol.json','run_local.ps1','experiment.py','diagnostics.py','figures.py','README.md','requirements.txt','ACC_results.pdf','results','figures','data','matlab_results','compare.py','report','verify_single_follower.m','review_transition_windows.m','plot_report_checks.m'
    foreach ($name in $items) {
        $file = Join-Path $source $name
        if (Test-Path -LiteralPath $file) { Copy-Item -LiteralPath $file -Destination $target -Recurse -ErrorAction Stop }
    }
}
Write-Output "Project: $target"
if (-not $Rerun) { return }
$fresh = Join-Path $target ('rerun_' + (Get-Date -Format 'yyyyMMdd_HHmmss'))
New-Item -Path $fresh -ItemType Directory -ErrorAction Stop | Out-Null
foreach ($name in 'run_acc.m','verify_single_follower.m','review_transition_windows.m','plot_report_checks.m','protocol.json','results') {
    Copy-Item -LiteralPath (Join-Path $target $name) -Destination $fresh -Recurse
}
Push-Location -LiteralPath $fresh
try {
    $lines = & $matlab -batch "disp(version); fprintf('det(A) = %.0f\n',det([1 2;3 4]));"
    $status = $LASTEXITCODE
    $lines | Write-Output
    if ($status -ne 0 -or -not ($lines -match '^\s*det\(A\) = -2\s*$')) { throw 'MATLAB test failed. run_acc was not started.' }
    & $matlab -batch "run_acc; verify_single_follower; review_transition_windows; plot_report_checks;"
    if ($LASTEXITCODE -ne 0) { throw 'MATLAB run failed. Inspect the preceding MATLAB output.' }
    Write-Output "Finished: $fresh\matlab_results"
} finally {
    Pop-Location
}


