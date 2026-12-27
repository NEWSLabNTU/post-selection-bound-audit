"""Build expected.json, deploy and launch scripts for CL1077 (118). Refuses to overwrite. Usage: python -B make_deploy_n1.py <NN>"""
import base64, hashlib, io, json, re, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; nn = sys.argv[1]
J = '/home/thsxw/dense_n1zero118_20261213'; SRC = '/home/thsxw/dense_s0pre118_20261213'
e0 = json.loads((CP / 'dense_s0pre118/code/expected_01.json').read_text())
src = {f'code/{p.name}': p.read_bytes() for p in (CP / 'n0_entry/n0_ledger_r4.py', H / 'code/check_n1zero.py', H / 'code/dryrun_n1zero.py', H / 'code/versions.py', H / 'code/n1zero_job.sh')}
src['code/weights.txt'] = ''.join(f'{s} {w["sha256"]}\n' for s, w in sorted(e0['weights'].items())).encode()
for p in sorted((H / 'shards').iterdir()):
    src[f'shards/{p.name}'] = p.read_bytes()
assert all(b'\r' not in b for b in src.values())
digest = {k: hashlib.sha256(b).hexdigest() for k, b in src.items()}
fixed = {k: v for k, v in e0['files'].items() if k.startswith(('entry/', 'sources/'))}; assert len(fixed) == 16
rows = {f'rows/s0_rows_{s}.gz': hashlib.sha256((CP / f'dense_s0pre118/rows/s0_rows_{s}.gz').read_bytes()).hexdigest() for s in (20261006, 20261007, 20261008)}
assert digest['code/n0_ledger_r4.py'] == 'b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461'
log = (CP / 'dense_s0pre118/runs/job.log').read_text(encoding='utf-8')
absolute = {w['path']: w['sha256'] for w in e0['weights'].values()}
for name in ('s0_06a', 's0_07', 's0_08'):
    v = hashlib.sha256((CP / f'dense_s0pre118/runs/{name}/S0_0.sqlite').read_bytes()).hexdigest()
    assert f'{v}  {SRC}/runs/{name}/S0_0.sqlite' in log, name
    absolute[f'{SRC}/runs/{name}/S0_0.sqlite'] = v
exp = dict(files={**digest, **fixed, **rows}, absolute=absolute, weights=e0['weights'], inputs=e0['inputs'], old_rows='/home/thsxw/dense_x118_20261211/run/N1_0.sqlite')
src['code/expected.json'] = json.dumps(exp, indent=1).encode(); (H / f'expected_{nn}.json').open('xb').write(src['code/expected.json'])
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for k, b in sorted(src.items()):
        i = tarfile.TarInfo(k); i.size = len(b); i.mode = 0o644; t.addfile(i, io.BytesIO(b))
sums = '\n'.join(f'{v}  {k}' for k, v in sorted({**digest, **fixed, 'code/expected.json': hashlib.sha256(src['code/expected.json']).hexdigest()}.items()))
smi = 'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader'
deploy = f'''{smi}
# CL1077 on 118: new folder, code and shard lists, entry helpers and sources copied from the CL1076 folder, digests. Launches nothing.
set -eu
J={J}
echo "START $(date -Is)"
if test -e "$J"; then echo "REFUSED: $J exists"; exit 1; fi
mkdir "$J" "$J/rows"
base64 -d > "$J/bundle.tar" <<'B64'
{chr(10).join(base64.encodebytes(buf.getvalue()).decode().split())}
B64
tar -xf "$J/bundle.tar" -C "$J"
cp -r {SRC}/entry "$J/entry"
cp -r {SRC}/sources "$J/sources"
cd "$J"
sha256sum -c <<'SUMS'
{sums}
SUMS
df -B1 --output=target,avail /
echo "END $(date -Is)"
'''
launch = f'''{smi}
# CL1077 on 118: start (or start again after a stop) the shard job in a new tmux session.
set -eu
J={J}
echo "START $(date -Is)"
test -e "$J/code/n1zero_job.sh"; test -e "$J/rows/s0_rows_20261008.gz"
if tmux has-session -t "=dense_n1zero118" 2>/dev/null; then echo "REFUSED: session dense_n1zero118 exists"; exit 1; fi
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
tmux new-session -d -s dense_n1zero118 "bash $J/code/n1zero_job.sh $J >> $J/job.log 2>&1"
sleep 45
tmux ls
grep -v '^PASS digest' "$J/job.log" | cut -c1-300
echo "END $(date -Is)"
'''
read = f'''{smi}
echo "NOW $(date -Is)"
J={J}
tmux ls
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
df -B1 --output=target,avail /
grep -v '^PASS\\|VERSIONS' "$J/job.log" | cut -c1-1100 | tail -40
for d in "$J"/runs/*/; do echo "$d $(grep -c window_setup "$d/timing.jsonl")"; done | tail -6
ls "$J/done" | tr '\\n' ' '; ls "$J"
'''
yieldsh = f'''{smi}
# CL1077 on 118: ask the shard job to stop at the next shard boundary (writes one empty file in its newest session folder).
S=$(ls -d {J}/sessions/*/ | tail -1); echo "NOW $(date -Is) $S"; date -Is > "$S/YIELD"; ls "$S"
'''
for name, text in ((f'deploy118_n1zero_{nn}.sh', deploy), (f'launch118_n1zero_{nn}.sh', launch), (f'read118_n1zero_{nn}.sh', read), (f'yield118_n1zero_{nn}.sh', yieldsh)):
    (H / 'scripts' / name).open('xb').write(text.encode()); print(hashlib.sha256(text.encode()).hexdigest(), name)
for k, v in {**digest, **rows}.items():
    print(v, k)
