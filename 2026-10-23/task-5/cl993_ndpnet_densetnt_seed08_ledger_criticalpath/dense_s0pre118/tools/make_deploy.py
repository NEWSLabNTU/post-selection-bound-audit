"""Build code/expected.json, the deploy script and the launch script for 118 (CL1076). Refuses to overwrite.
Usage: python -B make_deploy.py <NN>      writes scripts/deploy118_s0pre_NN.sh and scripts/launch118_s0pre_NN.sh
Expected digests: code files from the files here; entry and sources from the digest list of the 12-11 deploy script (133
manifest) plus the .so line there; weights and order digests from the three completion receipts read on 118 (record
noise_ready118_01.txt)."""
import base64, hashlib, io, json, re, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; nn = sys.argv[1]
J = '/home/thsxw/dense_s0pre118_20261213'; OLD = '/home/thsxw/dense_x118_20261211'
src = {f'code/{p.name}': p.read_bytes() for p in (
    CP / 'n0_entry/n0_ledger_r4.py', CP / 'n0_entry/n0_checks_r5.py', CP / 'n0_entry/n0_marker_readback_r2.py', CP / 'n0_entry/n0_landed_check_r3.py',
    CP / 'n0_entry/standin_windows.txt', CP / 'dense_x118/code/smoke_windows.txt', CP / 'dense_x118/code/cpu_windows.txt',
    H / 'code/dryrun118.py', H / 'code/compare_smoke.py', H / 'code/s0pre_job.sh', H / 'code/checks_job.sh')}
for k, b in src.items():
    assert k.endswith('.txt') or b'\r' not in b, k
digest = {k: hashlib.sha256(b).hexdigest() for k, b in src.items()}
assert digest['code/n0_ledger_r4.py'] == 'b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461'
old = (CP / 'dense_x118/scripts/deploy118_x118_01.sh').read_text(encoding='utf-8')
fixed = {m[1]: m[0] for m in re.findall(r'^(?:echo ")?([0-9a-f]{64})  ((?:entry|sources)/\S+?)(?:"| |$)', old, re.M)}
assert len([k for k in fixed if k.startswith('entry/')]) == 4 and len(fixed) == 16, len(fixed)
rec = (CP / 'n0_entry/records/noise_ready118_01.txt').read_text(encoding='utf-8')
weights = {}
for seed in (20261006, 20261007, 20261008):
    r = json.loads(re.search(rf'^RECEIPT {seed} \S+/formal_{seed}\.complete\.json (\{{.*\}})$', rec, re.M).group(1))
    path = re.search('^WEIGHT %d %s %d (/\\S+/formal_%d/last\\.pt)$' % (seed, r['checkpoint_sha256'], r['bytes'], seed), rec, re.M).group(1)
    assert r['run']['seed'] == seed and r['exit_code'] == 0
    weights[seed] = dict(path=path, sha256=r['checkpoint_sha256'], order_sha256=r['run']['order_sha256'])
exp = dict(files={**digest, **fixed}, weights=weights, inputs='/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1',
           runs=['cpu_one', 'smoke', 's0_06a', 's0_06b', 's0_07', 's0_08'], min_free_bytes=10_000_000_000)
src['code/expected.json'] = json.dumps(exp, indent=1).encode()
(H / f'code/expected_{nn}.json').open('xb').write(src['code/expected.json'])
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for k, b in sorted(src.items()):
        i = tarfile.TarInfo(k); i.size = len(b); i.mode = 0o644; t.addfile(i, io.BytesIO(b))
sums = '\n'.join(f'{v}  {k}' for k, v in sorted({**digest, **fixed, 'code/expected.json': hashlib.sha256(src['code/expected.json']).hexdigest()}.items()))
body = f'''nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1076 step 1 on 118: new folder, code bundle, entry helpers and DenseTNT sources copied from the 12-11 folder, digests.
# Launches nothing; writes only under the new folder; refuses if it exists.
set -eu
J={J}
OLD={OLD}
echo "START $(date -Is)"
if test -e "$J"; then echo "REFUSED: $J exists"; exit 1; fi
mkdir "$J"
base64 -d > "$J/bundle.tar" <<'B64'
{chr(10).join(base64.encodebytes(buf.getvalue()).decode().split())}
B64
tar -xf "$J/bundle.tar" -C "$J"
cp -r "$OLD/entry" "$J/entry"
cp -r "$OLD/sources" "$J/sources"
cd "$J"
sha256sum -c <<'SUMS'
{sums}
SUMS
echo "FILES $(find code entry sources -type f | wc -l)"
df -B1 --output=target,avail /
echo "END $(date -Is)"
'''
launch = f'''nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1076 on 118: start the two jobs in two new tmux sessions (GPU job: dry run, smoke, full S0; CPU job: checks P T U K D).
set -eu
J={J}
echo "START $(date -Is)"
test -e "$J/code/s0pre_job.sh"; test ! -e "$J/job.log"; test ! -e "$J/checks.log"
for s in dense_s0pre118 dense_s0pre118_checks; do if tmux has-session -t "=$s" 2>/dev/null; then echo "REFUSED: session $s exists"; exit 1; fi; done
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
tmux new-session -d -s dense_s0pre118 "bash $J/code/s0pre_job.sh $J > $J/job.log 2>&1"
tmux new-session -d -s dense_s0pre118_checks "bash $J/code/checks_job.sh $J > $J/checks.log 2>&1"
sleep 40
tmux ls
cut -c1-260 "$J/job.log"; echo "== checks"; cut -c1-260 "$J/checks.log"
echo "END $(date -Is)"
'''
for name, text in ((f'deploy118_s0pre_{nn}.sh', body), (f'launch118_s0pre_{nn}.sh', launch)):
    (H / 'scripts' / name).open('xb').write(text.encode())
    print(name, hashlib.sha256(text.encode()).hexdigest())
for k, v in digest.items():
    print(v, k)
for s, w in weights.items():
    print(s, w)
