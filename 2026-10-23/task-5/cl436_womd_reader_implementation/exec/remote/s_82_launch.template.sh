nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader | head -2
R=/home/thsxw/cl436_womd_reader; D=$R/dev___TAG__; O=$R/harness___TAG__; P=$R/preaccess___TAG__; S=$R/s04smoke___TAG__
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
for d in $D $O $P $S; do test -e $d && { echo "STOP: $d exists"; exit 3; }; done
mkdir -p $D $R/tmp
echo "__B64__" | base64 -d > $D/code.tar
got=$(sha256sum $D/code.tar | cut -c1-64); [ "$got" = "__TARSHA__" ] || { echo "STOP: tar"; exit 4; }
cd $D && tar -xmf code.tar
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D:$D/cl298:$D/frozen:$V12
# quick gate: the supplement-04 wave checks on a fresh stand-in package; the long runs start only if all pass
nice -n 19 ionice -c2 -n7 $PY -B -c "
import json, sys
from standin import harness_s04 as S4
from standin import harness_supp as HS
chk = S4.wave_checks(sys.argv[1])
rr, rev = HS.real_receipts_check()
chk.update({'real_' + k: v for k, v in rr.items()})
chk.update(HS.real_wave2_proposed_check(sys.argv[1]))
bad = sorted(k for k, v in chk.items() if v is not True)
print(json.dumps({'n': len(chk), 'failed': bad}))
sys.exit(1 if bad else 0)
" $S 2>&1 | tail -c 4000
rc=${PIPESTATUS[0]}
[ "$rc" = "0" ] || { echo "STOP: s04 quick gate rc=$rc"; exit 5; }
{ declare -p R D O P PY V12 | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D:$D/cl298:$D/frozen:$V12
cd $D
date -Ins > $O.started
/usr/bin/time -v -o $O.time nice -n 19 ionice -c2 -n7 $PY -B -m standin.harness --root $O --code $D < /dev/null > $O.out 2> $O.err; echo $? > $O.rc
date -Ins > $O.done
RUN
} > $D/harness.sh
{ declare -p R D O P PY V12 | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D:$D/cl298:$D/frozen:$V12
cd $D
date -Ins > $P.started
/usr/bin/time -v -o $P.time nice -n 19 ionice -c2 -n7 $PY -B -m standin.real_preaccess $P 20261006,20261007 < /dev/null > $P.out 2> $P.err; echo $? > $P.rc
date -Ins > $P.done
RUN
} > $D/preaccess.sh
nohup setsid bash $D/harness.sh > $D/harness.log 2>&1 < /dev/null &
nohup setsid bash $D/preaccess.sh > $D/preaccess.log 2>&1 < /dev/null &
sleep 2; echo launched harness and preaccess
