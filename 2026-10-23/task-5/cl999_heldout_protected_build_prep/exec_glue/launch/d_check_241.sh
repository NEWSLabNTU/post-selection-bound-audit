set -eu
umask 077
# CL999A checks P1-P5 and the field comparison (writes only under /home/thsxw/cl999_glue_rehearsal/r1/checks)
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
cd /home/thsxw/cl999_glue_rehearsal/r1
test -f RC
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 CUDA_VISIBLE_DEVICES=""
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/acceptance_checks.py p1 /home/thsxw/cl999_glue_rehearsal/r1 || echo "exit $?"
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/acceptance_checks.py p2 /home/thsxw/cl999_glue_rehearsal/r1 || echo "exit $?"
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/acceptance_checks.py p3 /home/thsxw/cl999_glue_rehearsal/r1 || echo "exit $?"
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/acceptance_checks.py p4 /home/thsxw/cl999_glue_rehearsal/r1 || echo "exit $?"
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/acceptance_checks.py p5 /home/thsxw/cl999_glue_rehearsal/r1 || echo "exit $?"
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/compare_packages.py /home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/private /home/thsxw/cl999_glue_rehearsal/r1/private || echo "exit $?"
sha256sum private/seal_manifest.json private/PUBLIC.json private/driver_evidence.json private/package.json
