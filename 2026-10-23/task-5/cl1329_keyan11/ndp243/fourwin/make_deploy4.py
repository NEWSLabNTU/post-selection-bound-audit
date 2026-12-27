"""PC only. Records the digests of the plan and the tools and writes deploy4_01.sh. usage: python -I -B make_deploy4.py <T5> <version, e.g. 01>"""
import ast, base64, hashlib, sys
from pathlib import Path
D, T, V = Path(__file__).resolve().parent, Path(sys.argv[1]), sys.argv[2]; H = lambda b: hashlib.sha256(b).hexdigest()
names = ['strict243.py', 'compare4.py', 'run4.py', 'tables4.py', 'test4.py', 'ACCEPTANCE_PLAN_FOURWIN243_20261219.md']; put = ''
files = {n: (D / n).read_bytes().replace(b'\r\n', b'\n') for n in names}
for n, b in files.items():
    if n.endswith('.py'): ast.parse(b.decode('utf-8'))
    b32 = base64.b32encode(b).decode(); put += f"base32 -d > code/{n} <<'PAYLOAD'\n" + '\n'.join(b32[i:i + 120] for i in range(0, len(b32), 120)) + '\nPAYLOAD\n'
sums = '\n'.join(f'{H(b)}  code/{n}' for n, b in files.items())
text = r'''nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# 243, research 11: four-window check (aab9520c). Tests first; then the four passes of shard 18, one at a time; the table readings beside them on the CPU. Own folder only.
set -eu
umask 077
D=/mnt/disk1/thsxw/k11_ndp_fourwin_20261219
date -Is
test ! -e "$D" || { echo "REFUSED: the folder exists"; exit 2; }
mkdir "$D" "$D/code"
cd "$D"
@@PUT@@
cat > SUMS <<'SUMS'
@@SUMS@@
SUMS
sha256sum -c SUMS
cat > chain.sh <<'CHAIN'
D=/mnt/disk1/thsxw/k11_ndp_fourwin_20261219
PY=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd $D
step() { echo "$(date -Is) $*" >> chain.log; }
step CHAIN_START
$PY -B code/test4.py $D $D/tests_01 > tests_01.log 2>&1; rc=$?
tail -1 tests_01.log >> chain.log; step "TESTS rc=$rc"; [ $rc = 0 ] || { step "CHAIN_END rc=$rc at the tests"; exit; }
( nice -n 10 $PY -B code/tables4.py $D/tables 6 > tables.log 2>&1; step "TABLES rc=$?" ) &
$PY -B code/run4.py $D s18 > s18.log 2>&1; rc=$?
tail -1 s18.log >> chain.log; step "S18 rc=$rc"
wait
step "CHAIN_END rc=$rc"
CHAIN
tmux -S "$D/tmux" new-session -d -s k11_four -c "$D" "bash $D/chain.sh"
sleep 4
tmux -S "$D/tmux" list-panes -F 'pane #{pane_pid} dead=#{pane_dead}' || true
cat chain.log
date -Is
'''.replace('@@PUT@@', put.rstrip('\n')).replace('@@SUMS@@', sums)
sys.path.insert(0, str(T / 'cl131_post_seed2_tools/phase_b'))
import ssh_log
assert not ssh_log.DENY.search(text) and not ssh_log.RM.findall(text), 'word filter'
(D / f'deploy4_{V}.sh').open('x', newline='\n', encoding='utf-8').write(text)
(D / f'PLAN_DIGEST_FOURWIN243{"" if V == "01" else "_" + V}.txt').open('x', newline='\n', encoding='utf-8').write(sums + f'\n{H(text.encode())}  deploy4_{V}.sh\n')
print(sums); print(H(text.encode()), f'deploy4_{V}.sh', len(text))
