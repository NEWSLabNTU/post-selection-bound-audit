nvidia-smi --query-gpu=index,memory.used --format=csv
# CL1103 rehearsal, every case, and the stop-then-resume comparison with this machine's own Lightning.  CPU only, lowest priority, own folder only.
set -eu
W=/tmp3/thsxw_cl1103_rehearsal_20261213
M=$W/exec/mig08_accept_r2_20261213
A=$W/exec/mtr0708_autoresume_20261212
date -Is
test ! -e $W/cl1103_rehearsal_02
test ! -e $W/cpu_2_6_6
CUDA_VISIBLE_DEVICES= setsid nohup nice -n 19 ionice -c 3 /usr/bin/python3 -I -S -B $M/pause08/resume/tools/rehearse_after_stop_r2.py --exec $W/exec --work $W/cl1103_rehearsal_02 > $W/rehearsal_02.txt 2>&1 < /dev/null &
CUDA_VISIBLE_DEVICES= PYTHONIOENCODING=utf-8 setsid nohup nice -n 19 ionice -c 3 /home/thsxw/cl464/venv310/bin/python -B $M/pause08/resume/tools/test_stop_resume_cpu_r4.py $W/cpu_2_6_6 \
  --first-entry $A/entry_bound_142 --resume-entry $A/entry_resume --compare $M/package/acceptance/tools/compare_acceptance.py > $W/cpu_2_6_6.txt 2>&1 < /dev/null &
sleep 100
tail -n 5 $W/rehearsal_02.txt $W/cpu_2_6_6.txt | cut -c1-600
date -Is
echo STARTED_BOTH
