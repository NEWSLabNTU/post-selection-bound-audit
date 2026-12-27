# Test only. Fresh hosts, all refusal cases, full-size comparison.
cd "$(dirname "$0")"
S=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w; P=C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
T=$1
for i in 0 1 2 3 4 5; do ( bash build_one.sh ${T}n$i small gpu; "$P" -B pack08b.py $S/${T}n$i >/dev/null; "$P" -B cases08b.py $S/${T}n$i $i 6 > records/cases08b_${T}_$i.txt 2>&1 ) & done
( bash build_one.sh ${T}diag small diag; "$P" -B pack08b.py $S/${T}diag >/dev/null; "$P" -B run08b.py $S/${T}diag > records/run08b_${T}diag.txt 2>&1 ) &
wait
( bash build_one.sh ${T}fdiag full diag; "$P" -B pack08b.py $S/${T}fdiag >/dev/null; "$P" -B run08b.py $S/${T}fdiag > records/run08b_${T}fdiag.txt 2>&1 ) &
( bash build_one.sh ${T}fclean full clean ) &
( bash build_one.sh ${T}fcase full gpu; "$P" -B pack08b.py $S/${T}fcase >/dev/null; "$P" -B cases08b.py $S/${T}fcase 0 1 0,2,3,22,39 > records/cases08b_${T}_full.txt 2>&1 ) &
( bash build_one.sh ${T}fok full gpu; "$P" -B pack08b.py $S/${T}fok >/dev/null; "$P" -B run08b.py $S/${T}fok > records/run08b_${T}fok.txt 2>&1 ) &
wait
"$P" -B compare_clean.py $S/${T}fclean $S/${T}fok > records/compare_${T}_full.txt 2>&1
echo finished
