# Test only. ocert_one.sh NAME [no08b] : fresh small host, stopped 08, 08B sealed, old order numbers, both new packages
cd "$(dirname "$0")"
S=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w; P=C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
bash build_one.sh $1 small gpu && "$P" -B pack08b.py $S/$1 >/dev/null && [ "$2" = no08b ] || "$P" -B run08b.py $S/$1 > records/run08b_$1.txt 2>&1
WALK_ROOT=$S/$1 WALK_PY=$P PYTHONPATH="$(pwd -W)/site" PYTHONNODEBUGRANGES=1 "$P" -B pack_ocert.py $S/$1 > records/pack_ocert_$1.txt 2>&1; tail -12 records/pack_ocert_$1.txt
