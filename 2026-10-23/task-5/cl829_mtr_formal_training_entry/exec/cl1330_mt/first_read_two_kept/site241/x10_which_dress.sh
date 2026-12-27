nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
B=/mnt/evo/thsxw
for b in b06 b07 b08 b09 b10 b11 b12; do d=$B/cl1341_first_read_$b
  echo "$b | other programs than delivered: $(diff -rq $d/code /home/thsxw/mtr_womd_first_read_4/code 2>&1 | grep -v pycache | sed 's/^Files .*code\/\([^ ]*\) and.*/\1/' | tr '\n' ' ')"
  ls -d $d/probe/dress*/read_*/root/admin/JOINT_step_*.json 2>/dev/null
  for f in $d/probe/dress*/set/index/*.json; do [ -f "$f" ] && cmp -s "$f" "$B/cl1344_60_b14/probe/dress/set/index/$(basename "$f")" && echo "same data: $f"; done
done
