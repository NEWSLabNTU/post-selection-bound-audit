nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader | head -2
R=/home/thsxw/cl436_womd_reader; D=$R/dev_29; S=$R/s07
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
got=$(sha256sum $D/code.tar | cut -c1-64); [ "$got" = "c38b1237faa42c33ffea3220a83e316cbb785588707a8532c385d0704d5413bc" ] || { echo "STOP: dev29 tar"; exit 4; }
[ "$(sha256sum $S/run_s07.py | cut -c1-64)" = "9f49e7e18d0e66b10e3586c9d983d0434cf6615674df2bdc7da1573947f8f6df" ] && [ "$(sha256sum $S/CONFIG_WAVE1_AFTER.json | cut -c1-64)" = "d365e7c7a990aa9065e4262906cdc21a49b4b9d3e7d6ac2b8d6e6684283df8ab" ] || { echo "STOP: files"; exit 4; }
for d in $S/pre_20261007 $S/run2.sh $S/run_20261007.started; do test -e $d && { echo "STOP: $d exists"; exit 3; }; done
{ declare -p R D S PY V12 | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D:$D/cl298:$D/frozen:$V12
cd $D
date -Ins > $S/started
# the stale dev29 watcher run (old paths) must have finished: never two full reads at once beside CL308's K
for i in $(seq 1 300); do [ -f $R/preaccess07_29.rc ] && break; sleep 60; done
date -Ins > $S/stale_done; cat $R/preaccess07_29.rc > $S/stale_rc 2>/dev/null
s=20261007
date -Ins > $S/run_$s.started
/usr/bin/time -v -o $S/run_$s.time nice -n 19 ionice -c2 -n7 $PY -B $S/run_s07.py $S/CONFIG_WAVE1_AFTER.json $S/pre_$s $s < /dev/null > $S/run_$s.out 2> $S/run_$s.err; echo $? > $S/run_$s.rc
date -Ins > $S/run_$s.done
RUN
} > $S/run2.sh
nohup setsid bash $S/run2.sh > $S/run2.log 2>&1 < /dev/null &
sleep 5; echo launched; ls $S | tr '\n' ' '; echo; cat $S/run2.log
