"""PC only. Writes replay243_02.py (two edits), the plan's supplement 01 and deploy243_02.sh. usage: python -I -B make_deploy243_02.py <T5>"""
import base64, difflib, hashlib, sys
from pathlib import Path
D = Path(__file__).resolve().parent; T = Path(sys.argv[1]); H = lambda b: hashlib.sha256(b).hexdigest()
old = (D / 'replay243.py').read_text('utf-8'); s = old
for a, b in (("want = (2, [\"predictor 'marker'\"]) if DRY else (0, [])", "want = (2, ['checkpoint_sha256 None', \"predictor 'marker'\"]) if DRY else (0, [])  # without the model the entry reads no weight (n0_ledger_r5.py main: checkpoint_hash None)"),
             ("W = D / ('rehearsal' if DRY else 'real')", "W = D / ('rehearsal_02' if DRY else 'real')")):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
(D / 'replay243_02.py').open('x', encoding='utf-8', newline='\n').write(s); new = (D / 'replay243_02.py').read_bytes()
diff = '\n'.join(difflib.unified_diff(old.splitlines(), s.splitlines(), 'replay243.py', 'replay243_02.py', lineterm='', n=0))
note = f'''# 验收计划补充 01：预演脚本第 2 版

接 ACCEPTANCE_PLAN_REPLAY243_20261219.md（0794e7ecb835d9f97672f9a49be2e11c2028135c4b71551d09cfa1ca074557f2）。本补充的摘要在第 2 版运行之前记下。

- 起因：第一次预演（SSH 记录 #9930）在 A1 停下，JOB_END rc=40。原检查器报两项身份不符：checkpoint_sha256 为空、predictor 为 marker；我的预演只写了后一项。
- 原因：n0_ledger_r5.py 在无模型模式不读权重，checkpoint_sha256 写空值。这是入口既有的行为，和正式复放无关。
- 改动两处：预演期望改为严格等于这两项；预演目录改名 rehearsal_02，第一次的产物原样留着。
- 没有改的：正式复放的期望（退出 0、零项不符）、比较脚本、判读、遍数、对象、次序。
- replay243_02.py 取代 replay243.py，SHA-256 {H(new)}。其余脚本摘要不变。

```
{diff}
```
'''
p = D / 'ACCEPTANCE_PLAN_REPLAY243_SUPP01_20261219.md'; p.open('x', encoding='utf-8', newline='\n').write(note)
files = {'replay243_02.py': new, p.name: p.read_bytes()}; put = ''
for n, b in files.items():
    b32 = base64.b32encode(b).decode(); put += f"test ! -e code/{n}; base32 -d > code/{n} <<'PAYLOAD'\n" + '\n'.join(b32[i:i + 120] for i in range(0, len(b32), 120)) + '\nPAYLOAD\n'
sums = '\n'.join(f'{H(b)}  code/{n}' for n, b in files.items())
text = r'''nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# 243, research 11: second version of my rehearsal script (supplement 01 of the plan), then the twelve replays. Own folder only.
set -eu
umask 077
D=/mnt/disk1/thsxw/k11_ndp_replay_20261219
date -Is
cd "$D"
tail -1 chain.log | grep -q 'CHAIN_END rc=40 at the rehearsal' || { echo "REFUSED: the first chain did not end at the rehearsal"; exit 2; }
test ! -e real; test ! -e rehearsal_02; test ! -e chain_02.sh
if tmux -S "$D/tmux" has-session -t k11_replay 2>/dev/null; then echo "REFUSED: session exists"; exit 2; fi
@@PUT@@
cat > SUMS_02 <<'SUMS'
@@SUMS@@
SUMS
sha256sum -c SUMS SUMS_02
cat > chain_02.sh <<'CHAIN'
D=/mnt/disk1/thsxw/k11_ndp_replay_20261219
PY=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python
cd $D
step() { echo "$(date -Is) $*" >> chain.log; }
step CHAIN_02_START
$PY -B code/replay243_02.py $D marker > rehearsal_02.log 2>&1; rc=$?
tail -1 rehearsal_02.log >> chain.log; step "REHEARSAL_02 rc=$rc"; [ $rc = 0 ] || { step "CHAIN_02_END rc=$rc at the rehearsal"; exit; }
$PY -B code/replay243_02.py $D card > real.log 2>&1; rc=$?
tail -1 real.log >> chain.log; step "CHAIN_02_END rc=$rc"
CHAIN
tmux -S "$D/tmux" new-session -d -s k11_replay -c "$D" "bash $D/chain_02.sh"
sleep 5
tmux -S "$D/tmux" list-panes -F 'pane #{pane_pid} dead=#{pane_dead}' || true
tail -2 chain.log
date -Is
'''.replace('@@PUT@@', put.rstrip('\n')).replace('@@SUMS@@', sums)
sys.path.insert(0, str(T / 'cl131_post_seed2_tools/phase_b'))
import ssh_log
assert not ssh_log.DENY.search(text) and not ssh_log.RM.findall(text), 'word filter'
(D / 'deploy243_02.sh').open('x', newline='\n', encoding='utf-8').write(text)
(D / 'PLAN_DIGEST_REPLAY243_02.txt').open('x', newline='\n', encoding='utf-8').write(sums + f'\n{H(text.encode())}  deploy243_02.sh\n')
print((D / 'PLAN_DIGEST_REPLAY243_02.txt').read_text('utf-8')); print(diff)
