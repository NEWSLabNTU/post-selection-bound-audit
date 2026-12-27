# Test only. Order-certificate packages on fresh hosts, at most three at a time. round6.sh TAG   (a, b, c already have hosts)
cd "$(dirname "$0")"
S=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w; P=C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
T=$1
one(){ [ -e $S/$T$1 ] || bash ocert_one.sh $T$1 $2 > records/ocert_one_$T$1.txt 2>&1; "$P" -B cases_ocert2.py $S/$T$1 $1 > records/cases2_${T}_$1.txt 2>&1; tail -n1 records/cases2_${T}_$1.txt; }
one a & one b & one c & wait
one d no08b & one e no08b & one f & wait
one g; echo finished; date -Is
