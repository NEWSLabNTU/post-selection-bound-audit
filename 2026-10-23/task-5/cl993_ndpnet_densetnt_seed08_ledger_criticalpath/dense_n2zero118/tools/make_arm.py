"""Builds scripts/{arm,again,yield,progress}118_n2zero_<NN>.sh and PLAN_DIGESTS_ARM_<NN>.txt from dense_main118's make_arm.py pattern. New files only. Usage: make_arm.py <NN>"""
import base64, gzip, hashlib, io, json, re, sys, tarfile, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; nn = sys.argv[1]; J, M, Z = '/home/thsxw/dense_n2zero118_20261214', '/home/thsxw/dense_main118_20261214', '/home/thsxw/dense_n1zero118_20261213'; h = lambda b: hashlib.sha256(b).hexdigest()
entry = (CP / 'cl1147_118_abd/code/n0_ledger_r4.py').read_bytes(); assert h(entry) == 'b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461'
files = {'code/n0_ledger_r4.py': entry, **{f'code/{n}': (H / 'code' / n).read_bytes() for n in ('n0_ledger_r6.py', 'check_n2.py', 'total_n2.py', 'n2zero_job.sh')}, 'ACCEPTANCE_PLAN_CL1175_N2ZERO.md': (H / 'ACCEPTANCE_PLAN_CL1175_N2ZERO.md').read_bytes()}; assert all(b'\r' not in b for b in files.values())
assert f"R6={h(files['code/n0_ledger_r6.py'])};".encode() in files['code/n2zero_job.sh'] and f'R4={h(entry)};'.encode() in files['code/n2zero_job.sh']
old = (CP / 'dense_main118/scripts/arm118_main_03.sh').read_text(encoding='utf-8'); keep = {k: v for v, k in re.findall(r'^([0-9a-f]{64})  (/\S+)$', old, re.M) if not k.endswith('S0_0.sqlite')}  # the approved main job's outside files, without the S0 rows it compared with
keep.update({f'{M}/code/n0_ledger_r4.py': h(entry), f'{M}/code/main_job.sh': h((CP / 'dense_main118/code/main_job.sh').read_bytes()), f'{M}/code/check_main.py': h((CP / 'dense_main118/code/check_main.py').read_bytes())})
for k in ('shards/cpu_two.txt', *(f'shards/s{i:02d}.txt' for i in range(12))): assert h((CP / 'dense_n1zero118' / k).read_bytes()) == keep[f'{Z}/{k}']
assert sum(k.endswith('last.pt') for k in keep) == 3 and sum('/entry/' in k for k in keep) == 4 and sum('/sources/' in k for k in keep) == 12, {k.split('/')[4] for k in keep}
sums = ''.join(f'{h(b)}  {k}\n' for k, b in sorted(files.items())) + ''.join(f'{v}  {k}\n' for k, v in sorted(keep.items()))
(H / f'PLAN_DIGESTS_ARM_{nn}.txt').open('x', encoding='utf-8', newline='\n').write(f'dense_n2zero118, digests recorded {time.strftime("%Y-%m-%dT%H:%M:%S%z")} before the first run of this set\n{sums}')
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for k, b in sorted(files.items()): q = tarfile.TarInfo(k); q.size = len(b); q.mode = 0o644; t.addfile(q, io.BytesIO(b))
b64 = '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split()); smi = 'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader\n'
head = smi + f'''set -eu
J={J}; echo "START $(date -Is)"; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; df -B1 --output=avail / | tail -1
if tmux has-session -t "=dense_n2zero118" 2>/dev/null; then echo "REFUSED: session dense_n2zero118 exists"; exit 1; fi
'''
tail = '''tmux new-session -d -s dense_n2zero118 "bash $J/code/n2zero_job.sh >> $J/job.log 2>&1"
sleep 30; tail -12 "$J/job.log" | cut -c1-400; tmux ls; echo "END $(date -Is)"
'''
W = lambda n, t: (H / f'scripts/{n}118_n2zero_{nn}.sh').open('xb').write(t.encode())
W('arm', head + f'''# CL1187 section 2 item 5, next job for 118: the zero-amplitude N2 arm of DenseTNT, three seeds, no labels, behind the main-ledger rewrite. Only after approval by this file's SHA-256. Deletes nothing, signals nothing but its own timeout.
if test -e "$J"; then echo "REFUSED: $J exists"; exit 1; fi
mkdir "$J"; base64 -d > "$J/bundle_{nn}.tgz" <<'B64'
{b64}
B64
tar -xzf "$J/bundle_{nn}.tgz" -C "$J"; cat > "$J/SUMS" <<'SUMS'
{sums}SUMS
cd "$J"; sha256sum -c --quiet SUMS; echo "DIGESTS_OK {len(files) + len(keep)} files"; bash code/n2zero_job.sh check
''' + tail)
W('again', head + '''# start again after a stop: finished shards are kept. Refuses while a YIELD file is there; give the card back first by renaming it.
if test -e "$J/YIELD"; then echo "REFUSED: YIELD exists"; exit 1; fi
cd "$J"; sha256sum -c --quiet SUMS; bash code/n2zero_job.sh check
''' + tail)
W('yield', smi + f'# gives both cards back at the next shard end; what runs is finished first\nset -eu\ndate -Is > {J}/YIELD; tail -3 {J}/job.log | cut -c1-300\n')
W('progress', smi + f'''# read only
date -Is; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; df -B1 --output=avail / | tail -1; J={J}
echo "shards done $(ls $J/done | grep -c _s) of 36 rows not equal in $(grep -c GATE_V_HIT $J/job.log) shards"; grep -v "SHARD_CHECK" $J/job.log | tail -14 | cut -c1-260; grep "SHARD_CHECK" $J/job.log | tail -4 | cut -c1-330; tail -2 {M}/job.log | cut -c1-200; tmux ls
''')
for n in ('arm', 'again', 'yield', 'progress'): p = H / f'scripts/{n}118_n2zero_{nn}.sh'; print(h(p.read_bytes()), p.name, p.stat().st_size)
print('files in SUMS', len(files) + len(keep), {k: h(b) for k, b in files.items()})
