# read-only: how much a second host would need for seed 08's reference, ledger and later segments
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+%F %T %z'
R=/mnt/evo/thsxw/womd_eval
echo INPUTS; du -sB1 $R/wf_eval_inputs_cl1014; ls -l $R/wf_eval_inputs_cl1014
echo P6; du -sB1 $R/wf_p6_cl1020/*; find $R/wf_p6_cl1020/s06 -type f -size +1M -printf '%s %P\n'
echo P7; du -sB1 $R/wf_p7_cl1020/action_cache $R/wf_p7_cl1020/sets/input_gates $R/wf_p7_cl1020/sets/s06_*
echo ENV; E=$(tr '\0' '\n' < /proc/$(pgrep -u "$(id -u)" -f noise_r30.py | head -n 1)/cmdline | head -n 1); echo $E; D=$(dirname $(dirname $(readlink -f $E))); echo $D; du -sB1 $D
echo CODE; du -sB1 /home/thsxw/wf_p7_cl1020
echo CHAIN; tail -n 8 $R/wf_p7_cl1020/observer_s06_later_a01/readings.log | cut -c1-400
