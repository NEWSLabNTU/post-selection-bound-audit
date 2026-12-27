nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=/home/thsxw/cl829_mtr_scoring/site_20261225
tail -n 1 $W/copy.log; tail -n 3 $W/index_all.log; tail -n 14 $W/small_s06_b.log | cut -c1-260; tail -n 3 $W/full_s06.log; tail -n 2 $W/full_s07.log
sha256sum /home/thsxw/cl829_mtr_apply/run_04/pack/code/SHA256SUMS /home/thsxw/cl829_mtr_label_join/run_01/pack/code/SHA256SUMS /home/thsxw/cl829_mtr_policy/blindfit_r3/code/SHA256SUMS.txt
echo C07_END
