# CL999A probe 03 (read-only): the label-free loader code and the dev feature header.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
A=/home/thsxw/cl131
F=$A/cl965_apply_entry/cl449_v5_frozen
RF=$A/policy_pipeline_v1_2_cl224/supp01/code
echo '== cl449/inputs.py'; cat "$F/cl449/inputs.py"
echo '== cl449/codefiles.py'; cat "$F/cl449/codefiles.py"
echo '== cl162 digests (CL224 supp01 tree vs frozen v5 copy)'
sha256sum "$RF"/cl162/*.py "$F"/frozen/cl162v12/cl162/*.py
echo '== eval_windows.csv header and row count'
head -2 "$A/policy_pipeline_v1_0/features/eval_windows.csv"; wc -l "$A/policy_pipeline_v1_0/features/eval_windows.csv"
echo '== features dir'; ls -la "$A/policy_pipeline_v1_0/features"
