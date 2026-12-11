# CL471 supplement 06: read-only facts that decide disputed review findings (nothing is signalled, nothing is written).
nvidia-smi -L > /dev/null
echo "nvidia_smi_L_exit $?"
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader,nounits > /dev/null
echo "nvidia_smi_query_exit $?"
date -Iseconds
P=/home/thsxw/cl464/venv310/bin/python
L=/home/thsxw/cl464/venv310/lib/python3.10/site-packages
echo "start_method $(nice -n 19 $P -B -c 'import multiprocessing, torch; print(multiprocessing.get_start_method())')"
echo "### where SIGTERMException is raised"
grep -n "raise SIGTERMException" -B2 $L/pytorch_lightning/loops/fit_loop.py $L/pytorch_lightning/loops/training_epoch_loop.py
echo "### start method overrides"
grep -rnE "set_start_method|multiprocessing_context" /home/thsxw/wf_train/entry /home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj --include='*.py'
echo "(end of overrides)"
echo "### frozen acceptance files"
ls /home/thsxw/wf_train/frozen | grep '^acceptance_'
echo "### directories above the log directory"
stat -c '%a %U %G %n' /tmp3 /tmp3/thsxw_wf
echo "### repack"
ls /tmp3/thsxw_wf/repack/markers
echo "formal_logs: $(test -e /tmp3/thsxw_wf/formal_logs && echo present || echo absent)"
