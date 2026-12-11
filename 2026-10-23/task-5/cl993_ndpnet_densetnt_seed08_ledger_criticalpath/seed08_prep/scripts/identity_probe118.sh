nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
echo "PROBE_TIME $(date --iso-8601=seconds)"
python3 -I -B - <<'PY'
import datetime, hashlib, json, time
from pathlib import Path
R = Path('/home/thsxw/ndpnet_womd_prep_20261202')
S = Path('/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store')
cfg = {'sha256': {'/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final/order_20261008.jsonl': '9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d', '/home/thsxw/ndpnet_womd_prep_20261202/full_build_receipt.json': '51f3db818648101df697853d75a2b45e755ca41cd4cc8c3443353ea6a88b29cc', '/home/thsxw/ndpnet_womd_prep_20261202/ndpnet/formal/train_womd.py': 'ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576', '/home/thsxw/ndpnet_womd_prep_20261202/ndpnet/formal/womd_data.py': '1ac2bf8fe2b2daf4ebdf6c8dd1d31c1f9453fc1bd82e4b007e6f6bd9bd854418', '/home/thsxw/ndpnet_womd_prep_20261202/two_seed_launcher/train_seed.py': '7b5180346a27c0d28173dd2b8d867117f012976af868d26f264eb90c45ed5cdd'}}
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(8 << 20), b''):
            h.update(b)
    return h.hexdigest()
def input_identity():
    t0 = time.monotonic()
    problems, read = [], 0
    for p, d in cfg['sha256'].items():
        got = sha(p)
        read += Path(p).stat().st_size
        if got != d:
            problems.append(f'digest {p}: {got} != {d}')
    receipt = json.loads((R / 'full_build_receipt.json').read_text())
    lines = (R / 'formal_06_07/identity.log').read_text(errors='replace').splitlines()
    hashed_from = datetime.datetime.fromisoformat(lines[0].strip()).timestamp()
    hashed = {l.split()[1]: l.split()[2] for l in lines if l.startswith('STORE_SHA ')}
    if len(receipt['shards']) != 100 or 'STORES_VERIFIED 100 %d' % sum(r['bytes'] for r in receipt['shards']) not in lines:
        problems.append('store inventory differs from the 06/07 launch record')
    for row in receipt['shards']:
        st = (S / (row['root_id'] + '.sqlite')).stat()
        if st.st_size != row['bytes'] or hashed.get(row['root_id']) != row['sha256'] or st.st_ctime >= hashed_from:
            problems.append(f'store {row["root_id"]}: size {st.st_size}/{row["bytes"]}, hashed '
                            f'{hashed.get(row["root_id"], "")[:12]}/{row["sha256"][:12]}, ctime {st.st_ctime} vs {hashed_from}')
    return problems, dict(seconds=round(time.monotonic() - t0, 3), bytes_hashed=read, stores=len(receipt['shards']),
                          store_rule='size = build receipt, sha in formal_06_07/identity.log = build receipt, '
                                     'ctime before the hashing began (identity.log line 1)')
problems, info = input_identity()
print('IDENTITY_PROBE', json.dumps(dict(problems=problems, **info)))
print('NOT_HASHED_BY_PROBE /home/thsxw/ndpnet_womd_prep_20261202/seed08_launcher/run_seed08.sh (deployed later)')
PY
