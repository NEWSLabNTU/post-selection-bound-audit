"""Start script for the B10 cause check: waits for both B10 runs of round r2, then runs seed 06 and seed 07 one after the other on GPU1.
usage: python -B make_cause_start.py ROUND"""
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
P4 = T5 / 'cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools'
R = sys.argv[1]
FILES = {'b10_float64.py': HERE / 'b10_float64.py', 'diag_full_s06.py': T5 / 'cl1332_mtr_nuplan_118/exec/supp01/tools/diag_full_s06.py', 'diag_map_selection_r2.py': P4 / 'diag_map_selection_r2.py'}
WANT = {'diag_full_s06.py': 'd7c1c320317c8ae6bad11ef9610758fc715e31ca844041e265397c57ae73ba82', 'diag_map_selection_r2.py': 'd6fc56b9b739b155071afef90df80fbfad6c2cd8949a71fc78f0a5f92b7ec537'}
parts, sums = [], []
for i, (name, path) in enumerate(FILES.items()):
    text = path.read_bytes().replace(b'\r\n', b'\n').decode('utf-8')
    d = hashlib.sha256(text.encode('utf-8')).hexdigest()
    if d != WANT.get(name, d):
        sys.exit('digest differs: ' + name)
    parts.append("cat > %s <<'EOF_%d'\n%s%sEOF_%d\n" % (name, i, text, '' if text.endswith('\n') else '\n', i))
    sums.append('%s  %s' % (d, name))
chain = (HERE / 'chain_cause.sh').read_text(encoding='utf-8')
parts.append("cat > chain_cause.sh <<'EOF_C'\n%sEOF_C\n" % chain)
sums.append('%s  chain_cause.sh' % hashlib.sha256(chain.encode('utf-8')).hexdigest())
script = '''nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# label-free: cause of the slot-order differences, single against double precision.  Reads my inputs and the B10 results only.
set -euo pipefail
umask 077
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
W=$G/cause_%s
date -Is
[ "$(hostname)" = newslab-118-server ]
test ! -e $W
mkdir $W
cd $W
%s
cp $G/gate_evidence_mtr.py .
cat > SUMS.sha256 <<'EOF_SUMS'
%s
15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5  gate_evidence_mtr.py
EOF_SUMS
sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK
setsid nohup nice -n 15 bash $W/chain_cause.sh > $W/chain.log 2>&1 < /dev/null &
echo "CHAIN_PID $!"
sleep 5
cat $W/chain.log
echo START_DONE
''' % (R, ''.join(parts), '\n'.join(sums))
out = HERE / 'remote' / ('START_CAUSE_%s.sh' % R)
out.open('x', encoding='utf-8', newline='\n').write(script)
print(out.name, len(script), hashlib.sha256(out.read_bytes()).hexdigest())
