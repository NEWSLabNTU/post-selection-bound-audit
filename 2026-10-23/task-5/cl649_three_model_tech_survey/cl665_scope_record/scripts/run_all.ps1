# CL665 part B runner. usage: run_all.ps1 -Run run1
# Order: digests (plan, scripts, records) -> B1 shared scan x4 -> tests -> B2 classify -> B3 direct + compare -> digests again.
# Reads: the four subagent records of this session, this task directory. Writes: only records\<Run>\ (must not exist).
param([Parameter(Mandatory=$true)][string]$Run)
$ErrorActionPreference = 'Continue'
$base = 'D:\Codex\2026-10-23\task-5\cl649_three_model_tech_survey\cl665_scope_record'
$out  = Join-Path $base "records\$Run"
if (Test-Path -LiteralPath $out) { "STOP: $out exists; choose a new run name"; exit 2 }
New-Item -ItemType Directory -Path $out | Out-Null
$scan = 'D:\Codex\2026-10-23\task-5\cl637_reviewer_tools_v4\scan_session.py'
$sub  = 'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\da22d257-6cb0-4881-a19f-1ddcb4e8efb7\subagents'
$marker = 'cl649_three_model_tech_survey'
$agents = [ordered]@{ 'densetnt'='aeb1d56d1c7d83ee8'; 'ndpnet'='a682f7797ac8c54e2'; 'beyond_accuracy'='a6629b35492b0d1ab'; 'demo_fmae'='ade08edf03533acf1' }
function Sha($p) { (Get-FileHash -Algorithm SHA256 -LiteralPath $p).Hash.ToLower() }
$log = Join-Path $out 'run_all.stdout.txt'
& {
  "run $Run started $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')"
  "plan sha256 before  " + (Sha (Join-Path $base 'ACCEPTANCE_PLAN_CL665_B.md'))
  foreach ($s in 'scope_paths.py','run_tests.py','run_all.ps1') { "script sha256 before $s " + (Sha (Join-Path $base "scripts\$s")) }
  "scan tool sha256    " + (Sha $scan)
  "## directory listing of the subagent record folder (names, sizes, times)"
  Get-ChildItem -LiteralPath $sub | ForEach-Object { "{0}`t{1}`t{2}" -f $_.Name, $_.Length, $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss') }
  foreach ($k in $agents.Keys) { $f = Join-Path $sub ("agent-" + $agents[$k] + ".jsonl"); if (Test-Path -LiteralPath $f) { "record sha256 $k " + (Sha $f) } else { "record MISSING $k $f" } }

  "## B1 shared scan, one run per subagent record"
  $pairsScan = @(); $pairsRec = @()
  foreach ($k in $agents.Keys) {
    $f = Join-Path $sub ("agent-" + $agents[$k] + ".jsonl")
    $o = Join-Path $out "scan_$k.txt"
    "--- $k"
    python -I $scan --transcript $f --start-marker $marker --out $o
    "B1 $k scan rc=$LASTEXITCODE (expected 0)"
    $pairsScan += "$k=$o"; $pairsRec += "$k=$f"
  }

  "## tests (pass and must-fail cases)"
  python -I (Join-Path $base 'scripts\run_tests.py') --scan-tool $scan --real-scan (Join-Path $out 'scan_ndpnet.txt') --work (Join-Path $out 'tests')
  "tests rc=$LASTEXITCODE (expected 0)"

  "## B2 classify the paths that appear in the four scan outputs"
  python -I (Join-Path $base 'scripts\scope_paths.py') classify-scan --out (Join-Path $out 'b2_scan_paths.tsv') @pairsScan
  "B2 rc=$LASTEXITCODE (expected 0)"

  "## B3 direct reading of the four records, untruncated, including calls before the marker"
  python -I (Join-Path $base 'scripts\scope_paths.py') direct --marker $marker --out (Join-Path $out 'b3_direct_paths.tsv') @pairsRec
  "B3 direct rc=$LASTEXITCODE (expected 0)"
  python -I (Join-Path $base 'scripts\scope_paths.py') compare --scan-tsv (Join-Path $out 'b2_scan_paths.tsv') --direct-tsv (Join-Path $out 'b3_direct_paths.tsv')
  "B3 compare rc=$LASTEXITCODE (expected 0)"

  "plan sha256 after   " + (Sha (Join-Path $base 'ACCEPTANCE_PLAN_CL665_B.md'))
  foreach ($s in 'scope_paths.py','run_tests.py','run_all.ps1') { "script sha256 after  $s " + (Sha (Join-Path $base "scripts\$s")) }
  foreach ($k in $agents.Keys) { $f = Join-Path $sub ("agent-" + $agents[$k] + ".jsonl"); "record sha256 after $k " + (Sha $f) }
  "run $Run finished $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')"
} 2>&1 | Tee-Object -FilePath $log
