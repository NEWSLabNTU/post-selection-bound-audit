$ErrorActionPreference = 'Stop'
$old = Get-Item -LiteralPath (Join-Path $PSScriptRoot '..\supp08_09_20261201')
$root = (Get-Item -LiteralPath (Join-Path $PSScriptRoot '..\..\..')).FullName
$pc = Join-Path $old.FullName 'relay_pc_08_candidate.py'
$receiver = Join-Path $old.FullName 'relay_receipt_142_candidate.py'
$stage = Join-Path $old.FullName 'stage_relay_receiver_142_candidate.sh'
$pcHash = '0644af5e59cd6e6f0228b92c7e6050b7066bebbef50478263feef8a45e8c279b'
$receiverHash = 'bf8d668c03e65fa0c691bc60917b7e4c87d6273eabf7e38cde2fe0030686da6d'
$stageHash = '5fb42fa70a3f8d2692fa96f14cb2590b97ece33b4a566876ed2a34524c9feeb6'
foreach ($test in @(@($pc,$pcHash), @($receiver,$receiverHash), @($stage,$stageHash))) {
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $test[0]).Hash.ToLower() -ne $test[1]) { throw 'Executable binding differs' }
}
$deployed = Get-Content -LiteralPath (Join-Path $PSScriptRoot '142_receiver_stage_meta.json') -Raw | ConvertFrom-Json
if ($deployed.rc -ne 0 -or $deployed.request_sha256 -ne $stageHash) { throw 'Receiver stage lacks its bound success receipt' }
$dout = Join-Path $PSScriptRoot '142_receiver_stage_stdout.txt'
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $dout).Hash.ToLower() -ne $deployed.stdout_sha256 -or
        -not (Select-String -LiteralPath $dout -Pattern '^relay_receipt_142_candidate\.py: OK$' -Quiet)) { throw 'Receiver checksum receipt differs' }
$events = Join-Path $old.FullName 'relay_resume_candidate_events.jsonl'
if (Test-Path -LiteralPath $events) { throw 'Existing continuation events require a status readback' }
$q = "(Name='python.exe' OR Name='pythonw.exe' OR Name='python3.exe') AND (CommandLine LIKE '%supp06_relay_pc%' OR CommandLine LIKE '%relay_pc_08_candidate.py%')"
if (Get-CimInstance Win32_Process -Filter $q -ErrorAction Stop) { throw 'A relay controller is already present' }
$out = Join-Path $PSScriptRoot 'nuplan_01.stdout.txt'
$err = Join-Path $PSScriptRoot 'nuplan_01.stderr.txt'
$launch = Join-Path $PSScriptRoot 'nuplan_01_launch.json'
if ((Test-Path -LiteralPath $out) -or (Test-Path -LiteralPath $err) -or (Test-Path -LiteralPath $launch)) { throw 'Launch receipt scope in use' }
$python = (Get-Command python.exe -CommandType Application | Select-Object -First 1).Source
$p = Start-Process -FilePath $python -ArgumentList @('-B', ('"' + $pc + '"')) -WorkingDirectory $root `
    -RedirectStandardOutput $out -RedirectStandardError $err -PassThru -WindowStyle Hidden
$receipt = [ordered]@{pid=$p.Id; started=(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss.fffzzz');
    first=9; last=20; controller_sha256=$pcHash; receiver_sha256=$receiverHash; stage_sha256=$stageHash;
    stage_receipt=$deployed.n; stdout=$out; stderr=$err; event_log=$events}
$line = $receipt | ConvertTo-Json -Compress
$bytes = [Text.UTF8Encoding]::new($false).GetBytes($line + "`n")
$file = [IO.File]::Open($launch, [IO.FileMode]::CreateNew)
try { $file.Write($bytes, 0, $bytes.Length) } finally { $file.Dispose() }
$line
