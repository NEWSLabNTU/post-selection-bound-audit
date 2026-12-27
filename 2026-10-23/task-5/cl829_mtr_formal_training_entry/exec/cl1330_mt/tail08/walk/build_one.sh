# Test only. build_one.sh NAME MODE SCENARIO
S=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w; P=C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
cd "$(dirname "$0")"
WALK_ROOT=$S/$1 WALK_PY=$P PYTHONPATH="$(pwd -W)/site" PYTHONNODEBUGRANGES=1 "$P" -B fixture.py $S/$1 $2 $3 > records/build_$1.txt 2>&1
tail -1 records/build_$1.txt
