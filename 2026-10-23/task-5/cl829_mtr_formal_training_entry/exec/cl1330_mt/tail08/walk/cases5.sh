# Test only. cases5.sh TAG PART... : 08B cases on one fresh small host per part, three hosts at a time (more exhausted this PC's memory at 18:41)
cd "$(dirname "$0")"
S=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w; P=C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
T=$1; shift
for i in "$@"; do ( bash build_one.sh ${T}n$i small gpu; "$P" -B pack08b.py $S/${T}n$i >/dev/null; "$P" -B cases08b.py $S/${T}n$i $i 6 > records/cases08b_${T}_$i.txt 2>&1; tail -n1 records/cases08b_${T}_$i.txt ) & done; wait
