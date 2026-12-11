# CL999A probe 04 (read-only): import statements and __file__ use in the frozen modules the entry imports.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
F=/home/thsxw/cl131/cl965_apply_entry/cl449_v5_frozen
echo '== common.py 150-175'; sed -n 150,175p "$F/frozen/cl131/cl131/common.py"
echo '== import lines'
grep -n -E '^\s*(import|from) ' "$F/frozen/cl162v12/cl162/core.py" "$F/frozen/cl162v12/cl162/features_v1.py" \
  "$F/frozen/cl131/cl131/__init__.py" "$F/frozen/cl131/cl131/common.py" "$F/frozen/cl131/cl131/cache_build.py" \
  "$F/frozen/cl131/cl131/ledger.py" "$F/frozen/cl131/cl131/semantics.py" \
  "$F/frozen/cl259/cl259_core.py" "$F/frozen/cl259/cl240_core.py" "$F/frozen/cl259/cl244_core.py" "$F/cl449/inputs.py"
echo '== sys.path manipulation'; grep -n 'sys.path' "$F"/cl449/inputs.py "$F"/frozen/cl259/*.py "$F"/frozen/cl131/cl131/*.py "$F"/frozen/cl162v12/cl162/*.py
