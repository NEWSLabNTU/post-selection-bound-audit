nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
f=$(ls -t /home/thsxw/cl829_mtr_policy/blindfit_r*/unit.log | head -1); echo "== $f"
grep -E "\.\.\. |^(ok|FAIL|ERROR|skipped)|UNIT_RC|^Ran|^FAILED|^OK" $f | grep -v "ResourceWarning" | cut -c1-200
grep -n "^=====" $f | head -1 | cut -d: -f1 | { read n; [ -n "$n" ] && tail -n +$n $f | cut -c1-400 | head -150; }
