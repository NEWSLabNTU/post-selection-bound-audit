# Rehearsal of the send script in Git Bash on the PC.  usage: launch_rehearsal.sh LAUNCH.sh READ.sh NEW_EMPTY_ROOT
# Only paths are replaced; nvidia-smi, hostname, id, setsid, flock, df, ps and the model python are stand-ins, and so is the stored header.
# Nothing leaves the PC.
set -u
LAUNCH=$1; READ=$2; ROOT=$(cygpath -u "$3")
T5=/d/Codex/2026-10-23/task-5; EX=$T5/cl829_mtr_formal_training_entry/exec; PC=$EX/cl1330_nuplan_pc_20261222; OLD=$EX/eval_4090_production_20261212/tools
R4=$EX/label_free_throughput_20261206/nuplan/rehearsal_4/tree/label_free_entry/throughput
site() {
  E=$1/home/thsxw/mtr_eval_118_20261212; P=$E/prod_r1; M=$1/home/thsxw/cl820/cl823; T=$P/diag_64k7_s07_a01
  S4=$1/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_originals_s07
  mkdir -p $P/diag_64k7 $P/tools $P/jobs/checks_gpu1_s07 $P/payload $E/payload $E/tools $E/tree/label_free_entry/throughput $M/src/unitraj/models/mtr $M/venv/bin $S4 $1/bin
  cp $OLD/diag_float64_r3.py $OLD/diag_map_selection_r2.py $OLD/judge_float64_r2.py $P/diag_64k7/
  cp $OLD/ledger_4090_r2.py $OLD/compare_ledgers.py $PC/resource07/ledger_4090_s07_pc.py $P/tools/
  cp $PC/s07/prod_r1/jobs/checks_gpu1_s07/gpu1_originals_s07.json $P/jobs/checks_gpu1_s07/
  cp $PC/s07/prod_r1/payload/EVAL_07_118_GPU1.json $P/payload/
  cp $PC/a1_rebind_01/replacement/payload/A1_DERIVED_FROM_06_SEED07.json $PC/a1_rebind_01/replacement/payload/WEIGHTS_07_E40.json $E/payload/
  cp $EX/eval_4090_118_20261212/tools/formal_model_118.py $E/tools/
  cp $R4/entry_tp.py $R4/mtr_adapter_tp.py $E/tree/label_free_entry/throughput/
  tr -d '\r' < $T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR.py > $M/src/unitraj/models/mtr/MTR.py
  echo toy-header > $S4/HEADER.json
  printf '#!/bin/bash\nif [[ "$*" == *nounits* ]]; then echo "1, ${TOY_CARD:-GPU-911e7491-9515-5b40-860a-2a3e24c60be8}, NVIDIA GeForce RTX 4090, 615.71.09, ${TOY_FREE:-19038}"; else echo toy-card; fi\n' > $1/bin/nvidia-smi
  printf '#!/bin/bash\necho ${TOY_HOST:-newslab-118-server}\n' > $1/bin/hostname
  printf '#!/bin/bash\necho ${TOY_USER:-thsxw}\n' > $1/bin/id
  printf '#!/bin/bash\nexec "$@"\n' > $1/bin/setsid
  printf '#!/bin/bash\nexit ${TOY_LOCK:-0}\n' > $1/bin/flock
  printf '#!/bin/bash\necho Avail; echo ${TOY_DISK:-90000000}\n' > $1/bin/df
  printf '#!/bin/bash\necho toy-ps\n' > $1/bin/ps
  printf '#!/bin/bash\necho "$CUDA_VISIBLE_DEVICES|$PYTHONHASHSEED|$HOME|$4|$5"\n[ "$4" != "${TOY_BREAK:-}" ] || exit 1\ncase $4 in report) echo done > SUMMARY.json ;; *) echo done > $4.json ;; esac\n' > $M/venv/bin/python
  chmod +x $1/bin/* $M/venv/bin/python
  sed "s#/home/thsxw#$1/home/thsxw#g" $LAUNCH > $1/launch.sh
  sed "s#/home/thsxw#$1/home/thsxw#g" $READ > $1/read.sh
  # run.sh inside the package carries the paths too, so its line in the own list is recomputed for the stand-in only; the same for the toy header
  H=$(sed -n "/<<'EOF_run_sh'/,/^EOF_run_sh/p" $1/launch.sh | sed '1d;$d' | sha256sum | cut -d' ' -f1)
  sed -i "s/^[0-9a-f]\{64\}  run.sh$/$H  run.sh/; /HEADER.json 2/s/684f7a48b6f7d9c6c82f12ce1a9e7dc5b82c07c2fd3253f8d5f77dc57f9fe10e/$(sha256sum < $S4/HEADER.json | cut -c1-64)/" $1/launch.sh
}
send() { env "$@" "PATH=$R/bin:$PATH" /usr/bin/bash --noprofile --norc -s < $R/launch.sh > $R/out.txt 2>&1; }
settle() { for i in $(seq 60); do [ "$(grep -c ALL_END $T/RUN.log 2>/dev/null)" = "$1" ] && return; sleep 1; done; }       # the read comes after the run has ended
one() {   # name, expected exit, expected words, expected number of files in the target, environment of the (last) send
  name=$1; want=$2; words=$3; files=$4; shift 4
  R=$ROOT/$name; mkdir -p $R; site $R; ends=1
  case $name in
    foreign) mkdir $T; echo other > $T/run.sh ;;
    tampered) echo x >> $P/tools/compare_ledgers.py ;;
    nofile) mv $E/payload/WEIGHTS_07_E40.json $E/payload/other.json ;;
    nodrive) mv $S4 $S4.gone ;;
    slow) sed -i 's/^set -eu$/set -eu; SECONDS=201/' $R/launch.sh ;;
    empty) mkdir $T ;;
    cut) head -c 20000 $R/launch.sh > $R/part.sh; mv $R/part.sh $R/launch.sh ;;
    resume_control) send TOY_BREAK=control; settle 1; cp $R/out.txt $R/first.txt; ends=2 ;;
    resume_main) send TOY_BREAK=main; settle 1; cp $R/out.txt $R/first.txt; ends=2 ;;
    alive) send TOY_BREAK=control; settle 1 ;;
    finished) send A=1; settle 1 ;;
  esac
  send "$@"; rc=$?
  [ $rc = 0 ] && [ $name != cut ] && settle $ends
  env "PATH=$R/bin:$PATH" /usr/bin/bash --noprofile --norc -s < $R/read.sh > $R/read.txt 2>&1; rr=$?
  if [ -e $T ]; then n=$(ls $T | wc -l); else n=-1; fi       # -1: no folder; an empty folder would block every later send
  if [ $rc = $want ] && [ $rr = 0 ] && cat $R/out.txt $R/read.txt | grep -q "$words" && [ $n = $files ]; then v=ok; else v=WRONG; fi
  echo "$v $name: exit $rc (expected $want), '$words' $(grep -c "$words" $R/out.txt)+$(grep -c "$words" $R/read.txt), files $n (expected $files), ISSUED $(grep -c '^ISSUED' $R/out.txt)"
}
one good 0 'ALL_END 0' 17 A=1 &
one short 3 'NOT_ISSUED card memory 14335' -1 TOY_FREE=14335 &
one unread 3 'NOT_ISSUED card memory reading' -1 'TOY_FREE=[N/A]' &
one host 3 'NOT_ISSUED host' -1 TOY_HOST=other &
one user 3 'NOT_ISSUED user' -1 TOY_USER=other &
one card 3 'NOT_ISSUED card identity' -1 TOY_CARD=GPU-other &
one slow 3 'NOT_ISSUED checks took too long' -1 A=1 &
one empty 3 'NOT_ISSUED folder incomplete or different' 0 A=1 &
one disk 3 'NOT_ISSUED local disk' -1 TOY_DISK=41943039 &
one tampered 3 'NOT_ISSUED site file differs' -1 A=1 &
one nofile 3 'NOT_ISSUED site file differs' -1 A=1 &
one nodrive 3 'NOT_ISSUED stored ledger not readable' -1 A=1 &
wait
one cut 2 'syntax error' -1 A=1 &
one foreign 3 'NOT_ISSUED folder incomplete or different' 1 A=1 &
one alive 3 'NOT_ISSUED a run is alive' 13 TOY_LOCK=1 &
one finished 3 'NOT_ISSUED already finished' 17 A=1 &
one mainfails 0 'ALL_END 1' 10 TOY_BREAK=main &
one controlfails 0 'ALL_END 1' 13 TOY_BREAK=control &
one resume_main 0 'main START attempt 2' 19 A=1 &
one resume_control 0 'main ALREADY_DONE' 19 A=1 &
wait
for c in good resume_control; do echo "== $c"; cat $ROOT/$c/home/thsxw/mtr_eval_118_20261212/prod_r1/diag_64k7_s07_a01/RUN.log; done
cat $ROOT/good/home/thsxw/mtr_eval_118_20261212/prod_r1/diag_64k7_s07_a01/*.out | sed "s#$ROOT/good##g"
