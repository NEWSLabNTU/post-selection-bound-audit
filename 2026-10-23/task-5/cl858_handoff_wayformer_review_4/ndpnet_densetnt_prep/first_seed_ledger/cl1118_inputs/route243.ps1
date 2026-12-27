Get-Date -Format o
Write-Output "Expected for 243 SSH progress checks: local selected route to the assigned host. No network probe."
Find-NetRoute -RemoteIPAddress '10.4.42.243' | Select-Object InterfaceAlias,DestinationPrefix,RouteMetric,AddressFamily | Format-List
