# usage: queue.sh <out> name:scenario[,scenario] ...
W="C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/review41/evidence"
PY="C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
out=$1; shift
for x in "$@"; do
  n=${x%%:*}; s=${x#*:}
  "$PY" -B -s -X utf8 $W/mut2.py $n $s > $W/out2_${n}_${s//,/_}.txt 2>&1
  { echo "== $x"; grep -E -A2 '^FAIL|^RESULT|Error' $W/out2_${n}_${s//,/_}.txt | cut -c1-260; } >> $W/$out
done
echo DONE >> $W/$out
