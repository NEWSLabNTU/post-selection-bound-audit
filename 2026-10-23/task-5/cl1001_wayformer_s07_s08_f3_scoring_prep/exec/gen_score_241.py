"""CL1001: write the 241 scoring driver for one seed under the 2026-12-07 ruling (bwrap private view), and its launcher.
Driver order: check_disposition before (host) -> scoring inside bwrap (p4_score_r2.py) -> check_disposition after
(host, /tmp3 still absent) -> check_seed_241.py rehearsal. One process at a time, nice 15 / ionice -c2 -n7, CPU only.
bwrap view: a tmpfs root on which every host top-level entry is bound at its own path (directories --bind, read-write,
recursive; /dev --dev-bind; /proc --bind; symlinks re-created), so no host path is remapped or hidden; then only the
three disposition files are bound read-only at their original /tmp3 paths. The full argv is written to
BWRAP_CMD_<TAG>.txt (printf %q) and bwrap --version to the log before the run.
usage: python -B gen_score_241.py SEED EXPECT_FILE CONFIG_FILE DISP_EXPECT_FILE TAG
       -> records/score_run_<TAG>.sh, records/launch_score_<TAG>_241.sh"""
import hashlib
import json
import sys
from pathlib import Path

REC = Path(__file__).resolve().parents[1] / 'records'
seed, expect, cfg, disp, tag = int(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]), sys.argv[5]
nn = str(seed)[-2:]
root = f'/home/thsxw/cl812_s{nn}_rehearsal_01'
sha = {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in (expect, cfg, disp)}
D = json.loads(disp.read_bytes())
cont = D['continuation']
dec_sha = D['files']['decision.json']
binds = ' '.join(f'--ro-bind $ROOT/pair_01/disposition/{n} {cont}/{n}' for n in ('decision.json', 'investigation.json', 'owner.json'))
driver = f'''#!/bin/bash
set -u
ROOT={root}
E=$ROOT/cl1001_exec
cd $E
export PYTHONPATH=$ROOT/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code
export CUDA_VISIBLE_DEVICES=
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
LOG=$E/SCORE_{tag}.log
stop() {{ echo "SCORE_STOP $1 $(date '+%F %T')" >> $LOG; exit 1; }}
host() {{ name=$1; shift; echo "START $name $(date '+%F %T')" >> $LOG
  nice -n 15 ionice -c2 -n7 "$PY" -Bu "$@" > $E/{tag}_$name.out 2>&1; rc=$?
  echo "END $name rc=$rc $(date '+%F %T')" >> $LOG; [ $rc -eq 0 ] || stop "$name rc=$rc"; }}
result() {{ grep -q "^RESULT $2 PASS$" $E/{tag}_$1.out || stop "$1 result not PASS"; }}
host disposition_before check_disposition_241.py {disp.name} {sha[disp]} before
result disposition_before "disposition before"
args=(--tmpfs /)
for d in /*; do
  case "$d" in
    /proc) args+=(--bind /proc /proc);;
    /dev) args+=(--dev-bind /dev /dev);;
    *) if [ -L "$d" ]; then args+=(--symlink "$(readlink "$d")" "$d"); else args+=(--bind "$d" "$d"); fi;;
  esac
done
args+=({binds})
cmd=(bwrap "${{args[@]}}" nice -n 15 ionice -c2 -n7 "$PY" -Bu p4_score_r2.py {cfg.name} {sha[cfg]} {cont}/decision.json {dec_sha})
printf '%q ' "${{cmd[@]}}" > $E/BWRAP_CMD_{tag}.txt; echo >> $E/BWRAP_CMD_{tag}.txt
echo "BWRAP_VERSION $(bwrap --version)" >> $LOG
echo "START score_bwrap $(date '+%F %T')" >> $LOG
"${{cmd[@]}}" > $E/{tag}_score.out 2>&1; rc=$?
echo "END score_bwrap rc=$rc $(date '+%F %T')" >> $LOG
[ $rc -eq 0 ] || stop "score_bwrap rc=$rc"
host disposition_after check_disposition_241.py {disp.name} {sha[disp]} after
result disposition_after "disposition after"
host check_rehearsal check_seed_241.py {expect.name} {sha[expect]} rehearsal
result check_rehearsal rehearsal
echo "SCORE_DONE $(date '+%F %T')" >> $LOG
'''
out = REC / f'score_run_{tag}.sh'
with out.open('x', newline='\n') as h:
    h.write(driver)
files = [(expect.name, sha[expect]), (cfg.name, sha[cfg]), (disp.name, sha[disp]), (out.name, hashlib.sha256(out.read_bytes()).hexdigest())]
checks = ' '.join(f'{n}:{s}' for n, s in files)
launch = f'''set -eu
nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
df -B1 --output=avail /home | tail -1
E={root}/cl1001_exec
cd $E
for f in {checks}; do echo "${{f#*:}}  ${{f%%:*}}" | sha256sum -c -; done
sha256sum p4_score_r2.py check_disposition_241.py check_seed_241.py
grep -q CHAIN_DONE CHAIN_*.log
test ! -e SCORE_{tag}.log
test ! -e {root}/pair_01/run/score.primary
pgrep -u thsxw -f "p4_fixture.py|p4_score_r2.py|check_seed_241.py" && {{ echo STOP: another CL1001 process runs; exit 6; }} || true
nohup setsid bash score_run_{tag}.sh > /dev/null 2>&1 < /dev/null &
sleep 2
cat SCORE_{tag}.log
echo LAUNCHED
'''
lo = REC / f'launch_score_{tag}_241.sh'
with lo.open('x', newline='\n') as h:
    h.write(launch)
for p in (out, lo):
    print(p.name, hashlib.sha256(p.read_bytes()).hexdigest())
