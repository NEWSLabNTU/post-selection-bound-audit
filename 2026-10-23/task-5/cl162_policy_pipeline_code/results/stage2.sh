cd /home/thsxw/cl131/policy_pipeline_v1_0/code_s2
export CUDA_VISIBLE_DEVICES= TMPDIR=/home/thsxw/cl131/policy_pipeline_v1_0/tmp OMP_NUM_THREADS=6 MKL_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6
COMMON="--matched /home/thsxw/cl131/policy_pipeline_v1_0/code_s2/inputs/development_v2_matched_recordings.csv --stat-inference /home/thsxw/cl131/policy_pipeline_v1_0/code_s2/inputs/stat_inference.py --features /home/thsxw/cl131/policy_pipeline_v1_0/features --budgets 10,20,40 --threads 6 --device cpu"
run() { name=$1; shift; /usr/bin/time -v -o /home/thsxw/cl131/policy_pipeline_v1_0/logs/$name.time nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl162.run_pipeline $COMMON --out /home/thsxw/cl131/policy_pipeline_v1_0/runs/$name --timing /home/thsxw/cl131/policy_pipeline_v1_0/logs/$name.timing.json "$@" < /dev/null > /home/thsxw/cl131/policy_pipeline_v1_0/logs/$name.stdout 2> /home/thsxw/cl131/policy_pipeline_v1_0/logs/$name.stderr; echo "${name}_rc=$?" >> /home/thsxw/cl131/policy_pipeline_v1_0/stage2.rc; }
run planted_r --labels /home/thsxw/cl131/policy_pipeline_v1_0/labels/planted &
run noise_r --labels /home/thsxw/cl131/policy_pipeline_v1_0/labels/noise &
run planted_r_shuf2 --labels /home/thsxw/cl131/policy_pipeline_v1_0/labels/planted --test-shuffle-fold 2 &
wait
run noise_r_repeat --labels /home/thsxw/cl131/policy_pipeline_v1_0/labels/noise &
run planted_r_clip5 --labels /home/thsxw/cl131/policy_pipeline_v1_0/labels/planted --clip 5.0 &
run heavy_r --labels /home/thsxw/cl131/policy_pipeline_v1_0/labels/heavy &
wait
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl162.compare t6 /home/thsxw/cl131/policy_pipeline_v1_0/runs/noise_r /home/thsxw/cl131/policy_pipeline_v1_0/runs/noise_r_repeat > /home/thsxw/cl131/policy_pipeline_v1_0/logs/cmp_T6.json 2>&1
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl162.compare t4 /home/thsxw/cl131/policy_pipeline_v1_0/runs/planted_r /home/thsxw/cl131/policy_pipeline_v1_0/runs/planted_r_shuf2 2 > /home/thsxw/cl131/policy_pipeline_v1_0/logs/cmp_T4.json 2>&1
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl162.compare u /home/thsxw/cl131/policy_pipeline_v1_0/runs/noise_r > /home/thsxw/cl131/policy_pipeline_v1_0/logs/cmp_T5_noise.json 2>&1
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl162.compare u /home/thsxw/cl131/policy_pipeline_v1_0/runs/planted_r > /home/thsxw/cl131/policy_pipeline_v1_0/logs/cmp_T5_planted.json 2>&1
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl162.compare u /home/thsxw/cl131/policy_pipeline_v1_0/runs/heavy_r > /home/thsxw/cl131/policy_pipeline_v1_0/logs/cmp_heavy.json 2>&1
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl162.compare clip /home/thsxw/cl131/policy_pipeline_v1_0/runs/planted_r /home/thsxw/cl131/policy_pipeline_v1_0/runs/planted_r_clip5 > /home/thsxw/cl131/policy_pipeline_v1_0/logs/cmp_clip.json 2>&1
echo "compare_rc=$?" >> /home/thsxw/cl131/policy_pipeline_v1_0/stage2.rc
