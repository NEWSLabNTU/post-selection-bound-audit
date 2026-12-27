set -u
# Read-only on 241 (READ entry of CL1124 and CL1132): what the bitwise checks of seed 06 compare with. The joined main certificate: LEDGER.jsonl, HEADER.json and
# the shards of the reference windows 0, 183, 366, 549, which only 241 holds (windows 0 to 717 were computed there); the formal LEDGER.jsonl. Each file is
# checked against its ledger line here, then printed as base64 with its digest. CPU only, no labels, nothing written.
R=/home/thsxw/mtr_formal_241/throughput06_20261206
echo "READ_START $(date -Iseconds) $(hostname)"
nice -n 19 /usr/bin/python3 -I -S -B - <<'PYEOF'
import base64, hashlib, json, zlib
from pathlib import Path
R = Path('/home/thsxw/mtr_formal_241/throughput06_20261206')
C, F = R / 'production_s06_joined_20261212/certificate', R / 'production_s06_gpu0_20261209/formal'
def give(name, raw, pack):
    print('FILE', name, len(raw), hashlib.sha256(raw).hexdigest(), 'z' if pack else 'r', base64.b64encode(zlib.compress(raw, 9) if pack else raw).decode(), flush=True)
led = (C / 'LEDGER.jsonl').read_bytes()
rows = [json.loads(x) for x in led.splitlines()]
assert len(rows) == 5858 and sum(r['n_actions'] for r in rows) == 3150786 and (C / 'READBACK.json').is_file()
give('cert_LEDGER_s06.jsonl', led, True)
give('cert_HEADER_s06.json', (C / 'HEADER.json').read_bytes(), True)
give('formal_LEDGER_s06.jsonl', (F / 'LEDGER.jsonl').read_bytes(), True)
for k in (0, 183, 366, 549):
    raw = (C / rows[k]['file']).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == rows[k]['sha256']
    give(rows[k]['file'], raw, True)
print('FETCH241_OK', flush=True)
PYEOF
echo "READ_END rc $? $(date -Iseconds)"
