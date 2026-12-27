cd "$(dirname "$0")"
S=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w; P=C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
"$P" -B cases_ocert2.py $S/g1 e > records/cases2_r1_e.txt 2>&1 &
"$P" -B cases_ocert2.py $S/g4 a > records/cases2_r1_a.txt 2>&1 &
"$P" -B cases_ocert2.py $S/g3 b > records/cases2_r1_b.txt 2>&1 &
wait
bash round2.sh r3 > records/round_r3.txt 2>&1
echo finished
