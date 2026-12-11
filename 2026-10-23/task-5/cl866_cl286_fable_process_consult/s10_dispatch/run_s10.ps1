param(
    [switch]$UserForwarded,
    [Parameter(Mandatory=$true)][ValidatePattern('^[0-9a-f]{64}$')][string]$DispatchSha
)
$ErrorActionPreference = 'Stop'
if (-not $UserForwarded) { throw 'User forwarding is required; preparation is not approval.' }
$s10Root = $PSScriptRoot
$py = 'C:/Users/12254/AppData/Local/Programs/Python/Python39/python.exe'
$s9Root = 'D:/Codex/2026-10-23/task-5/cl286_noise_controls_execution/c849/s9_ack_contract_01'
$templateSha = 'a921cd3513677fe48c5f81336f69d8234367f4c603b215b962d8f9b33838e75a'
$digestPath = Join-Path $s10Root 'AUTHORIZATION_ACTIVATED_SHA256.txt'
if ((Get-FileHash -LiteralPath $digestPath -Algorithm SHA256).Hash.ToLower() -ne '6963659c979f0945885f52cb9298da73851662fb9bb75499aa7e08e5600dad92') { throw 'Activation digest record mismatch' }
$activeSha = (Get-Content -LiteralPath $digestPath -Raw).Trim()
$activation = Join-Path $s10Root 'activate_authorization.py'
if ((Get-FileHash -LiteralPath $activation -Algorithm SHA256).Hash.ToLower() -ne '3da513e6b2f21851cddce912cca88add057e267f15c1cd1a97ca20559e2d8dbb') { throw 'Activation script mismatch' }
$entry = Join-Path $s9Root 'continuation_entry.py'
if ((Get-FileHash -LiteralPath $entry -Algorithm SHA256).Hash.ToLower() -ne '98ac7cda09a5c3625d7e2ea2f24360f31ab84373629d329c6e1b2c27a45c52fe') { throw 'Entry mismatch' }
$records = Join-Path $s10Root 'execution_records'
foreach ($target in @($records,(Join-Path $s10Root 'AUTHORIZATION_S10_ACTIVE.json'),(Join-Path $s9Root 'future_records'),(Join-Path $s9Root 'future_ssh_records'))) {
    if (Test-Path -LiteralPath $target) { throw "Occupied destination: $target" }
}
New-Item -ItemType Directory -Path $records | Out-Null
$env:PYTHONIOENCODING = 'utf-8'
& $py -B $activation --user-forwarded --template-sha $templateSha --activated-sha $activeSha --dispatch-sha $DispatchSha 1> (Join-Path $records 'ACTIVATE.stdout.txt') 2> (Join-Path $records 'ACTIVATE.stderr.txt')
$activateExit = $LASTEXITCODE
[IO.File]::WriteAllText((Join-Path $records 'ACTIVATE.exit.txt'),[string]$activateExit)
if ($activateExit -ne 0) { throw 'Authority activation failed; no entry invocation' }
& $py -B $entry --future-authorization (Join-Path $s10Root 'AUTHORIZATION_S10_ACTIVE.json') --future-authorization-sha $activeSha 1> (Join-Path $records 'ENTRY.stdout.txt') 2> (Join-Path $records 'ENTRY.stderr.txt')
$entryExit = $LASTEXITCODE
[IO.File]::WriteAllText((Join-Path $records 'ENTRY.exit.txt'),[string]$entryExit)
if ($entryExit -ne 0) { throw 'Entry stopped; preserve records and report, do not retry' }
Write-Output 'S10 entry returned zero; inspect native case evidence before claiming acceptance.'
