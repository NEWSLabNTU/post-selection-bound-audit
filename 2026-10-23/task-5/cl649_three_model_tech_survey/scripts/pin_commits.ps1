# CL649: pin each cloned repository to the commit the survey reads, and record it.
# Output: records\pin_commits.txt (observed vs expected printed per line).
$ErrorActionPreference = 'Stop'
$root = 'D:\Codex\2026-10-23\task-5\cl649_three_model_tech_survey'
$out  = Join-Path $root 'records\pin_commits.txt'
# name, expected prefix ('' = take remote default HEAD as cloned), origin of the expected value
$pins = @(
    @('UniTraj',      'dea7c744', 'C04 run_record.json import path UniTraj_dea7c744_worker_patch'),
    @('M2I',          'a0ac39245216c678cfd39dcbca6f121cc3d59da9', 'C03 handoff'),
    @('NDPNet',       '814544e98171f2bd1e27e63f99aa4ba6794f05ab', 'C03 handoff'),
    @('MTR_official', '', 'default branch HEAD at clone time'),
    @('DenseTNT',     '', 'default branch HEAD at clone time')
)
$lines = @("pin_commits run at $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')")
foreach ($p in $pins) {
    $name = $p[0]; $exp = $p[1]; $src = $p[2]
    $dir = Join-Path $root "repos\$name"
    $url = (git -C $dir remote get-url origin)
    if ($exp -ne '') {
        $full = (git -C $dir rev-parse --verify "$exp^{commit}")
        if ($LASTEXITCODE -ne 0) { $lines += "$name | expected $exp | observed UNRESOLVED | FAIL"; continue }
        git -C $dir -c advice.detachedHead=false checkout --quiet $full
        if ($LASTEXITCODE -ne 0) { $lines += "$name | checkout $full FAILED"; continue }
    }
    $head = (git -C $dir rev-parse HEAD)
    $date = (git -C $dir log -1 --format=%cI HEAD)
    $subj = (git -C $dir log -1 --format=%s HEAD)
    $dirty = (git -C $dir status --porcelain | Measure-Object).Count
    $match = if ($exp -eq '') { 'n/a' } elseif ($head.StartsWith($exp)) { 'MATCH' } else { 'MISMATCH' }
    $lines += "$name | url $url | expected '$exp' ($src) | observed HEAD $head | $match | commit date $date | subject: $subj | dirty files $dirty"
}
$lines | Out-File -FilePath $out -Encoding utf8
$lines
