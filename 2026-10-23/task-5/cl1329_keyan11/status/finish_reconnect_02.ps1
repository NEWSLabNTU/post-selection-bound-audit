# research 11, 2026-12-21. Copy of finish_reconnect_01.ps1 with the record's first line no longer naming the 12-20 drop.
# because WiFi came back a few seconds after its 60 s limit. This script does the remaining steps of r2 only: rasdial both VPNs (two tries each),
# port 22 test, record. It does not touch the WiFi and asks for no password.
$log = 'D:\Codex\2026-10-23\task-5\net_tools\records\reconnect_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '_vpn_only.txt'
function Write-Rec([string]$t) { $line = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss') + ' ' + $t; Add-Content -Path $log -Value $line -Encoding utf8; Write-Output $line }
function Test-Port22([string]$h) {
    $t = New-Object Net.Sockets.TcpClient
    try { $r = $t.BeginConnect($h, 22, $null, $null); $ok = $r.AsyncWaitHandle.WaitOne(6000) -and $t.Connected } catch { $ok = $false }
    $t.Close(); return $ok
}
Write-Rec 'drop of 12-21 16:56 (a03 waiter looks rc 255): WiFi connected, NEWSLAB442 down; VPN step only'
if (-not (netsh wlan show interfaces | Select-String '^\s*State\s*:\s*connected')) { Write-Rec 'STOP wifi not connected'; exit 2 }
foreach ($v in @('NEWSLAB442', 'NEWSLAB215')) {
    $code = 1
    for ($k = 1; $k -le 2 -and $code -ne 0; $k++) {
        rasdial $v | Out-Null
        $code = $LASTEXITCODE
        Write-Rec ('rasdial ' + $v + ' try ' + $k + ' exit ' + $code)
        if ($code -ne 0) { Start-Sleep -Seconds 10 }
    }
}
Get-VpnConnection | ForEach-Object { Write-Rec ('AFTER vpn ' + $_.Name + ' ' + $_.ConnectionStatus) }
foreach ($h in '10.4.42.139', '10.4.42.241', '10.4.42.243', '10.2.15.142') { Write-Rec ('port22 ' + $h + ' ' + $(if (Test-Port22 $h) { 'OPEN' } else { 'NO' })) }
Write-Rec ('record ' + $log)
