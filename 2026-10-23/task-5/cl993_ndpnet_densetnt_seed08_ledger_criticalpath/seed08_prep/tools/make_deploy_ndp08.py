"""Generate deploy_ndp08.sh: a bash body (sent on stdin to 'bash -s' on 118) that installs the waiter, the runner and the
config into $R/seed08_launcher, checks their digests on the host, and starts the waiter detached (setsid nohup).

Usage: python -B make_deploy_ndp08.py <waiter> <runner> <config> <out deploy script>   (refuses to overwrite)
The deploy refuses if $R/seed08_launcher or $R/formal_08 exists. It prints the first waiter.log lines after 5 s.
"""
import base64
import hashlib
import sys
from pathlib import Path

waiter, runner, config, out = (Path(x) for x in sys.argv[1:5])
files = [('ndp08_waiter.py', waiter), ('run_seed08.sh', runner), ('ndp08_config.json', config)]
parts = ['set -eu',
         'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader',
         'R=/home/thsxw/ndpnet_womd_prep_20261202',
         'L="$R/seed08_launcher"',
         'if test -e "$L" || test -e "$R/formal_08"; then echo "REFUSED: $L or $R/formal_08 exists"; exit 1; fi',
         'mkdir "$L" "$L/state"']
sums = []
for name, p in files:
    raw = p.read_bytes()
    assert b'\r' not in raw, f'CR bytes in {p}'
    parts.append(f"base64 -d > \"$L/{name}\" <<'B64'")
    parts.append(base64.encodebytes(raw).decode().rstrip('\n'))
    parts.append('B64')
    sums.append(f'{hashlib.sha256(raw).hexdigest()}  {name}')
parts.append('cd "$L"')
parts.append("sha256sum -c <<'SUMS'")
parts.extend(sums)
parts.append('SUMS')
parts.append('setsid nohup python3 -I -B "$L/ndp08_waiter.py" "$L/ndp08_config.json" >"$L/state/waiter.out" 2>&1 </dev/null &')
parts.append('echo "WAITER_LAUNCHED $! $(date --iso-8601=seconds)"')
parts.append('sleep 5')
parts.append('cat "$L/state/waiter.log"; cat "$L/state/waiter.out"')
body = '\n'.join(parts) + '\n'
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
for s in sums:
    print(s)
print('deploy', out, hashlib.sha256(body.encode()).hexdigest())
