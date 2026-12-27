# r2 supersedes reconnect_wifi_vpn.ps1 (6679efc6): the WiFi stays disconnected 60 s before the reconnect (user 12-12 00:43:
# "wifi重连需要间隔一分钟"; r1 waited 3 s), and the port test also covers 10.4.42.139.
# Reconnect WiFi once, then both VPNs (user rule 2026-12-08 01:24): the WiFi profile gives a new random MAC on every
# connect, and only after that new connect does the VPN pass traffic. Run once per timeout episode; never loop it.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File reconnect_wifi_vpn_r2.ps1 [-WifiProfile Pure] [-Iface WLAN]
# Record: net_tools\records\reconnect_<yyyyMMdd_HHmmss>.txt (PC clock on every line). Asks for no password: both VPN
# entries have saved credentials; if rasdial asks for one or fails twice, the record says so and the script stops.
param([string]$WifiProfile = 'Pure', [string]$Iface = 'WLAN')
$dir = Join-Path $PSScriptRoot 'records'
New-Item -ItemType Directory -Force $dir | Out-Null
$log = Join-Path $dir ('reconnect_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.txt')
function Write-Rec([string]$t) { $line = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss') + ' ' + $t; Add-Content -Path $log -Value $line -Encoding utf8; Write-Output $line }
function Write-Wifi([string]$tag) {
    netsh wlan show interfaces | Select-String 'Physical address|^\s*State|^\s*SSID|^\s*Profile' | ForEach-Object { Write-Rec ($tag + ' ' + $_.Line.Trim()) }
}
function Test-Port22([string]$h) {
    $t = New-Object Net.Sockets.TcpClient
    try { $r = $t.BeginConnect($h, 22, $null, $null); $ok = $r.AsyncWaitHandle.WaitOne(6000) -and $t.Connected } catch { $ok = $false }
    $t.Close(); return $ok
}
$vpns = @('NEWSLAB442', 'NEWSLAB215')
Write-Wifi 'BEFORE'
Get-VpnConnection | ForEach-Object { Write-Rec ('BEFORE vpn ' + $_.Name + ' ' + $_.ConnectionStatus) }
foreach ($v in $vpns) { rasdial $v /disconnect | Out-Null; Write-Rec ('rasdial ' + $v + ' /disconnect exit ' + $LASTEXITCODE) }
netsh wlan disconnect interface=$Iface | Out-Null
Write-Rec ('wifi disconnect exit ' + $LASTEXITCODE)
Write-Rec 'wifi wait 60 s before reconnect'
Start-Sleep -Seconds 60
netsh wlan connect name=$WifiProfile interface=$Iface | Out-Null
Write-Rec ('wifi connect ' + $WifiProfile + ' exit ' + $LASTEXITCODE)
$up = $false
for ($i = 0; $i -lt 30; $i++) {
    Start-Sleep -Seconds 2
    if (netsh wlan show interfaces | Select-String '^\s*State\s*:\s*connected') { $up = $true; break }
}
Write-Rec ('wifi connected ' + $up)
Write-Wifi 'AFTER'
if (-not $up) { Write-Rec 'STOP wifi did not come back within 60 s'; exit 2 }
Start-Sleep -Seconds 5
foreach ($v in $vpns) {
    $code = 1
    for ($k = 1; $k -le 2 -and $code -ne 0; $k++) {
        rasdial $v | Out-Null
        $code = $LASTEXITCODE
        Write-Rec ('rasdial ' + $v + ' try ' + $k + ' exit ' + $code)
        if ($code -ne 0) { Start-Sleep -Seconds 10 }
    }
}
Get-VpnConnection | ForEach-Object { Write-Rec ('AFTER vpn ' + $_.Name + ' ' + $_.ConnectionStatus) }
foreach ($h in '10.4.42.133', '10.4.42.139', '10.4.42.241', '10.2.15.142') { Write-Rec ('port22 ' + $h + ' ' + $(if (Test-Port22 $h) { 'OPEN' } else { 'NO' })) }
Write-Rec ('record ' + $log)
