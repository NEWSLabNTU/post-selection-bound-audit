# CL966 step 1, read-only confirmation on 241 of how the CL231 code wrote report_P7.json.
# Reads only files under the READ path /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code. No writes, no signals.
nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv
date '+%F %T %z'
C=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/cl162
sha256sum "$C/report.py" "$C/run_pipeline.py" "$C/core.py"
echo "== run_pipeline.py: lines with strip_private / theta / json.dump"
grep -n "strip_private\|'theta\|theta1\|json.dump" "$C/run_pipeline.py"
echo "== report.py: strip_private body and _days lines"
grep -n "def strip_private\|startswith('_')\|'_days'" "$C/report.py"
echo "== core.py: lines reading the label arrays inside components/window_values"
grep -n "lab\['D'\]\|lab\['Gdel'\]" "$C/core.py"
date '+%F %T %z'
