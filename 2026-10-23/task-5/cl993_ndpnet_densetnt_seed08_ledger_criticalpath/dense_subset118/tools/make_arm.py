"""Builds scripts/{arm,again,yield,progress,baseline}118_subset_<NN>.sh and PLAN_DIGESTS_ARM_<NN>.txt after the pattern of dense_n2zero118/tools/make_arm.py. Needs code/TRIAL.json (the approved two-window trial). New files only. Usage: make_arm.py <NN>"""
import base64, gzip, hashlib, io, re, sys, tarfile, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; nn = sys.argv[1]; J, Z = '/home/thsxw/dense_subset118_20261214', '/home/thsxw/dense_n1zero118_20261213'; h = lambda b: hashlib.sha256(b).hexdigest()
entry = (CP / 'cl1187_landed_f4/code/n0_ledger_r7.py').read_bytes(); assert h(entry) == 'd5cd644b1dd6e7991a25e1657ef054cb2ca824350f4c516637a905c665335420'
files = {'code/n0_ledger_r7.py': entry, **{f'code/{n}': (H / 'code' / n).read_bytes() for n in ('run_shard.py', 'check_pos.py', 'nas_store.py', 'same_as_trial.py', 'total_subset.py', 'subset_job.sh', 'TRIAL.json')}, 'ACCEPTANCE_PLAN_CL1187_SUBSET_02.md': (H / 'ACCEPTANCE_PLAN_CL1187_SUBSET_02.md').read_bytes(), **{f'lists/{p.name}': p.read_bytes() for p in sorted((H / 'shards').glob('t*.txt'))}}
assert all(b'\r' not in b for b in files.values()) and sum(k.startswith('lists/') for k in files) == 97
old = (CP / 'dense_main118/scripts/arm118_main_03.sh').read_text(encoding='utf-8'); keep = {k: v for v, k in re.findall(r'^([0-9a-f]{64})  (/\S+)$', old, re.M) if not k.endswith('S0_0.sqlite') and '/shards/' not in k}
assert (sum(k.endswith('last.pt') for k in keep), sum('/entry/' in k for k in keep), sum('/sources/' in k for k in keep), len(keep)) == (3, 4, 12, 20), len(keep)
sums = ''.join(f'{h(b)}  {k}\n' for k, b in sorted(files.items())) + ''.join(f'{v}  {k}\n' for k, v in sorted(keep.items()))
(H / f'PLAN_DIGESTS_ARM_{nn}.txt').open('x', encoding='utf-8', newline='\n').write(f'dense_subset118, digests recorded {time.strftime("%Y-%m-%dT%H:%M:%S%z")} before the first run of this set\n{sums}')
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for k, b in sorted(files.items()): q = tarfile.TarInfo(k); q.size = len(b); q.mode = 0o644; t.addfile(q, io.BytesIO(b))
b64 = '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split()); smi = 'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader\n'
head = smi + f'''set -eu
J={J}; echo "START $(date -Is)"; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; df -B1 --output=avail / | tail -1
if tmux has-session -t "=dense_subset118" 2>/dev/null; then echo "REFUSED: session dense_subset118 exists"; exit 1; fi
'''
tail = '''tmux new-session -d -s dense_subset118 "bash $J/code/subset_job.sh >> $J/job.log 2>&1"
sleep 20; tail -12 "$J/job.log" | cut -c1-400; tmux ls; echo "END $(date -Is)"
'''
W = lambda n, t: (H / f'scripts/{n}118_subset_{nn}.sh').open('xb').write(t.encode())
W('arm', head + f'''# CL1187 section 2 item 6: the DenseTNT reading subset at 0.1 m, four arms, three seeds, no labels, behind the zero N2 job. Only after approval by this file's SHA-256. Starts no forward before the owner's choice of the baseline stands in J/BASELINE. Deletes nothing, signals nothing.
if test -e "$J"; then echo "REFUSED: $J exists"; exit 1; fi
mkdir "$J"; base64 -d > "$J/bundle_{nn}.tgz" <<'B64'
{b64}
B64
tar -xzf "$J/bundle_{nn}.tgz" -C "$J"; cat > "$J/SUMS" <<'SUMS'
{sums}SUMS
cd "$J"; sha256sum -c --quiet SUMS; echo "DIGESTS_OK {len(files) + len(keep)} files"; bash code/subset_job.sh check
''' + tail)
W('again', head + '''# start again after a stop: finished shards are kept. Refuses while a YIELD file is there; give the card back first by renaming it.
if test -e "$J/YIELD"; then echo "REFUSED: YIELD exists"; exit 1; fi
cd "$J"; sha256sum -c --quiet SUMS; bash code/subset_job.sh check
''' + tail)
W('yield', smi + f'# gives both cards back at the next shard end (a shard takes about half an hour to an hour); what runs is finished first\nset -eu\ndate -Is > {J}/YIELD; tail -3 {J}/job.log | cut -c1-300\n')
for c in ('main118', 'reader133'): W(f'baseline_{c}_', smi + f'''# the owner's choice of the baseline, {c}; only after it was made. Written once; refuses if a choice stands there already
set -eu; J={J}; if test -e "$J/BASELINE"; then echo "REFUSED: $(cat "$J/BASELINE") stands there"; exit 1; fi
echo {c} > "$J/BASELINE"; bash "$J/code/subset_job.sh" check; tail -2 "$J/job.log" | cut -c1-200
''')
W('progress', smi + f'''# read only
date -Is; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; df -B1 --output=avail,target / /home/thsxw/labdrive_home; J={J}
echo "shards done $(ls $J/done | grep -c _t) of 288 baseline [$(cat $J/BASELINE 2>/dev/null)]"; tail -14 $J/job.log | cut -c1-330; for f in $(grep -l NAS_WAIT $J/runs/*.log 2>/dev/null | tail -4); do echo "NAS_WAIT $f"; grep NAS_WAIT $f | sed -n '1p;$p' | cut -c1-260; done; ls -la $J/runs/*/HOLDING 2>/dev/null; tmux ls
''')
for n in ('arm', 'again', 'yield', 'baseline_main118_', 'baseline_reader133_', 'progress'): p = H / f'scripts/{n}118_subset_{nn}.sh'; print(h(p.read_bytes()), p.name, p.stat().st_size)
print('files in SUMS', len(files) + len(keep))
