# -*- coding: utf-8 -*-
"""PC only. Records the digests of the section 3 plan and tools, writes stage10_01.sh (places the tools on 243 and runs their CPU tests; no forward pass) and start10_01.sh (the go file and the four passes; sent after HP07-a05 is closed and K6 a03 is started, once).
usage: python -I -B make_stage10.py <T5>"""
import ast, base64, hashlib, sys
from pathlib import Path
D, T = Path(__file__).resolve().parent, Path(sys.argv[1]); H = lambda b: hashlib.sha256(b).hexdigest(); F = D.parent / 'fourwin'; put = ''
src = {'strict243.py': F, 'compare4.py': F, 'compare10.py': D, 'run10.py': D, 'test10.py': D, 'ACCEPTANCE_PLAN_TEN243_20261220.md': D}; files = {n: (p / n).read_bytes().replace(b'\r\n', b'\n') for n, p in src.items()}
assert (H(files['strict243.py']), H(files['compare4.py'])) == ('99db59599ee98926e460426ee010985870e96d5ae628cfd5b5af2346cc68d0d8', '01ca091407048e5e9c91232bfef41623e178617affbfc767dfb1536ea5c9bf46')
for n, b in files.items():
    if n.endswith('.py'): ast.parse(b.decode('utf-8'))
    b32 = base64.b32encode(b).decode(); put += f"base32 -d > code3/{n} <<'PAYLOAD'\n" + '\n'.join(b32[i:i + 120] for i in range(0, len(b32), 120)) + '\nPAYLOAD\n'
sums = '\n'.join(f'{H(b)}  code3/{n}' for n, b in files.items()); ENV = '''D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220
PY=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
'''
stage = r'''# 243, research 11: the tools of section 3 (6f176f41) and their CPU tests. No forward pass is started here. Own folder only.
set -eu
umask 077
@@ENV@@date -Is
cd "$D"
test ! -e code3 || { echo "REFUSED: already there"; exit 2; }
mkdir code3
@@PUT@@
cat > SUMS3 <<'SUMS'
@@SUMS@@
SUMS
sha256sum -c SUMS3
tmux -S "$D/tmux" new-session -d -s k11_test10 -c "$D" "nice -n 10 $PY -B code3/test10.py $D $D/tests_10 > tests_10.log 2>&1"
sleep 40
cut -c1-330 tests_10.log
date -Is
'''.replace('@@ENV@@', ENV).replace('@@PUT@@', put.rstrip('\n')).replace('@@SUMS@@', sums)
start = r'''nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# 243, research 11: section 3 (6f176f41), the ten other trigger windows of N2 06, four passes, one process at a time. Sent once, after HP07-a05 is closed and K6 a03 is started. Own folder only.
set -eu
umask 077
@@ENV@@date -Is
cd "$D"
sha256sum -c SUMS3
grep -q '^TEST10_RESULT PASS' tests_10.log || { echo "REFUSED: the tests have not passed"; exit 2; }
test ! -e GO_S3.txt; test ! -e s3; test ! -e s3.log
if tmux -S "$D/tmux" has-session -t k11_ten 2>/dev/null; then echo "REFUSED: session exists"; exit 2; fi
echo "$(date -Is) HP07-a05 is closed and K6 a03 is started, see the records of research 11 on the PC" > GO_S3.txt
tmux -S "$D/tmux" new-session -d -s k11_ten -c "$D" "$PY -B code3/run10.py $D > s3.log 2>&1"
sleep 20
tmux -S "$D/tmux" list-panes -t k11_ten -F 'pane #{pane_pid} dead=#{pane_dead}' || true
cut -c1-420 s3.log
date -Is
'''.replace('@@ENV@@', ENV)
sys.path.insert(0, str(T / 'cl131_post_seed2_tools/phase_b'))
import ssh_log
for x in (stage, start): assert not ssh_log.DENY.search(x) and not ssh_log.RM.findall(x), 'word filter'
for n, x in (('stage10_01.sh', stage), ('start10_01.sh', start)): (D / n).open('x', newline='\n', encoding='utf-8').write(x); sums += f'\n{H(x.encode())}  {n}'
(D / 'PLAN_DIGEST_TEN243.txt').open('x', newline='\n', encoding='utf-8').write(sums + '\n'); print(sums)
