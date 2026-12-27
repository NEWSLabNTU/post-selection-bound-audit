"""Builds scripts/arm118_main_<NN>.sh, again118_main_<NN>.sh, yield118_main_<NN>.sh, progress118_main_<NN>.sh and PLAN_DIGESTS_<NN>.txt. New files only. Usage: make_arm.py <NN>"""
import base64, gzip, hashlib, io, json, sys, tarfile, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; nn = sys.argv[1]; J, Z = '/home/thsxw/dense_main118_20261214', '/home/thsxw/dense_n1zero118_20261213'; h = lambda b: hashlib.sha256(b).hexdigest()
entry = (CP / 'cl1147_118_abd/code/n0_ledger_r4.py').read_bytes(); assert h(entry) == 'b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461'
files = {'code/n0_ledger_r4.py': entry, **{f'code/{n}': (H / 'code' / n).read_bytes() for n in ('check_main.py', 'total_main.py', 'main_job.sh')}, 'ACCEPTANCE_PLAN_CL1167_MAIN118.md': (H / 'ACCEPTANCE_PLAN_CL1167_MAIN118.md').read_bytes()}; assert all(b'\r' not in b for b in files.values())
exp = json.loads((CP / 'dense_n1zero118/code/expected_02.json').read_text()); flat = {}
def walk(d):
    for k, v in d.items():
        if isinstance(v, dict): walk(v)
        elif isinstance(v, str) and len(v) == 64 and ('/' in k): flat[k] = v
walk(exp); keep = {f'{Z}/{k}': v for k, v in flat.items() if k.startswith(('entry/', 'sources/', 'shards/s', 'shards/cpu_two'))}; keep.update({k: v for k, v in flat.items() if k.startswith('/home/thsxw/') and k.endswith(('last.pt', 'S0_0.sqlite'))})
keep['/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1/windows.jsonl'] = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
for k in ('shards/cpu_two.txt', *(f'shards/s{i:02d}.txt' for i in range(12))): assert h((CP / 'dense_n1zero118' / k).read_bytes()) == keep[f'{Z}/{k}']
assert sum(k.endswith('last.pt') for k in keep) == 3 == sum(k.endswith('S0_0.sqlite') for k in keep) and sum('/shards/s' in k and k.endswith('.txt') for k in keep) == 12 and sum('/entry/' in k for k in keep) == 4
sums = ''.join(f'{h(b)}  {k}\n' for k, b in sorted(files.items())) + ''.join(f'{v}  {k}\n' for k, v in sorted(keep.items()))
(H / f'PLAN_DIGESTS_{nn}.txt').open('x', encoding='utf-8', newline='\n').write(f'dense_main118, digests recorded {time.strftime("%Y-%m-%dT%H:%M:%S%z")} before any run\n{sums}')
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for k, b in sorted(files.items()): q = tarfile.TarInfo(k); q.size = len(b); q.mode = 0o644; t.addfile(q, io.BytesIO(b))
b64 = '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split()); smi = 'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader\n'
head = smi + '''set -eu
J=%s; echo "START $(date -Is)"; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; df -B1 --output=avail / | tail -1
if tmux has-session -t "=dense_main118" 2>/dev/null; then echo "REFUSED: session dense_main118 exists"; exit 1; fi
''' % J
tail = '''tmux new-session -d -s dense_main118 "bash $J/code/main_job.sh >> $J/job.log 2>&1"
sleep 30; tail -12 "$J/job.log" | cut -c1-400; tmux ls; echo "END $(date -Is)"
'''
W = lambda n, t: (H / f'scripts/{n}118_main_{nn}.sh').open('xb').write(t.encode())
W('arm', head + f'''# CL1167 section 3, next item for 118: hang the DenseTNT main-ledger rewrite (zero amplitude, no labels) behind C-train. Only after approval by this file's SHA-256. Deletes nothing, signals nothing.
if test -e "$J"; then echo "REFUSED: $J exists"; exit 1; fi
mkdir "$J"; base64 -d > "$J/bundle_{nn}.tgz" <<'B64'
{b64}
B64
tar -xzf "$J/bundle_{nn}.tgz" -C "$J"; cat > "$J/SUMS" <<'SUMS'
{sums}SUMS
cd "$J"; sha256sum -c --quiet SUMS; echo "DIGESTS_OK {len(files) + len(keep)} files"; bash code/main_job.sh check
''' + tail)
W('again', head + '''# start again after a stop: finished shards are kept. Refuses while a YIELD file is there; give the card back first by renaming it.
if test -e "$J/YIELD"; then echo "REFUSED: YIELD exists"; exit 1; fi
cd "$J"; sha256sum -c --quiet SUMS; bash code/main_job.sh check
''' + tail)
W('yield', smi + f'# gives both cards back at the next shard end; what runs is finished first\nset -eu\ndate -Is > {J}/YIELD; tail -3 {J}/job.log | cut -c1-300\n')
W('progress', smi + f'''# read only
date -Is; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; df -B1 --output=avail,target / /mnt/renegade; J={J}
echo "shards done $(ls $J/done | grep -c _s) of 36"; grep -v "SHARD_CHECK" $J/job.log | tail -14 | cut -c1-260; grep "SHARD_CHECK" $J/job.log | tail -4 | cut -c1-330; tail -2 /home/thsxw/cl1148_ctrain/full.log; tmux ls
''')
for n in ('arm', 'again', 'yield', 'progress'): p = H / f'scripts/{n}118_main_{nn}.sh'; print(h(p.read_bytes()), p.name, p.stat().st_size)
print('files in SUMS', len(files) + len(keep), {k: h(b) for k, b in files.items()})
