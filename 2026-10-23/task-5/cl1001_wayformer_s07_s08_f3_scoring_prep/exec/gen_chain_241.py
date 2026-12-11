"""CL1001: write the 241 chain driver for one seed (plan part B order: inputs -> prod_a1 -> a1 -> fixture -> refusals),
one process at a time, nice 15 / ionice -c2 -n7, CPU only (CUDA_VISIBLE_DEVICES empty). Stops at the first non-zero rc
or at a checker RESULT other than PASS. Scoring is not in the chain (held, plan part B row P4-score).
usage: python -B gen_chain_241.py SEED EXPECT_FILE CONFIG_FILE TAG  -> records/chain_<TAG>.sh and records/launch_<TAG>_241.sh"""
import hashlib
import sys
from pathlib import Path

REC = Path(__file__).resolve().parents[1] / 'records'
seed, expect, cfg, tag = int(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
nn = str(seed)[-2:]
root = f'/home/thsxw/cl812_s{nn}_rehearsal_01'
es, cs = (hashlib.sha256(p.read_bytes()).hexdigest() for p in (expect, cfg))
chain = f'''#!/bin/bash
set -u
ROOT={root}
E=$ROOT/cl1001_exec
cd $E
export PYTHONPATH=$ROOT/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code
export CUDA_VISIBLE_DEVICES=
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
LOG=$E/CHAIN_{tag}.log
step() {{ name=$1; shift; echo "START $name $(date '+%F %T')" >> $LOG
  nice -n 15 ionice -c2 -n7 "$PY" -Bu "$@" > $E/{tag}_$name.out 2>&1; rc=$?
  echo "END $name rc=$rc $(date '+%F %T')" >> $LOG
  [ $rc -eq 0 ] || {{ echo "CHAIN_STOP $name rc=$rc" >> $LOG; exit 1; }}; }}
result() {{ grep -q "^RESULT $2 PASS$" $E/{tag}_$1.out || {{ echo "CHAIN_STOP $1 result not PASS" >> $LOG; exit 1; }}; }}
step check_inputs check_seed_241.py {expect.name} {es} inputs
result check_inputs inputs
step prod_a1 p4_fixture.py prod_a1 {cfg.name} {cs}
step check_a1 check_seed_241.py {expect.name} {es} a1
result check_a1 a1
step fixture p4_fixture.py fixture {cfg.name} {cs}
step refusals p4_fixture.py refusals {cfg.name} {cs}
echo "CHAIN_DONE $(date '+%F %T')" >> $LOG
'''
out = REC / f'chain_{tag}.sh'
with out.open('x', newline='\n') as h:
    h.write(chain)
launch = f'''set -eu
nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
df -B1 --output=avail /home | tail -1
E={root}/cl1001_exec
cd $E
for f in {expect.name}:{es} {cfg.name}:{cs} chain_{tag}.sh:{hashlib.sha256(out.read_bytes()).hexdigest()}; do echo "${{f#*:}}  ${{f%%:*}}" | sha256sum -c -; done
test ! -e CHAIN_{tag}.log
pgrep -u thsxw -f "p4_fixture.py|check_seed_241.py" && {{ echo STOP: another CL1001 process runs; exit 6; }} || true
nohup setsid bash chain_{tag}.sh > /dev/null 2>&1 < /dev/null &
sleep 2
cat CHAIN_{tag}.log
echo LAUNCHED
'''
lo = REC / f'launch_{tag}_241.sh'
with lo.open('x', newline='\n') as h:
    h.write(launch)
for p in (out, lo):
    print(p.name, hashlib.sha256(p.read_bytes()).hexdigest())
