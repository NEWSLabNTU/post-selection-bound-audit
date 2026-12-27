# Test only. Fresh host for the PC intake. round_i.sh NAME
cd "$(dirname "$0")"
S=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w; P=C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
bash ocert_one.sh $1 > records/ocert_one_$1.txt 2>&1; "$P" -B intake_walk.py $S/$1 > records/intake_$1.txt 2>&1; tail -n 3 records/intake_$1.txt | cut -c1-600; echo finished
