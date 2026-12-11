cd /home/thsxw/cl131/cl172_additivity/run
export CUDA_VISIBLE_DEVICES= TMPDIR=/home/thsxw/cl131/cl172_additivity/run/tmp OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONHASHSEED=0
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -W ignore -m unittest -v tests.test_cl172_sampler tests.test_cl172_analysis < /dev/null > /home/thsxw/cl131/cl172_additivity/run/tests.log 2>&1
echo "tests_rc=$?" > /home/thsxw/cl131/cl172_additivity/run/stage.rc
grep -q "^tests_rc=0$" /home/thsxw/cl131/cl172_additivity/run/stage.rc || exit 0
for S in s2 s3; do
  [ $S = s2 ] && W=/home/thsxw/cl131/cl152_desc/out/window_quantities.csv || W=/home/thsxw/cl131/formal_s20261008/cl167/desc/out/window_quantities.csv
  for R in r1 r2; do
    ( /usr/bin/time -v -o /home/thsxw/cl131/cl172_additivity/run/${S}_${R}.time nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl131/cl172_additivity/run/cl172_run.py --store /home/thsxw/cl131/cl169_posthoc_s3/store/store_$S.npz --windows $W --seed $S --out /home/thsxw/cl131/cl172_additivity/run/${S}_${R} < /dev/null > /home/thsxw/cl131/cl172_additivity/run/${S}_${R}.stdout 2> /home/thsxw/cl131/cl172_additivity/run/${S}_${R}.stderr; echo "${S}_${R}_rc=$?" >> /home/thsxw/cl131/cl172_additivity/run/stage.rc ) &
  done
  wait
  ( cd /home/thsxw/cl131/cl172_additivity/run/${S}_r1 && sha256sum * ) > /home/thsxw/cl131/cl172_additivity/run/${S}_r1.sha256
  ( cd /home/thsxw/cl131/cl172_additivity/run/${S}_r2 && sha256sum * ) > /home/thsxw/cl131/cl172_additivity/run/${S}_r2.sha256
  if cmp -s /home/thsxw/cl131/cl172_additivity/run/${S}_r1.sha256 /home/thsxw/cl131/cl172_additivity/run/${S}_r2.sha256; then echo "${S}_identical=1" >> /home/thsxw/cl131/cl172_additivity/run/stage.rc; else echo "${S}_identical=0" >> /home/thsxw/cl131/cl172_additivity/run/stage.rc; fi
  grep -q "^${S}_r1_rc=0$" /home/thsxw/cl131/cl172_additivity/run/stage.rc && grep -q "^${S}_r2_rc=0$" /home/thsxw/cl131/cl172_additivity/run/stage.rc && grep -q "^${S}_identical=1$" /home/thsxw/cl131/cl172_additivity/run/stage.rc || { echo "stopped_after=$S" >> /home/thsxw/cl131/cl172_additivity/run/stage.rc; exit 0; }
done
echo "all_done=1" >> /home/thsxw/cl131/cl172_additivity/run/stage.rc
