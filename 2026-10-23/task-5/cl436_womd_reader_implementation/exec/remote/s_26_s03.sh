O=/home/thsxw/cl436_womd_reader/harness_21
for c in small_gate_support tiny_final_set; do echo "== $c: STOP=$(tr -d '\n ' < $O/$c/run/run/STOP.json 2>/dev/null) joint=$(ls $O/$c/run/joint 2>/dev/null | tr '\n' ' ')"; done
tr -d '\n ' < $O/tiny_final_set/run/run/STATUS.json 2>/dev/null | cut -c1-600; echo
grep -o '"n": [0-9]*' $O/tiny_final_set/run/seed/20261006/FINAL_IDS.json 2>/dev/null | head -2
ls $O/rehearsal_real 2>/dev/null | tr '\n' ' '
