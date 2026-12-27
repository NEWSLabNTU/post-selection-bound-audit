# Test only. After round6: the PC entry points on a fresh host, then the full-size 08B, two hosts at a time.
cd "$(dirname "$0")"
S=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w; P=C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
for i in $(seq 1 60); do grep -q "^finished" records/round6_o1.txt && break; sleep 5; done; tail -n2 records/round6_o1.txt
bash ocert_one.sh i4 no08b > records/ocert_one_i4.txt 2>&1; "$P" -B intake_walk2.py $S/i4 > records/intake2_i4.txt 2>&1; tail -n1 records/intake2_i4.txt; date -Is
full(){ bash build_one.sh $1 full $2; "$P" -B pack08b.py $S/$1 >/dev/null; "$P" -B run08b.py $S/$1 > records/run08b_$1.txt 2>&1; tail -n1 records/run08b_$1.txt; }
full pfok gpu & full pfclean clean & wait
"$P" -B compare_clean.py $S/pfclean $S/pfok > records/compare_p_full.txt 2>&1; cut -c1-60 records/compare_p_full.txt; date -Is
full pfdiag diag &
( bash build_one.sh pfcase full gpu; "$P" -B pack08b.py $S/pfcase >/dev/null; "$P" -B cases08b.py $S/pfcase 1 2 2,3,22,39,53,55,56 > records/cases08b_p_full.txt 2>&1; tail -n1 records/cases08b_p_full.txt ) & wait
date -Is; echo finished
