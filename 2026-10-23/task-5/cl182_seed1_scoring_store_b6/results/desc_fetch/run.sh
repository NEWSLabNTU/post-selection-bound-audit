cd /home/thsxw/cl131/formal_s20261006/cl182
export CUDA_VISIBLE_DEVICES= PYTHONPATH=/home/thsxw/cl131/formal_s20261007/code TMPDIR=/home/thsxw/cl131/formal_s20261006/cl182/tmp
nice -n 19 env CL152_TOOLS=/home/thsxw/cl131/formal_s20261007/code CL152_SCORER=/home/thsxw/cl131/formal_s20261006/cl182/cl100_f3_scorer CL152_STAT_INFERENCE=/home/thsxw/cl131/formal_s20261006/cl182/stat_inference.py /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -W ignore -m unittest -v tests.test_cl152_desc < /dev/null > /home/thsxw/cl131/formal_s20261006/cl182/tests.log 2>&1
echo "cl152_tests_rc=$?" > /home/thsxw/cl131/formal_s20261006/cl182/stage.rc
grep -q "^cl152_tests_rc=0$" /home/thsxw/cl131/formal_s20261006/cl182/stage.rc || exit 0
cd /home/thsxw/cl131/formal_s20261006/cl182/scoring
echo "scoring_start=$(date -Iseconds)" >> /home/thsxw/cl131/formal_s20261006/cl182/stage.rc
/usr/bin/time -v -o /home/thsxw/cl131/formal_s20261006/cl182/scoring/scoring.time nice -n 19 env CUDA_VISIBLE_DEVICES= PYTHONPATH=/home/thsxw/cl131/formal_s20261007/code /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl131.scoring --ledger /home/thsxw/cl131/formal_s20261006/ledger --cache /home/thsxw/cl131/formal_s20261007/cache_v2 --h5 /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5 --scorer-dir /home/thsxw/cl131/formal_s20261006/cl182/cl100_f3_scorer --out /home/thsxw/cl131/formal_s20261006/cl182/scoring/out --dev-unlock-json /home/thsxw/cl131/formal_s20261006/cl182/unlock_scoring.json < /dev/null > /home/thsxw/cl131/formal_s20261006/cl182/scoring/scoring.stdout 2> /home/thsxw/cl131/formal_s20261006/cl182/scoring/scoring.stderr
echo "rc=$?" > /home/thsxw/cl131/formal_s20261006/cl182/scoring/scoring.rc
echo "scoring_end=$(date -Iseconds)" >> /home/thsxw/cl131/formal_s20261006/cl182/stage.rc
