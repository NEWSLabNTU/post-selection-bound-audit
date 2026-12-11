# CL999A probe 02 (read-only): import roots used by apply_dev_retry.py and the staged stand-in inputs.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
A=/home/thsxw/cl131
F=$A/cl965_apply_entry/cl449_v5_frozen
R=$A/cl965_apply_entry/stage1_r2_retry
RF=$A/policy_pipeline_v1_2_cl224/supp01/code
for d in "$F/cl449" "$F/frozen/cl259" "$F/frozen/cl131" "$F/frozen/cl131/cl131" "$F/frozen/cl162v12" "$F/frozen/scorer" "$F/launch" "$RF" "$RF/cl162"; do
  echo "== ls $d"; ls -la "$d" 2>&1
done
echo '== __file__ / environ / getcwd uses in import roots'
grep -n -e '__file__' -e 'os.environ' -e 'getcwd' "$F"/cl449/*.py "$F"/frozen/cl259/*.py "$F"/frozen/cl131/cl131/*.py "$RF"/cl162/*.py 2>&1
echo '== staged inputs'
for f in binding_20261006.json receipts.json protected_receipt.json code_digests.json references.json; do echo "--- $f"; cat "$R/input/$f"; echo; done
echo '== package.json'; cat "$R/private/package.json"; echo
echo '== displacement dir'; ls -la "$R/private/displacement"
