set -eu
umask 077
# CL999A supplement 01 r2 checks P1 v2, P2-P5 and the field comparison after the run; writes only under /home/thsxw/cl999_glue_rehearsal/r2/checks
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
cd /home/thsxw/cl999_glue_rehearsal/r2
test -f RC
test -f checks/LOADER_CONTROLS_RC
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 CUDA_VISIBLE_DEVICES=""
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/acceptance_checks_02.py p1v2 /home/thsxw/cl999_glue_rehearsal/r2 || echo "exit $?"
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/acceptance_checks_02.py p2 /home/thsxw/cl999_glue_rehearsal/r2 || echo "exit $?"
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/acceptance_checks_02.py p3 /home/thsxw/cl999_glue_rehearsal/r2 || echo "exit $?"
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/acceptance_checks_02.py p4 /home/thsxw/cl999_glue_rehearsal/r2 || echo "exit $?"
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/acceptance_checks_02.py p5 /home/thsxw/cl999_glue_rehearsal/r2 || echo "exit $?"
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/acceptance_checks_02.py cmpneg /home/thsxw/cl999_glue_rehearsal/r2 || echo "exit $?"
echo "== field comparison: CL965 retry package vs r2"
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/compare_packages_02.py /home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/private /home/thsxw/cl999_glue_rehearsal/r2/private || echo "exit $?"
echo "== field comparison: r1 vs r2"
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B tools/compare_packages_02.py /home/thsxw/cl999_glue_rehearsal/r1/private /home/thsxw/cl999_glue_rehearsal/r2/private || echo "exit $?"
sha256sum private/seal_manifest.json private/PUBLIC.json private/driver_evidence.json private/package.json checks/loader_controls.txt
