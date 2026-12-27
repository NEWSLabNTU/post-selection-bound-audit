nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: digests of the two windows on the processor (subset_test_04)
cat /home/thsxw/dense_checks118_20261214/subset_test_04/work/TRIAL.json; echo; sha256sum /home/thsxw/dense_checks118_20261214/subset_test_04/work/TRIAL.json; tail -3 /home/thsxw/dense_main118_20261214/job.log | cut -c1-160; tail -2 /home/thsxw/dense_checks118_20261214/round03/job.log | cut -c1-200; date -Is
