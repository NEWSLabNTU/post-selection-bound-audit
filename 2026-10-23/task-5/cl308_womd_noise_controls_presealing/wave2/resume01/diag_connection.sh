#!/bin/bash
# Note 02 r2 A.1 / B.2 style diagnosis of a connection failure: raw local network state towards 241.  Changes nothing.
echo "now $(date '+%F %T %z')"
echo "--- ping 241"
ping.exe -n 3 -w 2000 10.4.42.241 < /dev/null | iconv -f GBK -t UTF-8 | tr -d '\r'
echo "--- route chosen for 241"
powershell.exe -NoProfile -Command "Find-NetRoute -RemoteIPAddress 10.4.42.241 | Select-Object -Last 1 InterfaceAlias,DestinationPrefix,RouteMetric | Format-List | Out-String" < /dev/null | iconv -f GBK -t UTF-8 | tr -d '\r'
echo "--- interfaces up"
powershell.exe -NoProfile -Command "Get-NetIPInterface -AddressFamily IPv4 -ConnectionState Connected | Select-Object InterfaceAlias,InterfaceMetric | Format-Table | Out-String" < /dev/null | iconv -f GBK -t UTF-8 | tr -d '\r'
echo "--- vpn"
rasdial.exe < /dev/null | iconv -f GBK -t UTF-8 | tr -d '\r'
echo "now $(date '+%F %T %z')"
