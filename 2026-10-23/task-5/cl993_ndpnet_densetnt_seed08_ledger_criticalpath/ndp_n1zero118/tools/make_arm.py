"""Builds scripts/{arm,again,yield,progress}118_ndp07_<NN>.sh and PLAN_DIGESTS_ARM_<NN>.txt after the pattern of dense_subset118/tools/make_arm.py. New files only. Usage: make_arm.py <NN> <processes per card: 1, 2, 3 or '1 2' for card 0 and card 1>"""
import base64, gzip, hashlib, io, json, re, sys, tarfile, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; nn, procs = sys.argv[1:3]; assert procs in ('1', '2', '3', '1 2'); J, I = '/home/thsxw/ndp_n1zero118_20261214', '/home/thsxw/dense_checks118_20261214/ndp07_inputs'; h = lambda b: hashlib.sha256(b).hexdigest()
files = {**{f'code/{n}': (H / 'code' / n).read_bytes() for n in ('n0_ledger_r5.py', 'run_ndp.py', 'check_ndp.py', 'nas_store.py', 'total_ndp.py', 'ndp_job.sh')}, 'ACCEPTANCE_PLAN_CL1187_NDP07_N1.md': (H / 'ACCEPTANCE_PLAN_CL1187_NDP07_N1.md').read_bytes(), **{f'lists/{p.name}': p.read_bytes() for p in sorted((H / 'lists').glob('*.txt'))}}
assert h(files['code/n0_ledger_r5.py']) == 'f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a' and all(b'\r' not in b for b in files.values()) and sum(k.startswith('lists/') for k in files) == 49
two = {f's0/{n}': h((H / 'data' / n).read_bytes()) for n in ('formal_s0_20261007.npz', 'formal_s0_20261007.json')}; assert json.loads((H / 'data/formal_s0_20261007.json').read_text())['npz_sha256'] == two['s0/formal_s0_20261007.npz']
pairs = re.findall(r'"(/home/thsxw/(?:ndp_hours118_20261211/(?:entry|sources)/\S+|ndpnet_womd_prep_20261202/formal_06_07/20261007/\S+))": "([0-9a-f]{64})"', (CP / 'cl1147_118_abd/code/expected.json').read_text(encoding='utf-8')); keep = dict(pairs)
assert (sum('/entry/' in k for k in keep), sum(k.endswith('epoch32.ckpt') for k in keep), len(keep) == len(pairs)) == (4, 1, True), len(keep)
keep['/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1/windows.jsonl'] = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'; keep['/home/thsxw/cl1147_118_abd/runs/a_20261007_p1/S0_0.sqlite'] = h((CP / 'cl1167_ndp_repeat243/data/s0_118/a_20261007_p1/S0_0.sqlite').read_bytes())
sums = ''.join(f'{v}  {k}\n' for k, v in sorted({**{k: h(b) for k, b in files.items()}, **two}.items())) + ''.join(f'{v}  {k}\n' for k, v in sorted(keep.items())); count = len(files) + len(two) + len(keep)
(H / f'PLAN_DIGESTS_ARM_{nn}.txt').open('x', encoding='utf-8', newline='\n').write(f'ndp_n1zero118, digests recorded {time.strftime("%Y-%m-%dT%H:%M:%S%z")} before the first run of this set; processes per card {procs}\n{sums}')
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for k, b in sorted(files.items()): q = tarfile.TarInfo(k); q.size = len(b); q.mode = 0o644; t.addfile(q, io.BytesIO(b))
b64 = '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split()); smi = 'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader\n'
head = smi + f'''set -eu
J={J}; echo "START $(date -Is)"; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; df -B1 --output=avail / | tail -1
if tmux has-session -t "=ndp_n1zero118" 2>/dev/null; then echo "REFUSED: session ndp_n1zero118 exists"; exit 1; fi
'''
tail = '''tmux new-session -d -s ndp_n1zero118 "bash $J/code/ndp_job.sh >> $J/job.log 2>&1"
sleep 20; tail -12 "$J/job.log" | cut -c1-400; tmux ls; echo "END $(date -Is)"
'''
W = lambda n, t: (H / f'scripts/{n}118_ndp07_{nn}.sh').open('xb').write(t.encode())
W('arm', head + f'''# CL1187 section 3: NDPNet seed 07, zero-amplitude arm N1 on 118, behind the zero N2 job and giving way to the 0.1 m subset job. No labels. Only after approval by this file's SHA-256. Deletes nothing, signals nothing.
if test -e "$J"; then echo "REFUSED: $J exists"; exit 1; fi
mkdir "$J" "$J/s0"; base64 -d > "$J/bundle_{nn}.tgz" <<'B64'
{b64}
B64
tar -xzf "$J/bundle_{nn}.tgz" -C "$J"; for n in formal_s0_20261007.npz formal_s0_20261007.json; do cp -n {I}/$n "$J/s0/$n"; done; echo {procs} > "$J/PROCS"; cat > "$J/SUMS" <<'SUMS'
{sums}SUMS
cd "$J"; sha256sum -c --quiet SUMS; echo "DIGESTS_OK {count} files"; bash code/ndp_job.sh check
''' + tail)
W('again', head + '''# start again after a stop: finished shards are kept. Refuses while a YIELD file is there; give the card back first by renaming it.
if test -e "$J/YIELD"; then echo "REFUSED: YIELD exists"; exit 1; fi
cd "$J"; sha256sum -c --quiet SUMS; bash code/ndp_job.sh check
''' + tail)
W('yield', smi + f'# gives both cards back at the next shard end; what runs is finished first\nset -eu\ndate -Is > {J}/YIELD; tail -3 {J}/job.log | cut -c1-300\n')
W('progress', smi + f'''# read only
date -Is; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; df -B1 --output=avail,target / /home/thsxw/labdrive_home; J={J}
echo "shards done $(ls $J/done | grep -c _s) of 48 processes per card [$(cat $J/PROCS)]"; tail -14 $J/job.log | cut -c1-330; grep -c " GATE_R_HIT " $J/job.log; for f in $(grep -l NAS_WAIT $J/runs/*.log 2>/dev/null | tail -4); do echo "NAS_WAIT $f"; grep NAS_WAIT $f | sed -n '1p;$p' | cut -c1-260; done; ls -la $J/runs/*/HOLDING 2>/dev/null; tmux ls
''')
for n in ('arm', 'again', 'yield', 'progress'): p = H / f'scripts/{n}118_ndp07_{nn}.sh'; print(h(p.read_bytes()), p.name, p.stat().st_size)
print('files in SUMS', count, 'processes per card', procs)
