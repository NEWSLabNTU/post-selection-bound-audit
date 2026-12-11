$ErrorActionPreference = 'Stop'
$root = (Get-Item -LiteralPath (Join-Path $PSScriptRoot '..\..\..')).FullName
$checks = @{ 'relay_pc_r3.py' = '97524eac8ebb7df94d6249691ad1d00a28e1901a00f1c12252485a82441db55b'; 'relay_receipt_142_r3.py' = '69bcc30f60cf838aa8cdedced6278511bd87410271fb555a56ccef329f45792f'; 'resume_binding_r3.json' = '6244b8e0a7f16cb384c9bae20f332db1171a7cf1b0f616371819ee081c1b9dd0'; 'stage_relay_r3_142.sh' = '0c3bcf00b8bc3d91f2921a389977b6f23759bbbb17943da5bbd458a39ac600ae' }
foreach ($name in $checks.Keys) {
    if ((Get-FileHash -LiteralPath (Join-Path $PSScriptRoot $name) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $checks[$name]) { throw 'Candidate bytes changed' }
}
$stage = Get-Content -LiteralPath (Join-Path $PSScriptRoot '142_stage_r3_meta.json') -Raw | ConvertFrom-Json
$proof = Join-Path $PSScriptRoot '142_stage_r3_stdout.txt'
if ($stage.rc -ne 0 -or $stage.request_sha256 -ne $checks['stage_relay_r3_142.sh'] -or (Get-FileHash -LiteralPath $proof -Algorithm SHA256).Hash.ToLowerInvariant() -ne $stage.stdout_sha256) { throw 'Verified r3 stage receipt is required' }
$receipt = [IO.File]::Open((Join-Path $PSScriptRoot 'nuplan_r3_launch.json'), [IO.FileMode]::CreateNew)
try {
    $python = (Get-Command python.exe -CommandType Application | Select-Object -First 1).Source
    $program = Join-Path $PSScriptRoot 'relay_pc_r3.py'
    $stdout = Join-Path $PSScriptRoot 'nuplan_r3.stdout.txt'
    $stderr = Join-Path $PSScriptRoot 'nuplan_r3.stderr.txt'
    if ((Test-Path -LiteralPath $stdout) -or (Test-Path -LiteralPath $stderr)) { throw 'Run output already exists' }
    $process = Start-Process -FilePath $python -ArgumentList @('-B', ('"' + $program + '"')) -WorkingDirectory $root -WindowStyle Hidden -RedirectStandardOutput $stdout -RedirectStandardError $stderr -PassThru
    $record = [ordered]@{ pid=$process.Id; started=(Get-Date).ToString('o'); controller_sha256=$checks['relay_pc_r3.py']; receiver_sha256=$checks['relay_receipt_142_r3.py']; recovery_sha256=$checks['resume_binding_r3.json']; mode='requires_normal_completion'; stdout=$stdout; stderr=$stderr }
    $bytes = [Text.UTF8Encoding]::new($false).GetBytes(($record | ConvertTo-Json -Compress) + "`n")
    $receipt.Write($bytes, 0, $bytes.Length)
} finally { $receipt.Dispose() }
