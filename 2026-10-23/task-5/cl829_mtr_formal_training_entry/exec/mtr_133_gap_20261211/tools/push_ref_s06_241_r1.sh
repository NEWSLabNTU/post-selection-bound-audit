set -u
# On 241, CPU only (supplement CL1017-22 section 2: seed-06 0.1 m noise on 133/139 needs the zero-amplitude check against
# the seed-06 formal ledger, which lives on 241). Writes one new NAS folder s06_noise_ref_20261212: the seed-06 run
# configuration (digest bound in womd_production_s06.py) and the 32 formal shards of the same ordinals as the seed-07 check
# (k*5858//32), each checked against LEDGER.jsonl before and after the copy, plus ZERO_N2_WINDOWS_32_S06.json and
# SHA256SUMS.txt. Then read-only facts for the seed-06 certificate: the prefix on 241 (names and counts, no shard opened)
# and free space. No labels, no truth, nothing deleted, no process touched.
R=/home/thsxw/mtr_formal_241/throughput06_20261206; P=$R/production_s06_gpu0_20261209
echo "NOW $(date -Iseconds)"
nice -n 19 /usr/bin/python3 -I -S -B - <<'PYEOF'
import hashlib, json, os, sys
from pathlib import Path
P = Path('/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal')
CFG = Path('/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/MTR_WOMD_S20261006_NAS.json')
RUN_SHA = 'efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548'
OUT = Path('/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_ref_20261212')
sha = lambda b: hashlib.sha256(b).hexdigest()
def put(rel, raw):
    p = OUT / rel; p.parent.mkdir(exist_ok=True)
    with open(p, 'xb') as f:
        f.write(raw); f.flush(); os.fsync(f.fileno())
    if sha(p.read_bytes()) != sha(raw): sys.exit('PUSH_REFUSED readback ' + rel)
    sums.append('%s  %s\n' % (sha(raw), rel))
cfg = CFG.read_bytes()
if sha(cfg) != RUN_SHA: sys.exit('PUSH_REFUSED config digest ' + sha(cfg))
led = (P / 'LEDGER.jsonl').read_bytes(); rows = [json.loads(x) for x in led.splitlines()]
if len(rows) != 5858 or len({r['window_id'] for r in rows}) != 5858 or sum(r['n_actions'] for r in rows) != 3150786:
    sys.exit('PUSH_REFUSED formal ledger counts')
rb = P / 'READBACK.json'
if not rb.is_file(): sys.exit('PUSH_REFUSED formal ledger was not read back')
picks = [dict(rows[k * 5858 // 32], ordinal=k * 5858 // 32) for k in range(32)]
OUT.mkdir(); sums = []
put('config_s06_a0016.json', cfg)
for p in picks:
    raw = (P / p['file']).read_bytes()
    if sha(raw) != p['sha256']: sys.exit('PUSH_REFUSED shard ' + p['file'])
    put('ref_formal/' + p['file'].replace('w/', 'w__'), raw)
put('ZERO_N2_WINDOWS_32_S06.json', json.dumps({'rule': 'ordinal = k * 5858 // 32, k = 0..31, in LEDGER.jsonl (manifest) order', 'count': 32,
    'actions': sum(p['n_actions'] for p in picks), 'formal_ledger_sha256': sha(led), 'windows': picks}, indent=1).encode())
(OUT / 'SHA256SUMS.txt').write_text(''.join(sums))
print('PUSH_OK files', len(sums), 'actions', sum(p['n_actions'] for p in picks), 'ledger', sha(led), 'sums', sha((OUT / 'SHA256SUMS.txt').read_bytes()))
print('CFG_RUN_IDENTITY', json.loads(cfg)['fields']['run_identity'])
PYEOF
echo "PUSH_RC $?"
echo "== certificate prefix"; ls -la "$P" | awk '{print $5,$6,$7,$8,$9}'; ls "$P/certificate" | head; find "$P/certificate/w" -name '*.npz' | wc -l; du -sb "$P/certificate" "$P/formal"
pgrep -u thsxw -af 'womd_production_s06' | cut -c1-120
df -B1 --output=source,avail,target /home/thsxw /mnt/evo 2>/dev/null
echo PUSH_REF_END
