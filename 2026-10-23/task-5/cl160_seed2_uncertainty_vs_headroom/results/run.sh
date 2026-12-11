cd /home/thsxw/cl131/cl160_uncertainty
export CUDA_VISIBLE_DEVICES= PYTHONPATH=/home/thsxw/cl131/formal_s20261007/code TMPDIR=/home/thsxw/cl131/cl160_uncertainty/tmp
nice -n 19 env CL160_TOOLS=/home/thsxw/cl131/formal_s20261007/code CL160_SCORER=/home/thsxw/cl131/cl151_scoring/cl100_f3_scorer /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -W ignore -m unittest -v tests.test_cl160_uncert < /dev/null > /home/thsxw/cl131/cl160_uncertainty/tests.log 2>&1
echo "tests_rc=$?" > /home/thsxw/cl131/cl160_uncertainty/stage.rc
grep -q "^tests_rc=0$" /home/thsxw/cl131/cl160_uncertainty/stage.rc || exit 0
/usr/bin/time -v -o /home/thsxw/cl131/cl160_uncertainty/run.time nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl131/cl160_uncertainty/cl160_uncert.py --ledger /home/thsxw/cl131/formal_s20261007/ledger --cache /home/thsxw/cl131/formal_s20261007/cache_v2 --actions /home/thsxw/cl131/cl151_scoring/out/actions.csv --cl152-windows /home/thsxw/cl131/cl152_desc/out/window_quantities.csv --scorer-dir /home/thsxw/cl131/cl151_scoring/cl100_f3_scorer --out /home/thsxw/cl131/cl160_uncertainty/out < /dev/null > /home/thsxw/cl131/cl160_uncertainty/run.stdout 2> /home/thsxw/cl131/cl160_uncertainty/run.stderr
echo "run_rc=$?" >> /home/thsxw/cl131/cl160_uncertainty/stage.rc
