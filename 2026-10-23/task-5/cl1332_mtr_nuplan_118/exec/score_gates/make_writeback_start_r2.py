import hashlib
from pathlib import Path
H = Path(__file__).resolve().parent
t = lambda n: (H / n).read_text(encoding='utf-8')
d = lambda s: hashlib.sha256(s.encode('utf-8')).hexdigest()
body, run = t('writeback_mtr_r2.py'), t('remote/START_WRITEBACK_r1.sh')
run = run[run.index("cat > writeback_r1/run.sh <<'EOF_R'\n") + len("cat > writeback_r1/run.sh <<'EOF_R'\n"):run.index("EOF_R\nsetsid")]
for a, b in (('cd $G/writeback_r1', 'cd $G/writeback_r2'), ('until [ -e $P/log/checks_gpu1_s08_w2/CHAIN_DONE ]', 'until grep -q WRITEBACK_END $G/writeback_r1/run.log && [ -e $P/log/checks_gpu1_s08_w2/CHAIN_DONE ]'), ('writeback 07 start', 'writeback r2 07 start'), ('writeback 07 rc', 'writeback r2 07 rc')):
    assert run.count(a) == 1, a
    run = run.replace(a, b)
s = r'''nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# label-free: second version of the write-back comparison of seed 07; waits for the first one and gives way to seed 08
set -euo pipefail
umask 077
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
mkdir $G/writeback_r2
cd $G/writeback_r2
cat > writeback_mtr.py <<'EOF_F'
@BODY@EOF_F
cp $G/writeback_r1/gate_evidence_mtr.py $G/writeback_r1/T3_LIST.json .
echo "@SHA@  writeback_mtr.py" | sha256sum -c --quiet
echo "@G@  gate_evidence_mtr.py" | sha256sum -c --quiet
echo "@L@  T3_LIST.json" | sha256sum -c --quiet && echo PACKAGE_OK
cat > run.sh <<'EOF_R'
@RUN@EOF_R
setsid nohup bash run.sh > run.log 2>&1 < /dev/null &
echo "RUN_PID $!"
sleep 5
tail -n 2 run.log
echo START_DONE
'''.replace('@BODY@', body).replace('@SHA@', d(body)).replace('@RUN@', run).replace('@G@', d(t('gate_evidence_mtr.py'))).replace('@L@', d(t('T3_LIST.json')))
(H / 'remote/START_WRITEBACK_r2.sh').open('x', encoding='utf-8', newline='\n').write(s)
print(d(s), 'START_WRITEBACK_r2.sh')
print(d(body), 'writeback_mtr_r2.py')
print(d(t('ACCEPTANCE_PLAN_WRITEBACK_r2.md')), 'ACCEPTANCE_PLAN_WRITEBACK_r2.md')
print(run)
