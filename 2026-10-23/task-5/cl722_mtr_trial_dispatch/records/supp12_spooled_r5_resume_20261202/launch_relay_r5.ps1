$ErrorActionPreference = 'Stop'
$root = (Get-Item -LiteralPath (Join-Path $PSScriptRoot '..\..\..')).FullName
$checks = @{ 'relay_pc_r5.py' = '3025f2da65f01b6cfcf5b85aa141c9391bf56782e419582403ec132b07b3b0bc'; 'relay_receipt_142_r4.py' = 'fabce2b24b5bf2fce7158df718a9c36f897c93e4f2b2443b269a382bceae0e93'; 'resume_binding_r3.json' = '6244b8e0a7f16cb384c9bae20f332db1171a7cf1b0f616371819ee081c1b9dd0'; 'stage_relay_r4_142.sh' = 'c081e38fda4c7eaae35b2a0bf0d66c1b69f7a4d1dd535060a309d8c343050319' }
foreach ($name in $checks.Keys) {
    if ((Get-FileHash -LiteralPath (Join-Path $PSScriptRoot $name) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $checks[$name]) { throw 'Candidate bytes changed' }
}
$stage = Get-Content -LiteralPath (Join-Path $PSScriptRoot '142_stage_r4_meta.json') -Raw | ConvertFrom-Json
$proof = Join-Path $PSScriptRoot '142_stage_r4_stdout.txt'
if ($stage.rc -ne 0 -or $stage.request_sha256 -ne $checks['stage_relay_r4_142.sh'] -or (Get-FileHash -LiteralPath $proof -Algorithm SHA256).Hash.ToLowerInvariant() -ne $stage.stdout_sha256) { throw 'Verified r3 stage receipt is required' }
$receipt = [IO.File]::Open((Join-Path $PSScriptRoot 'nuplan_r5_launch.json'), [IO.FileMode]::CreateNew)
try {
    $python = (Get-Command python.exe -CommandType Application | Select-Object -First 1).Source
    $program = Join-Path $PSScriptRoot 'relay_pc_r5.py'
    $stdout = Join-Path $PSScriptRoot 'nuplan_r5.stdout.txt'
    $stderr = Join-Path $PSScriptRoot 'nuplan_r5.stderr.txt'
    if ((Test-Path -LiteralPath $stdout) -or (Test-Path -LiteralPath $stderr)) { throw 'Run output already exists' }
    $process = Start-Process -FilePath $python -ArgumentList @('-B', ('"' + $program + '"')) -WorkingDirectory $root -WindowStyle Hidden -RedirectStandardOutput $stdout -RedirectStandardError $stderr -PassThru
    $record = [ordered]@{ pid=$process.Id; started=(Get-Date).ToString('o'); controller_sha256=$checks['relay_pc_r5.py']; receiver_sha256=$checks['relay_receipt_142_r4.py']; recovery_sha256=$checks['resume_binding_r3.json']; mode='requires_normal_completion'; stdout=$stdout; stderr=$stderr }
    $bytes = [Text.UTF8Encoding]::new($false).GetBytes(($record | ConvertTo-Json -Compress) + "`n")
    $receipt.Write($bytes, 0, $bytes.Length)
} finally { $receipt.Dispose() }
