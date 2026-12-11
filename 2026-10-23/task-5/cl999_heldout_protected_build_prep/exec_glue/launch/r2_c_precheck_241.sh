set -eu
umask 077
# CL999A supplement 01 r2 pre-start checks: P8 (real mode refused at the configuration stage), stream refusal, P1 v2 on the saved r1 trace; writes only under /home/thsxw/cl999_glue_rehearsal/r2/checks
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
cd /home/thsxw/cl999_glue_rehearsal/r2
test -f STAGED_UTC
test ! -e START_UTC
command -v strace >/dev/null
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 CUDA_VISIBLE_DEVICES=""
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/acceptance_checks_02.py p8 /home/thsxw/cl999_glue_rehearsal/r2 || echo "exit $?"
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/acceptance_checks_02.py stream /home/thsxw/cl999_glue_rehearsal/r2 || echo "exit $?"
echo "== P1 v2 rerun on the saved r1 trace (reads r1 only)"
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/acceptance_checks_02.py p1v2 /home/thsxw/cl999_glue_rehearsal/r1 || echo "exit $?"
