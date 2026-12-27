# Write RATE_1H.json of the DenseTNT 08 ledger on 133 (SUPPLEMENT_CL1017_12 section 2), never overwriting.
# Usage (stdin to bash -s): write_rate1h08.sh <target dir> <base64 of the JSON bytes>
# Target dir: /var/tmp/thsxw_dense08_root_20261211 itself, or a folder directly under its dryrun/ (rehearsal only).
# The JSON must have exactly the fields rows_per_s, solo_rows_per_s, ratio, time, gpu_processes. It is written to a
# temporary name in the target dir, synced, hard-linked to RATE_1H.json (refused if that name exists), and the temporary
# name removed. Prints length, SHA-256 and the file. Sends no signal; touches nothing outside the target dir.
python3 -B - "$@" <<'PY'
import base64, hashlib, json, os, sys
from pathlib import Path

N = Path('/var/tmp/thsxw_dense08_root_20261211')
d = Path(sys.argv[1])
data = base64.b64decode(sys.argv[2], validate=True)
assert d == N or (d.parent == N / 'dryrun' and d.name.startswith('rate1h_rehearsal_')), ('target not allowed', str(d))
j = json.loads(data)
assert sorted(j) == ['gpu_processes', 'ratio', 'rows_per_s', 'solo_rows_per_s', 'time'], sorted(j)
if d != N:
    d.mkdir(exist_ok=True)
final = d / 'RATE_1H.json'
assert not final.exists(), ('RATE_1H.json exists, not written', str(final))
tmp = d / ('.RATE_1H.json.tmp.%d' % os.getpid())
with open(tmp, 'xb') as f:
    f.write(data); f.flush(); os.fsync(f.fileno())
try:
    os.link(tmp, final)
finally:
    os.unlink(tmp)
fd = os.open(str(d), os.O_RDONLY); os.fsync(fd); os.close(fd)
back = final.read_bytes()
assert back == data
print('WROTE', str(final), len(back), hashlib.sha256(back).hexdigest())
print(back.decode('utf-8'))
PY
