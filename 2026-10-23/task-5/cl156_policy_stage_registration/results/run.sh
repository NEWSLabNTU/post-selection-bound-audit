cd /home/thsxw/cl131/policy_features_v0_1/code
export CUDA_VISIBLE_DEVICES= TMPDIR=/home/thsxw/cl131/policy_features_v0_1/tmp
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -W ignore -m unittest -v tests.test_policy_features < /dev/null > /home/thsxw/cl131/policy_features_v0_1/tests.log 2>&1
echo "tests_rc=$?" > /home/thsxw/cl131/policy_features_v0_1/stage.rc
grep -q "^tests_rc=0$" /home/thsxw/cl131/policy_features_v0_1/stage.rc || exit 0
/usr/bin/time -v -o /home/thsxw/cl131/policy_features_v0_1/run.time nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl131/policy_features_v0_1/code/policy_features.py --cache /home/thsxw/cl131/formal_s20261007/cache_v2 --cache-header-sha256 b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002 --split-csv /home/thsxw/cl131/policy_features_v0_1/code/inputs/development_v2_full_recordings.csv --split-sha256 8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df --out /home/thsxw/cl131/policy_features_v0_1/out < /dev/null > /home/thsxw/cl131/policy_features_v0_1/run.stdout 2> /home/thsxw/cl131/policy_features_v0_1/run.stderr
echo "run_rc=$?" >> /home/thsxw/cl131/policy_features_v0_1/stage.rc
