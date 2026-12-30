$ErrorActionPreference = 'Stop'
$base = 'D:\Codex\2026-10-23\task-5'
if ((Get-Location).Path -cne $base) {throw 'wrong cwd'}
$exe = Join-Path $base 'cl131_post_seed2_tools\phase_b\ssh_log.py'
$log = Join-Path $base 'cl131_post_seed2_tools\phase_b\ssh_log'
$req = Join-Path $PSScriptRoot 'card27_241_r2.sh'
$rec = Join-Path $PSScriptRoot 'records\slot.txt'
function Confirm-WFInput([string]$path,[string]$sha) {
    if ((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower() -cne $sha) {throw "changed $path"}
}
Confirm-WFInput $exe 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
Confirm-WFInput $req '189f162e1462cb187d67bd4e15552c9daf4b4a8a03b7f002d2916654a181f4f5'
Confirm-WFInput "$PSScriptRoot\records\precheck.txt" '542a05b9d7e3cb26222c9ad46aed5a3b65a8df408b53e257db3144e6e65f1174'
Confirm-WFInput "$PSScriptRoot\records\commands_before.tsv" '1f8e7563323b7953867678d88e2b1b57c924745381646da8c40eb29320a4d08b'
Confirm-WFInput "$base\cl_mainline_coord_resume_20261226\takeover\ORDER_CARD27_241_WF_20261227.md" 'a0a062d8adad7598552691bd569a17871ecf9a1fe95525f6032ad13d0cc00da3'
Confirm-WFInput "$base\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_CARD27_241_WF_20261227.txt" '6d515c24b2b54657043df9499e10e2b6fed4a8138ae693063c6eca137d64d6ec'
$ids = @(Get-ChildItem -LiteralPath $log -Directory -Name -Force | ForEach-Object { if ($_ -match '^(\d+)_') { [int]$Matches[1] } else { -1 } })
$next = $ids.Count + 1
$conflict = $ids -contains $next
$line = "$(Get-Date -Format o) directories=$($ids.Count) next=$next collision=$conflict no_other_calls_opened=True"
$h=[IO.File]::Open($rec,'CreateNew')
try { $b=[Text.Encoding]::UTF8.GetBytes($line+[char]10);$h.Write($b,0,$b.Length) } finally { $h.Dispose() }
Write-Output $line
if ($conflict) {throw 'conflict'}
Write-Output "python -IB -X utf8 $exe 10.4.42.241 --script $req --timeout 60"
python -IB -X utf8 $exe 10.4.42.241 --script $req --timeout 60
$rc=$LASTEXITCODE
Write-Output "outer_exit=$rc time=$(Get-Date -Format o)"
exit $rc
