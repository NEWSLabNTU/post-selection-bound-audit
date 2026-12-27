nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv
R=/tmp3/thsxw_mtr_formal
date -Is
ls $R/mig08_accept_rehearsal $R/mtr0708_chain_rehearsal 2>&1 | head -40
tail -n 2 $R/mig08_accept_rehearsal/none/accept.log 2>&1 | cut -c1-300
ps -u thsxw -o pid,etimes,cmd | grep -E "parse_142|rehearse_chain|accept_mig08|compare_acceptance" | grep -v grep | cut -c1-200
