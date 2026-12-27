"""PC only. Fills the acceptance plan with the digests of the scripts, then writes deploy243_01.sh (payload checked by digest on 243).
usage: python -I -B make_deploy243.py <T5>"""
import base64, hashlib, io, sys, tarfile
from pathlib import Path
D = Path(__file__).resolve().parent; T = Path(sys.argv[1]); H = lambda b: hashlib.sha256(b).hexdigest()
names = ('replay243.py', 'compare243.py', 'tree243.py', 'audit243_k11.py', 'test243.py'); files = {n: (D / n).read_bytes() for n in names}
assert not any(b'\r' in b for b in files.values()), [n for n, b in files.items() if b'\r' in b]
what = dict(zip(names, ('十二遍的调度，也跑预演', '配对比较与判读', '前后文件清单', '写审计外壳（CL1180 原件，只改允许写的目录）', '自检')))
plan = (D / 'PLAN_TEMPLATE.md').read_text('utf-8').replace('@@SCRIPTS@@', '| 脚本 | 用途 | SHA-256 |\n|---|---|---|\n' + '\n'.join(f'| {n} | {what[n]} | {H(b)} |' for n, b in files.items()))
p = D / 'ACCEPTANCE_PLAN_REPLAY243_20261219.md'; p.open('x', encoding='utf-8', newline='\n').write(plan); files[p.name] = p.read_bytes()
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz', compresslevel=9) as tar:
    for n, b in files.items():
        i = tarfile.TarInfo('code/' + n); i.size, i.mode = len(b), 0o600; tar.addfile(i, io.BytesIO(b))
pay = buf.getvalue(); b32 = base64.b32encode(pay).decode(); lines = '\n'.join(b32[i:i + 120] for i in range(0, len(b32), 120))
sums = '\n'.join(f'{H(b)}  code/{n}' for n, b in files.items())
text = r'''nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# 243, research 11: SUPP_KEYAN11_243_NDPNET_REPLAY_20261219.md (fc069b97), approved by the owner's forwarding. Own new folder only.
# tmux: self-tests on made-up files, then the rehearsal without the model (CPU), then the twelve zero-amplitude replays, one process at a time.
# Each step starts only if the one before ended as required. No labels, nothing of others touched, nothing deleted.
set -eu
umask 077
D=/mnt/disk1/thsxw/k11_ndp_replay_20261219
PY=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python
date -Is
test ! -e "$D" || { echo "REFUSED: folder exists"; exit 2; }
mkdir "$D"; cd "$D"
base32 -d > pay.tgz <<'PAYLOAD'
@@LINES@@
PAYLOAD
echo "@@PAY@@  pay.tgz" | sha256sum -c -
tar -xzf pay.tgz
cat > SUMS <<'SUMS'
@@SUMS@@
SUMS
sha256sum -c SUMS
cat > chain.sh <<'CHAIN'
D=/mnt/disk1/thsxw/k11_ndp_replay_20261219
PY=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python
cd $D
step() { echo "$(date -Is) $*" >> chain.log; }
step CHAIN_START
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 $PY -B code/test243.py code tests > tests.txt 2>&1; rc=$?
tail -1 tests.txt >> chain.log; step "TESTS rc=$rc"; [ $rc = 0 ] || { step "CHAIN_END rc=$rc at the tests"; exit; }
$PY -B code/replay243.py $D marker > rehearsal.log 2>&1; rc=$?
tail -1 rehearsal.log >> chain.log; step "REHEARSAL rc=$rc"; [ $rc = 0 ] || { step "CHAIN_END rc=$rc at the rehearsal"; exit; }
$PY -B code/replay243.py $D card > real.log 2>&1; rc=$?
tail -1 real.log >> chain.log; step "CHAIN_END rc=$rc"
CHAIN
tmux -S "$D/tmux" new-session -d -s k11_replay -c "$D" "bash $D/chain.sh"
sleep 45
tmux -S "$D/tmux" list-panes -F 'pane #{pane_pid} dead=#{pane_dead}' || true
cat chain.log
grep -v '^ok' tests.txt || true
cut -c1-700 rehearsal.log 2>/dev/null || true
date -Is
'''.replace('@@LINES@@', lines).replace('@@PAY@@', H(pay)).replace('@@SUMS@@', sums)
sys.path.insert(0, str(T / 'cl131_post_seed2_tools/phase_b'))
import ssh_log
assert not ssh_log.DENY.search(text) and not ssh_log.RM.findall(text), 'word filter'
(D / 'deploy243_01.sh').open('x', newline='\n', encoding='utf-8').write(text)
(D / 'PLAN_DIGEST_REPLAY243.txt').open('x', newline='\n', encoding='utf-8').write(f'{H(files[p.name])}  {p.name}\n{H(text.encode())}  deploy243_01.sh\n' + sums + '\n')
print((D / 'PLAN_DIGEST_REPLAY243.txt').read_text('utf-8')); print('payload', len(pay), H(pay), 'script', len(text))
