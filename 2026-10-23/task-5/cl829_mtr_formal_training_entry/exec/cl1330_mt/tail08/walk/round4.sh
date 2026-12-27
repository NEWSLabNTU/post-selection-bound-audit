# Test only. The third package revision: fresh hosts, all seven groups. round4.sh TAG
cd "$(dirname "$0")"
S=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w; P=C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
T=$1
one(){ bash ocert_one.sh $T$1 $2 > records/ocert_one_$T$1.txt 2>&1; "$P" -B cases_ocert2.py $S/$T$1 $1 > records/cases2_${T}_$1.txt 2>&1; }
one d no08b & one e no08b & one g & one f & one a & one b & one c &
wait; tail -qn1 records/cases2_${T}_[a-g].txt; echo finished
