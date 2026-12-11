$ErrorActionPreference = 'Stop'
Find-NetRoute -RemoteIPAddress '10.2.15.118' | Select-Object InterfaceAlias,InterfaceIndex,DestinationPrefix,NextHop,IPAddress,RouteMetric | ConvertTo-Json -Depth 3
