# Local stand-in test of ahead08.py in WSL (needs /proc); own new folder only.
set -u
S="$1"; W=$(mktemp -d /tmp/ahead08_test_XXXXXX); cd "$W"; echo "work $W"
for i in 1 2 3; do head -c 20000000 /dev/zero > f$i; done
sleep 300 & P=$!
run() { /usr/bin/python3 -I -S -B "$S" --files "$W/f1" "$W/f2" "$W/f3" --starts 0 100 200 --timing "$W/t.jsonl" --poll 0.3 "$@"; }
row() { echo "{\"epoch\": $1, \"batch_idx\": $2}" >> t.jsonl; }
echo "== 1 one file only: at file 1, must read file 2 and end MAX_FILES"; row 1 50; run --log "$W/a" --max-files 1 --pid $P; cat a/ahead.log
echo "== 2 follows the training, wraps to file 1 at the epoch end, STOP ends it"
( run --log "$W/b" --max-files 99 --pid $P & echo $! > b.pid; wait ) & sleep 1.5; row 1 150; printf '{"epoch": 1, "batch' >> t.jsonl; sleep 1.5; printf '_idx": 151}\n' >> t.jsonl; row 1 11028; sleep 1.5; row 2 5; sleep 1.5; touch b/STOP; sleep 1.5; cat b/ahead.log
echo "== 3 last file of the last epoch: reads nothing"; row 40 250; run --log "$W/c" --max-files 99 --pid $P; cat c/ahead.log
echo "== 4 training gone"; kill $P; wait $P 2>/dev/null; row 3 50; run --log "$W/d" --max-files 99 --pid $P; cat d/ahead.log
echo "== 5 a used log folder is refused"; run --log "$W/a" --max-files 1 --pid $$ 2>&1 | tail -1
echo TEST_END
