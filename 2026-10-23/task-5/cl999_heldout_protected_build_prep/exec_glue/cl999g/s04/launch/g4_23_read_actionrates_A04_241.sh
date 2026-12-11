set -u
umask 077
# CL999G supplement 04/05, g4_23: read-only. Label-free action counts/rates (action_rates.json) of debug run A_04 and the
# B2 support/exclusion counts (no AUC value), to check the B2 "a class has zero weight" NA; run state.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
J=/home/thsxw/cl999_glue_rehearsal/join_build
R=$J/g4_03/dbg/A_04/registered
ps -o pid,etime,cmd -u thsxw | grep -v grep | grep "code_g4_04/join_entry" | cut -c1-120 || true
cat "$J/g4_03/dbg/A_04.out"
echo "== action_rates.json"; cat "$R/action_rates.json"; echo
echo "== b2 support"; grep -o '"excluded":[0-9]*\|"support":[0-9]*' "$R/b2_auc.json" | tr '\n' ' '; echo
echo "== end $(date '+%F %T %z')"
