nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# read only, except one check of the CPU rows written under tests/t01
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; echo "NOW $(date -Is)"; tail -3 $J/tests/t01.log; ls $J/tests/t01/*.log | while read f; do echo "$f $(tail -1 $f | cut -c1-200)"; done; tail -12 $J/tests/t02/test_runner.txt; grep -v "^EXTRACTED" $J/s0/extract.log; ls $J/s0
CUDA_VISIBLE_DEVICES= $A/venv/bin/python -B $J/code/runner.py $J/code/config_N1.json check
tail -2 $J/trial/trial.log | cut -c1-300; tail -1 /mnt/disk1/thsxw/cl1167_ndpnet_repeat243/job.log | cut -c1-120
