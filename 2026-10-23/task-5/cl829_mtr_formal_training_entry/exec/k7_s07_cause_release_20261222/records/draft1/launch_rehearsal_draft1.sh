# Rehearsal of the send script in Git Bash on the PC.  usage: launch_rehearsal.sh LAUNCH.sh READ.sh NEW_EMPTY_ROOT
# Only paths are replaced; nvidia-smi, hostname, id, setsid, ps and the model python are stand-ins.  Nothing leaves the PC.
set -u
LAUNCH=$1; READ=$2; ROOT=$(cygpath -u "$3")
T5=/d/Codex/2026-10-23/task-5; EX=$T5/cl829_mtr_formal_training_entry/exec; PC=$EX/cl1330_nuplan_pc_20261222; OLD=$EX/eval_4090_production_20261212/tools
R4=$EX/label_free_throughput_20261206/nuplan/rehearsal_4/tree/label_free_entry/throughput
FAIL=0
site() {
  E=$1/home/thsxw/mtr_eval_118_20261212; P=$E/prod_r1; M=$1/home/thsxw/cl820/cl823
  mkdir -p $P/diag_64k7 $P/tools $P/jobs/checks_gpu1_s07 $P/payload $E/payload $E/tools $E/tree/label_free_entry/throughput $M/src/unitraj/models/mtr $M/venv/bin $1/bin
  cp $OLD/diag_float64_r3.py $OLD/diag_map_selection_r2.py $OLD/judge_float64_r2.py $P/diag_64k7/
  cp $OLD/ledger_4090_r2.py $OLD/compare_ledgers.py $PC/resource07/ledger_4090_s07_pc.py $P/tools/
  cp $PC/s07/prod_r1/jobs/checks_gpu1_s07/gpu1_originals_s07.json $P/jobs/checks_gpu1_s07/
  cp $PC/s07/prod_r1/payload/EVAL_07_118_GPU1.json $P/payload/
  cp $PC/a1_rebind_01/replacement/payload/A1_DERIVED_FROM_06_SEED07.json $PC/a1_rebind_01/replacement/payload/WEIGHTS_07_E40.json $E/payload/
  cp $EX/eval_4090_118_20261212/tools/formal_model_118.py $E/tools/
  cp $R4/entry_tp.py $R4/mtr_adapter_tp.py $E/tree/label_free_entry/throughput/
  tr -d '\r' < $T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR.py > $M/src/unitraj/models/mtr/MTR.py
  printf '#!/bin/bash\nif [[ "$*" == *nounits* ]]; then echo "1, GPU-911e7491-9515-5b40-860a-2a3e24c60be8, NVIDIA GeForce RTX 4090, 615.71.09, ${TOY_FREE:-19038}"; else echo toy-card; fi\n' > $1/bin/nvidia-smi
  printf '#!/bin/bash\necho ${TOY_HOST:-newslab-118-server}\n' > $1/bin/hostname
  printf '#!/bin/bash\necho thsxw\n' > $1/bin/id
  printf '#!/bin/bash\nexec "$@"\n' > $1/bin/setsid
  printf '#!/bin/bash\necho Avail; echo ${TOY_DISK:-90000000}\n' > $1/bin/df
  printf '#!/bin/bash\necho toy-ps\n' > $1/bin/ps
  printf '#!/bin/bash\necho "$CUDA_VISIBLE_DEVICES|$PYTHONHASHSEED|$HOME|$5"\n[ "$5" != "${TOY_BREAK:-}" ]\n' > $M/venv/bin/python
  chmod +x $1/bin/* $M/venv/bin/python
  sed "s#/home/thsxw#$1/home/thsxw#g" $LAUNCH > $1/launch.sh
  sed "s#/home/thsxw#$1/home/thsxw#g" $READ > $1/read.sh
  # run.sh inside the package carries the paths too, so its line in the own list is recomputed for the stand-in only
  H=$(sed -n "/<<'EOF_run_sh'/,/^EOF_run_sh/p" $1/launch.sh | sed '1d;$d' | sha256sum | cut -d' ' -f1)
  sed -i "s/^[0-9a-f]\{64\}  run.sh$/$H  run.sh/" $1/launch.sh
}
one() {   # name, expected exit, expected words, expected number of files in the target, environment
  name=$1; want=$2; words=$3; files=$4; shift 4
  R=$ROOT/$name; mkdir -p $R; site $R
  [ $name = exists ] && mkdir $P/diag_64k7_s07_a01
  [ $name = tampered ] && echo x >> $P/tools/compare_ledgers.py
  [ $name = nofile ] && mv $E/payload/WEIGHTS_07_E40.json $E/payload/other.json
  env "$@" "PATH=$R/bin:$PATH" /usr/bin/bash --noprofile --norc -s < $R/launch.sh > $R/out.txt 2>&1; rc=$?
  env "PATH=$R/bin:$PATH" /usr/bin/bash --noprofile --norc -s < $R/read.sh > $R/read.txt 2>&1; rr=$?
  n=$(ls $P/diag_64k7_s07_a01 2>/dev/null | wc -l)
  if [ $rc = $want ] && [ $rr = 0 ] && grep -q "$words" $R/out.txt $R/read.txt && [ $n = $files ]; then v=ok; else v=WRONG; FAIL=1; fi
  echo "$v $name: exit $rc (expected $want), '$words' $(grep -c "$words" $R/out.txt)+$(grep -c "$words" $R/read.txt), files $n (expected $files)"
}
one good 0 'ALL_END 0' 13 A=1 &
one short 3 'NOT_ISSUED card memory 14335' 0 TOY_FREE=14335 &
one unread 3 'NOT_ISSUED card memory reading' 0 'TOY_FREE=[N/A]' &
one host 3 'NOT_ISSUED host' 0 TOY_HOST=other &
one exists 3 'NOT_ISSUED target folder exists' 0 A=1 &
one tampered 3 'NOT_ISSUED site file differs' 0 A=1 &
one nofile 3 'NOT_ISSUED site file differs' 0 A=1 &
one disk 3 'NOT_ISSUED local disk' 0 TOY_DISK=41943039 &
one mainfails 0 'ALL_END 1' 9 TOY_BREAK=main &
one controlfails 0 'ALL_END 1' 11 TOY_BREAK=control &
wait
cat $ROOT/good/home/thsxw/mtr_eval_118_20261212/prod_r1/diag_64k7_s07_a01/*.out | sed "s#$ROOT/good##g"
