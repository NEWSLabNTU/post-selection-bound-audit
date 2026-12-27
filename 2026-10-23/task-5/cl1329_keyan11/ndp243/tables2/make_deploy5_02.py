# -*- coding: utf-8 -*-
"""PC only. Version 02 of the table readings: the same readings, but each zero-amplitude file is first read once from start to end, one process at a time, so that the disk does no scattered reads. Writes v2/tables5.py, the digests and deploy5_02.sh.
usage: python -I -B make_deploy5_02.py <T5>"""
import ast, base64, hashlib, sys
from pathlib import Path
D, T = Path(__file__).resolve().parent, Path(sys.argv[1]); H = lambda b: hashlib.sha256(b).hexdigest(); V2 = D / 'v2'; V2.mkdir(); s = (D / 'tables5.py').read_text('utf-8'); assert H(s.encode()) == '0fe20486e82d639f422a07a7f41e7403c59c77f70297b6919c39a816b07cf6b3'
E = [('def shard(job):\n    seed, n = job; r =', '''LOCK = None  # set in the pool: one process at a time reads a whole file from the disk, the rows are then taken from memory


def set_lock(k): global LOCK; LOCK = k


def warm(product, seed, n):
    p = J / 'runs' / (J / f'done/{product}_{seed}_{n}').read_text().split()[1] / f'{product}_0.sqlite'
    with LOCK or nullcontext(), p.open('rb') as f:
        while f.read(16 << 20): pass


def shard(job):
    seed, n = job; [warm(p, seed, n) for p in (('N1', 'N2') if seed == 20261006 else ('N1',))]; r ='''),
     ('from multiprocessing import Pool\n', 'from contextlib import nullcontext\nfrom multiprocessing import Lock, Pool\n'),
     ('with Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 6) as p:', 'with Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 6, set_lock, (Lock(),)) as p:')]
for a, b in E: assert s.count(a) == 1, a[:40]; s = s.replace(a, b)
ast.parse(s); (V2 / 'tables5.py').open('x', encoding='utf-8', newline='\n').write(s)
plan = '''# 验收计划补充 01：243 四项读表换版本

接 ACCEPTANCE_PLAN_TABLES243_20261220.md（29d82915ab5c069226d28e66e547cf357194a108ea34bfef7756a03d7dc187ab），性质、判定值、该过和该不过的例子一条不改。
- 原因：第一版 8 个进程各自按窗随机读，机械盘被占满，合计约 23 MiB/s，06 还没开始。第一版的账本读数没有产出，表三、表四已出，照用。
- 改动：tables5.py 在读一片之前，先由一个进程把该片的零幅文件从头到尾顺序读一遍（同一时刻只有一个进程这样读），再从内存里取行。取行、距离、档、核对都没有动。
- 自测 test5.py 原字节整套重过，通过才读账本。
- 负责人已授权只读 07 正式账本一个目录（OWNER_RULING_TABLES07_20261220.txt，8a439a22）；权重条件已核过，相同。07 整本读。
'''
(V2 / 'ACCEPTANCE_PLAN_TABLES243_SUPP01_20261220.md').open('x', encoding='utf-8', newline='\n').write(plan)
files = {n: (p / n).read_bytes().replace(b'\r\n', b'\n') for n, p in {'tables5.py': V2, 'test5.py': D, 'compare4.py': D.parent / 'fourwin', 'ACCEPTANCE_PLAN_TABLES243_SUPP01_20261220.md': V2}.items()}; put = ''
for n, b in files.items(): b32 = base64.b32encode(b).decode(); put += f"base32 -d > code2/{n} <<'PAYLOAD'\n" + '\n'.join(b32[i:i + 120] for i in range(0, len(b32), 120)) + '\nPAYLOAD\n'
sums = '\n'.join(f'{H(b)}  code2/{n}' for n, b in files.items())
text = r'''# 243, research 11: version 02 of the table readings (6f176f41, section 2). Stops my own first chain, then tests and reads again. CPU only, inputs read-only, own folder only.
set -eu
umask 077
D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220
cd "$D"
date -Is
test ! -e code2; test ! -e chain2.sh; test -e ALLOW_07.txt; ls out
tmux -S "$D/tmux" list-sessions
tmux -S "$D/tmux" kill-session -t k11_tables2
sleep 3
echo "still there of my first chain: $(pgrep -u thsxw -f 'code/tables5.py ledger' | wc -l)"
echo "$(date -Is) CHAIN_STOPPED by research 11: the first version read the disk in scattered order; no ledger reading had been written" >> chain.log
mkdir code2
@@PUT@@
cat > SUMS2 <<'SUMS'
@@SUMS@@
SUMS
sha256sum -c SUMS2
cat > chain2.sh <<'CHAIN'
D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220
E=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
PY="nice -n 10 ionice -c 2 -n 7 $E/venv/bin/python -B"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR=$D/out
cd $D
step() { echo "$(date -Is) $*" >> chain.log; }
step CHAIN2_START
$PY code2/test5.py $D/tests_02 > tests_02.log 2>&1; rc=$?
tail -1 tests_02.log >> chain.log; step "TESTS2 rc=$rc"; [ $rc = 0 ] || { step "CHAIN_END rc=$rc at the tests"; exit; }
all=0
for s in 20261008 20261006 20261007; do
  case $s in 20261008) f=${E}_s08_20261211/ledger_ndpnet_20261008 ;; 20261006) f=$E/ledger_ndpnet_20261006 ;; *) f= ;; esac
  [ -z "$f" ] || { nice -n 10 ionice -c 2 -n 7 cat $f/predictions.sqlite > /dev/null; step "READ_AHEAD $s done"; }
  $PY code2/tables5.py ledger $s out/ledger_$s.json 6 > ledger2_$s.log 2>&1; rc=$?; step "LEDGER $s rc=$rc"; [ $rc = 0 ] || all=$rc
done
step "CHAIN_END rc=$all"
CHAIN
tmux -S "$D/tmux" new-session -d -s k11_tables2b -c "$D" "bash $D/chain2.sh"
sleep 25
tail -4 chain.log; cut -c1-200 tests_02.log
date -Is
'''.replace('@@PUT@@', put.rstrip('\n')).replace('@@SUMS@@', sums)
sys.path.insert(0, str(T / 'cl131_post_seed2_tools/phase_b'))
import ssh_log
print('DENY', ssh_log.DENY.search(text), 'RM', ssh_log.RM.findall(text))
assert not ssh_log.DENY.search(text) and not ssh_log.RM.findall(text), 'word filter'
(D / 'deploy5_02.sh').open('x', newline='\n', encoding='utf-8').write(text); (D / 'PLAN_DIGEST_TABLES243_02.txt').open('x', newline='\n', encoding='utf-8').write(sums + f'\n{H(text.encode())}  deploy5_02.sh\n'); print(sums); print(H(text.encode()), 'deploy5_02.sh')
