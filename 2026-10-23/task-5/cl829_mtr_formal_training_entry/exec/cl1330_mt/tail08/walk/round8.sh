# Test only. One thing at a time: the sharing case three times, then the PC route with tickets.py on a fresh host.
cd "$(dirname "$0")"
S=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w; P=C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
for i in 1 2 3; do "$P" -B cases_ocert2.py $S/o1g g "one place left" > records/cases2_o1_g_again$i.txt 2>&1; cut -c1-330 records/cases2_o1_g_again$i.txt; done
bash ocert_one.sh i5 no08b > records/ocert_one_i5.txt 2>&1; "$P" -B intake_walk3.py $S/i5 > records/intake3_i5.txt 2>&1; cut -c1-260 records/intake3_i5.txt; date -Is; echo finished
