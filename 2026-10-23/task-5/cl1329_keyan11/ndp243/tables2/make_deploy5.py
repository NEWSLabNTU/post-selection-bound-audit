# -*- coding: utf-8 -*-
"""PC only. Records the digests of the plan and the reading tools and writes deploy5_01.sh. usage: python -I -B make_deploy5.py <T5>"""
import ast, base64, hashlib, sys
from pathlib import Path
D, T = Path(__file__).resolve().parent, Path(sys.argv[1]); H = lambda b: hashlib.sha256(b).hexdigest(); V = '01'
src = {'tables5.py': D, 'test5.py': D, 'ACCEPTANCE_PLAN_TABLES243_20261220.md': D, 'compare4.py': D.parent / 'fourwin'}; put = ''
files = {n: (p / n).read_bytes().replace(b'\r\n', b'\n') for n, p in src.items()}; assert H(files['compare4.py']) == '01ca091407048e5e9c91232bfef41623e178617affbfc767dfb1536ea5c9bf46'
for n, b in files.items():
    if n.endswith('.py'): ast.parse(b.decode('utf-8'))
    b32 = base64.b32encode(b).decode(); put += f"base32 -d > code/{n} <<'PAYLOAD'\n" + '\n'.join(b32[i:i + 120] for i in range(0, len(b32), 120)) + '\nPAYLOAD\n'
sums = '\n'.join(f'{H(b)}  code/{n}' for n, b in files.items())
text = r'''nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# 243, research 11: table readings (6f176f41, section 2). CPU only, every input read-only, own folder only. Tests first, then the tables, one ledger after another.
set -eu
umask 077
D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220
date -Is
test ! -e "$D" || { echo "REFUSED: the folder exists"; exit 2; }
mkdir "$D" "$D/code" "$D/out"
cd "$D"
@@PUT@@
cat > SUMS <<'SUMS'
@@SUMS@@
SUMS
sha256sum -c SUMS
cat > chain.sh <<'CHAIN'
D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220
E=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
PY="nice -n 10 ionice -c 2 -n 7 $E/venv/bin/python -B"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR=$D/out
cd $D
step() { echo "$(date -Is) $*" >> chain.log; }
step CHAIN_START
$PY code/test5.py $D/tests_01 > tests_01.log 2>&1; rc=$?
tail -1 tests_01.log >> chain.log; step "TESTS rc=$rc"; [ $rc = 0 ] || { step "CHAIN_END rc=$rc at the tests"; exit; }
$PY code/tables5.py rows out/rows.json > rows.log 2>&1; rc=$?; step "ROWS rc=$rc"; all=$rc
for s in 20261008 20261006 20261007; do
  case $s in 20261008) f=${E}_s08_20261211/ledger_ndpnet_20261008 ;; 20261006) f=$E/ledger_ndpnet_20261006 ;; *) f= ;; esac
  [ -z "$f" ] || { nice -n 10 ionice -c 2 -n 7 cat $f/predictions.sqlite > /dev/null; step "READ_AHEAD $s done"; }
  $PY code/tables5.py ledger $s out/ledger_$s.json 8 > ledger_$s.log 2>&1; rc=$?; step "LEDGER $s rc=$rc"; [ $rc = 0 ] || all=$rc
done
step "CHAIN_END rc=$all"
CHAIN
tmux -S "$D/tmux" new-session -d -s k11_tables2 -c "$D" "bash $D/chain.sh"
sleep 25
tmux -S "$D/tmux" list-panes -F 'pane #{pane_pid} dead=#{pane_dead}' || true
cat chain.log; cat tests_01.log | cut -c1-400
date -Is
'''.replace('@@PUT@@', put.rstrip('\n')).replace('@@SUMS@@', sums)
sys.path.insert(0, str(T / 'cl131_post_seed2_tools/phase_b'))
import ssh_log
assert not ssh_log.DENY.search(text) and not ssh_log.RM.findall(text), 'word filter'
(D / f'deploy5_{V}.sh').open('x', newline='\n', encoding='utf-8').write(text)
(D / 'PLAN_DIGEST_TABLES243.txt').open('x', newline='\n', encoding='utf-8').write(sums + f'\n{H(text.encode())}  deploy5_{V}.sh\n')
print(sums); print(H(text.encode()), f'deploy5_{V}.sh', len(text))
