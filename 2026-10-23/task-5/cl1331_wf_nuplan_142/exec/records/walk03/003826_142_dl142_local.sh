nvidia-smi -L >/dev/null
size() { find "$1" -type f -printf '%s\n' 2>/dev/null | awk '{s+=$1;n++} END{printf "%d files %.0f bytes",n,s}'; }
export -f size
date '+NOW %F %T'
for d in /tmp3/thsxw_wf/wf1206_walk_*; do echo "ROOT $d $(size $d) links=$(find $d -type l | wc -l) | $(ls -A $d | tr '\n' ' ' | cut -c1-1200)"; done
F=/tmp3/thsxw_wf/wf1206
for s in s20261006 s20261007 s20261008 cache; do echo "KEEP $F/$s $(size $F/$s)"; done; ls -l $F/*.done.json | cut -c1-150
A=/tmp3/thsxw_wf/cl788; echo "KEEP $A/full01_20261130_s05/full/receive $(size $A/full01_20261130_s05/full/receive)"
for s in 20261006 20261007 20261008; do echo "KEEP $A/full02_20261130_r6/seed_$s/formal $(size $A/full02_20261130_r6/seed_$s/formal)"; done
for d in /tmp3/thsxw_wf/wf1206_walk_0*; do echo "FAILED $(ls -d $d/failed_* 2>/dev/null | tr '\n' ' ')"; done
find /tmp3/thsxw_wf/wf1206 /tmp3/thsxw_wf/wf1206_walk_03 -type l | head -n 5; echo LINKS READ
grep -lE 'wf1206_walk_0[12]' $F/*.json $F/service/*.json /tmp3/thsxw_wf/wf1206_walk_03/*.json 2>/dev/null; echo REFS READ
