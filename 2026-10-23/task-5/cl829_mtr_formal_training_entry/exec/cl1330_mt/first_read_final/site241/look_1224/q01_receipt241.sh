nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null
# Reads only. One named file of the Wayformer first read: is it there, and is its number of windows 5858. No other field is printed, no folder is listed.
Q=${1:-/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/qualification.json}
date '+%F %T'
echo "named: $Q"
if kind=$(stat -c '%F' "$Q" 2>&1); then
  echo "there: yes, $kind (expected: regular file); reached by its own name: $([ "$(readlink -f "$Q")" = "$Q" ] && echo yes || echo no)"
  n=$(grep -o '"counts":\[[0-9]*,[0-9]*,[0-9]*\]' "$Q" | sed 's/^.*,\([0-9]*\)\]$/\1/')
  echo "windows: '$n' (expected: '5858') -> $([ "$n" = 5858 ] && echo SAME || echo DIFFERENT)"
else
  echo "there: no -> $kind"
fi
