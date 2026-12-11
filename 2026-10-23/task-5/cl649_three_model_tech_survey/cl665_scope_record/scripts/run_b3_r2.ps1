# CL665 part B, B3 only, with scope_paths_r2.py (see records\FIX_NOTE_B3_r2.md). usage: run_b3_r2.ps1 -Run run2
# Reads: the four subagent records, records\run1\b2_scan_paths.tsv. Writes: only records\<Run>\ (must not exist).
param([Parameter(Mandatory=$true)][string]$Run)
$ErrorActionPreference = 'Continue'
$base = 'D:\Codex\2026-10-23\task-5\cl649_three_model_tech_survey\cl665_scope_record'
$out  = Join-Path $base "records\$Run"
if (Test-Path -LiteralPath $out) { "STOP: $out exists; choose a new run name"; exit 2 }
New-Item -ItemType Directory -Path $out | Out-Null
$sub  = 'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\da22d257-6cb0-4881-a19f-1ddcb4e8efb7\subagents'
$marker = 'cl649_three_model_tech_survey'
$agents = [ordered]@{ 'densetnt'='aeb1d56d1c7d83ee8'; 'ndpnet'='a682f7797ac8c54e2'; 'beyond_accuracy'='a6629b35492b0d1ab'; 'demo_fmae'='ade08edf03533acf1' }
function Sha($p) { (Get-FileHash -Algorithm SHA256 -LiteralPath $p).Hash.ToLower() }
& {
  "run $Run started $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')"
  "plan sha256         " + (Sha (Join-Path $base 'ACCEPTANCE_PLAN_CL665_B.md'))
  "fix note sha256     " + (Sha (Join-Path $base 'records\FIX_NOTE_B3_r2.md'))
  foreach ($s in 'scope_paths.py','scope_paths_r2.py','run_b3_r2.ps1') { "script sha256 before $s " + (Sha (Join-Path $base "scripts\$s")) }
  "## diff scope_paths.py -> scope_paths_r2.py"
  git --no-pager diff --no-index --unified=1 (Join-Path $base 'scripts\scope_paths.py') (Join-Path $base 'scripts\scope_paths_r2.py')
  $pairsRec = @()
  foreach ($k in $agents.Keys) { $f = Join-Path $sub ("agent-" + $agents[$k] + ".jsonl"); "record sha256 $k " + (Sha $f); $pairsRec += "$k=$f" }
  "## B3 direct reading (r2)"
  python -I (Join-Path $base 'scripts\scope_paths_r2.py') direct --marker $marker --out (Join-Path $out 'b3_direct_paths.tsv') @pairsRec
  "B3 direct rc=$LASTEXITCODE (expected 0)"
  "## B3 compare against run1 B2"
  python -I (Join-Path $base 'scripts\scope_paths_r2.py') compare --scan-tsv (Join-Path $base 'records\run1\b2_scan_paths.tsv') --direct-tsv (Join-Path $out 'b3_direct_paths.tsv')
  "B3 compare rc=$LASTEXITCODE (expected 0)"
  foreach ($s in 'scope_paths_r2.py','run_b3_r2.ps1') { "script sha256 after  $s " + (Sha (Join-Path $base "scripts\$s")) }
  "run $Run finished $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')"
} 2>&1 | Tee-Object -FilePath (Join-Path $out 'run_b3_r2.stdout.txt')
