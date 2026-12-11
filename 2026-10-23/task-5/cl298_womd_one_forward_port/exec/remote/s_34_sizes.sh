S=/home/thsxw/cl131/cl298_womd_port/v2stub
date -Ins
cd $S && find . -type f -printf '%s\t%p\n' | sort -k2 | awk -F'\t' '{s+=$1; print} END {print "total", s}' | grep -v -E '/phase1_s[0-9]+/' 
du -sh $S/phase1_s*
