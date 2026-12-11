param(
    [Parameter(Mandatory)]
    [ValidateRange(1, 9999)]
    [int] $Sample
)
$ErrorActionPreference = 'Stop'
$run = $PSScriptRoot
$root = (Get-Item -LiteralPath $run).Parent.Parent.FullName
$python = 'C:/Users/12254/AppData/Local/Programs/Python/Python39/python.exe'
$wrapper = Join-Path $root 'cl131_post_seed2_tools/phase_b/ssh_log.py'
$request = Join-Path $run 'read_241_cl826_score.sh'
$expected = 'af3c4052e73eb3c0d8af488810adbabed333353560d726076720c83f8813c1b1'
if ((Get-FileHash -LiteralPath $request -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expected) {
    throw 'Scoring status request differs'
}
$stem = Join-Path $run ('records/read_241_score_{0:00}' -f $Sample)
$stdout = "$stem.wrapper.stdout.txt"
$stderr = "$stem.wrapper.stderr.txt"
if ((Test-Path -LiteralPath $stdout) -or (Test-Path -LiteralPath $stderr)) {
    throw 'Score readback receipt already exists'
}
& $python -B -X utf8 $wrapper '10.4.42.241' --script $request --timeout 42 1> $stdout 2> $stderr
$rc = $LASTEXITCODE
$lines = Get-Content -LiteralPath $stdout
$lines | Where-Object { $_ -match '2026-12-01T|^SCORE_PARTS_DONE |^SCORE_EXIT |^CL826_READOUT |^SCORE_ARM_COMPLETE |^P3_PASS |^\[ssh_log\]' }
Get-Content -LiteralPath $stderr -Tail 10
if ($rc -ne 0 -or $lines[-1] -notmatch 'rc=0$') {
    exit 2
}
exit 0
