# usage: f9_multi.sh N q1 q2 q3 q4  (helper of f9_adapt; runs lit.py searches in parallel, openalex)
N=$1; shift; i=0
for q in "$@"; do i=$((i+1)); timeout 90 python -I tools/lit.py search --who f9_adapt --scope 3 --channels ${CH:-openalex} --n $N --q "$q" ${EX:-} > records/f9_m$i.tmp 2>&1 & done; wait
j=0; while [ $j -lt $i ]; do j=$((j+1)); eval echo "\"##Q: \${$j}\""; grep -v '^ *oa:' records/f9_m$j.tmp | cut -c1-230; done
