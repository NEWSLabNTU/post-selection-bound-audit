# Test only. 08B b08_r3 on fresh hosts. round5.sh TAG small|full
cd "$(dirname "$0")"
S=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w; P=C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
T=$1
scen(){ bash build_one.sh $1 $2 $3; "$P" -B pack08b.py $S/$1 >/dev/null; "$P" -B run08b.py $S/$1 > records/run08b_$1.txt 2>&1; }
if [ "$2" = small ];then
 for i in 0 1 2 3 4 5; do ( bash build_one.sh ${T}n$i small gpu; "$P" -B pack08b.py $S/${T}n$i >/dev/null; "$P" -B cases08b.py $S/${T}n$i $i 6 > records/cases08b_${T}_$i.txt 2>&1 ) & done
 for x in gpu ram driver diag stage produce clean; do scen ${T}s_$x small $x & done
 wait; tail -qn1 records/cases08b_${T}_[0-5].txt records/run08b_${T}s_*.txt
else
 scen ${T}fok full gpu & scen ${T}fclean full clean & scen ${T}fdiag full diag &
 ( bash build_one.sh ${T}fcase full gpu; "$P" -B pack08b.py $S/${T}fcase >/dev/null; "$P" -B cases08b.py $S/${T}fcase 1 2 2,3,22,39,53,55,56 > records/cases08b_${T}_full.txt 2>&1 ) &
 wait
 "$P" -B compare_clean.py $S/${T}fclean $S/${T}fok > records/compare_${T}_full.txt 2>&1
 tail -qn1 records/cases08b_${T}_full.txt records/run08b_${T}f*.txt; cut -c1-60 records/compare_${T}_full.txt
fi
echo finished
