nvidia-smi -L >/dev/null
size() { find "$1" -type f -printf '%s\n' 2>/dev/null | awk '{s+=$1;n++} END{printf "%d files %.0f bytes",n,s}'; }
export -f size
date '+NOW %F %T'
for d in /home/thsxw/wf_nuplan_7b_walk_*; do echo "ROOT $d $(size $d) | failed: $(ls -d $d/failed_* 2>/dev/null | tr '\n' ' ')"; done
F=/home/thsxw/wf_nuplan_7b_241_a01
for s in s20261006 s20261007 s20261008 cache; do echo "KEEP $F/$s $(timeout 100 bash -c "size $F/$s")"; done; ls -l $F/*.done.json | cut -c1-150
grep -lE 'wf_nuplan_7b_walk_0' $F/*.json $F/service/*.json 2>/dev/null; echo REFS READ; date '+NOW %F %T'
