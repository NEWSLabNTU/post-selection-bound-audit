"""Build scripts/test118_r8_02.sh: what test 01 left open, the real model on arms N1:0.1 and N1b:0.1 of two windows where r5 does not stop. Reads the programs test 01 put on 118 (digests checked). Processor only."""
import hashlib, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; sums = ''.join((H / 'PLAN_DIGESTS_01.txt').read_text().splitlines(True)[2:]); assert sums.count('\n') == 6
(H / 'PLAN_DIGESTS_02.txt').open('x', newline='\n').write(f'recorded {time.strftime("%Y-%m-%dT%H:%M:%S%z")} before the run\n{hashlib.sha256((H / "ACCEPTANCE_PLAN_CL1192_R8.md").read_bytes()).hexdigest()}  ACCEPTANCE_PLAN_CL1192_R8.md\n{sums}')
t = (H / 'scripts/test118_r8_01.sh').read_text(); env = next(x for x in t.splitlines() if x.startswith('export CUDA')); py = next(x for x in t.splitlines() if x.startswith('PY='))
s = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1192: entry r8 against r5, real NDPNet model, N1:0.1 and N1b:0.1 on two windows, processor only, no labels, no card. New folder only. Deletes nothing.
set -eu; C=/home/thsxw/dense_checks118_20261214; S=$C/r8_test_01; T=$C/r8_test_02; H=/home/thsxw/ndp_hours118_20261211; test -e $T && {{ echo REFUSED_exists; exit 1; }}; mkdir $T $T/tmp; cd $S
sha256sum -c --quiet - <<'SUMS' && echo DIGESTS_OK
{sums}SUMS
cd $T; {env}
{py}
e() {{ nice -n 19 timeout 840 $PY -B $S/n0_ledger_$1.py --model ndpnet --seed 20261006 --checkpoint $K --inputs $N --device cpu --output $T/real_$1 --windows $S/small.txt --arms N1:0.1,N1b:0.1 --keep-tail > $T/real_$1.log 2>&1; echo "ENTRY real_$1 exit $? $(tail -1 $T/real_$1.log | cut -c1-200)"; }}
e r5 & e r8 & wait; $PY -B $S/compare_r5_r8.py real_r5 real_r8 2>&1 | tail -1; echo "EXIT_real_n1 ${{PIPESTATUS[0]}}"; date -Is
'''
(H / 'scripts/test118_r8_02.sh').open('xb').write(s.encode()); print(hashlib.sha256(s.encode()).hexdigest(), len(s))
