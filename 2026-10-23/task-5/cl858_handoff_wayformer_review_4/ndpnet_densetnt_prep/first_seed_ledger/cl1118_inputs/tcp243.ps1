Get-Date -Format o
Write-Output "Expected an SSH TCP connection to 243. No credentials or application data sent."
$client = [System.Net.Sockets.TcpClient]::new()
try {
    $attempt = $client.ConnectAsync("10.4.42.243",22)
    if ($attempt.Wait(45000)) { Write-Output $client.Connected } else { Write-Output 'Timeout at 45 seconds' }
} catch {Write-Output $_.Exception.GetBaseException().Message} finally {$client.Dispose()}
Get-Date -Format o
