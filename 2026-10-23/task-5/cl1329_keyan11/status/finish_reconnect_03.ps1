# research 11, 2026-12-24. Drop of 12-24 between 02:17 and 03:17: S5 waiter look #11383 empty, #11386 rc 255 (241 port 22 timed out).
# Read-only check 04:18:30: WiFi Pure connected, NEWSLAB215 connected, NEWSLAB442 down; 241/133/139 port 22 closed, 142 open.
# No other reconnect record for this drop in net_tools\records (last one 12-22 18:46). Same case as 12-21 17:43 and 12-22 02:07:
# VPN step only. rasdial NEWSLAB442 (two tries), leaves WiFi and NEWSLAB215 alone, asks for no password, port 22 test, record.
$log = 'D:\Codex\2026-10-23\task-5\net_tools\records\reconnect_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '_vpn_only.txt'
function Write-Rec([string]$t) { $line = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss') + ' ' + $t; Add-Content -Path $log -Value $line -Encoding utf8; Write-Output $line }
function Test-Port22([string]$h) {
    $t = New-Object Net.Sockets.TcpClient
    try { $r = $t.BeginConnect($h, 22, $null, $null); $ok = $r.AsyncWaitHandle.WaitOne(6000) -and $t.Connected } catch { $ok = $false }
    $t.Close(); return $ok
}
Write-Rec 'drop of 12-24 (S5 waiter #11386 rc 255 at 04:18): WiFi connected, NEWSLAB215 connected, NEWSLAB442 down; VPN 442 step only'
if (-not (netsh wlan show interfaces | Select-String '^\s*State\s*:\s*connected')) { Write-Rec 'STOP wifi not connected'; exit 2 }
$code = 1
for ($k = 1; $k -le 2 -and $code -ne 0; $k++) {
    rasdial NEWSLAB442 | Out-Null
    $code = $LASTEXITCODE
    Write-Rec ('rasdial NEWSLAB442 try ' + $k + ' exit ' + $code)
    if ($code -ne 0) { Start-Sleep -Seconds 10 }
}
Get-VpnConnection | ForEach-Object { Write-Rec ('AFTER vpn ' + $_.Name + ' ' + $_.ConnectionStatus) }
foreach ($h in '10.4.42.133', '10.4.42.139', '10.4.42.241', '10.2.15.142') { Write-Rec ('port22 ' + $h + ' ' + $(if (Test-Port22 $h) { 'OPEN' } else { 'NO' })) }
Write-Rec ('record ' + $log)
