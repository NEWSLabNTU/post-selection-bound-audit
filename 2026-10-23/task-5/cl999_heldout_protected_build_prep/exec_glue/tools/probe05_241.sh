# CL999A probe 05 (read-only): imports inside the frozen cl2xx cores and the dev ledger/cache top level.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
F=/home/thsxw/cl131/cl965_apply_entry/cl449_v5_frozen/frozen
grep -n -E '^\s*(import|from) ' "$F"/cl259/*.py "$F"/cl131/cl131/model_adapter.py "$F"/cl131/cl131/native_rows.py
ls -la /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/inputs
