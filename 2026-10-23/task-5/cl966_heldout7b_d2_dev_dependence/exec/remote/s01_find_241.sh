# CL966 step 1 on 241: read-only. No writes, no signals, nothing left running.
# Lists names/sizes under the two READ paths of the dispatch access block only; never enters policy_real_cl231/unlock.
nvidia-smi
free -g
date '+%F %T %z'
R=/home/thsxw/cl131/policy_real_cl231/runs
C=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
echo "== listing $R (time limit 60 s: basis = CL231 report section 6 counts ~100 fetched files in this tree; a name listing of that size is expected well under 60 s, and hitting the limit is itself reported, not retried)"
timeout 60 find "$R" -maxdepth 6 -printf '%y %10s %TY-%Tm-%Td %TH:%TM %p\n' | sort -k5
echo "== non-csv/json/jsonl files under $R"
timeout 60 find "$R" -type f ! -name '*.csv' ! -name '*.json' ! -name '*.jsonl' -printf '%s %p\n' | sort -k2
echo "== listing $C (maxdepth 3)"
timeout 60 find "$C" -maxdepth 3 -printf '%y %10s %p\n' | sort -k3
echo "== cl966 target dir exists?"
test -e /home/thsxw/cl131/cl966_d2 && echo "cl966_d2 EXISTS" || echo "cl966_d2 absent"
date '+%F %T %z'
