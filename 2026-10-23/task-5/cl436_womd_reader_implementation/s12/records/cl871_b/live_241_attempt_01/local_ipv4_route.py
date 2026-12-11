"""Read Windows' IPv4 route table locally, without sending a packet."""
import ipaddress
import json
import subprocess
from pathlib import Path

target = ipaddress.IPv4Address('10.4.42.241')
command = ['route.exe', 'print', '-4']
result = subprocess.run(command, capture_output=True, text=True, errors='replace')
routes = []
for line in result.stdout.splitlines():
    fields = line.split()
    if len(fields) != 5 or not fields[-1].isdecimal():
        continue
    destination, mask, gateway, interface, metric = fields
    try:
        network = ipaddress.IPv4Network(f'{destination}/{mask}')
        ipaddress.IPv4Address(interface)
    except ValueError:
        continue
    if target in network:
        routes.append((network.prefixlen, int(metric), str(network), gateway, interface))
routes.sort(key=lambda row: (-row[0], row[1]))
receipt = dict(command=command, target=str(target), rc=result.returncode,
               matching_routes=[dict(prefix=row[2], gateway=row[3], interface_ipv4=row[4], metric=row[1])
                                for row in routes], stderr=result.stderr.strip())
path = Path(__file__).with_name('VPN_RETRY_ROUTE_PRINT.json')
with path.open('x', encoding='utf-8') as output:
    json.dump(receipt, output, indent=2)
print(json.dumps(receipt))
