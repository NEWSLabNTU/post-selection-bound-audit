nvidia-smi --query-gpu=index,memory.used --format=csv
# CL1103 rehearsal, first only the case that must pass.  CPU only, lowest priority, writes only its own folder.
W=/tmp3/thsxw_cl1103_rehearsal_20261213
date -Is
env -u LD_LIBRARY_PATH CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c 3 /usr/bin/python3 -I -S -B $W/exec/mig08_accept_r2_20261213/pause08/resume/tools/rehearse_after_stop_r2.py --exec $W/exec --work $W/cl1103_rehearsal_01 --only stop_then_resume 2>&1 | tail -c 12000
date -Is
echo ONE_CASE_ENDED
