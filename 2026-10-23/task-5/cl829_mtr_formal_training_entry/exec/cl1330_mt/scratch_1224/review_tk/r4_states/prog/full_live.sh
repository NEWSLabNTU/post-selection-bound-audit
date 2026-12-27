. "$1/prog/env.sh"; cd "$1"
for v in V W A3; do [ $v = A3 ] && S=small || S=full; $PY prog/work_live.py $v plan_live_$S/base.jsonl live/base_$v.jsonl world/live_$v < /dev/null || exit 1; done
$PY prog/work_live.py A3 plan_live_small/two.jsonl live/two_A3.jsonl world/live_two_A3 < /dev/null || exit 1
$PY prog/work_live.py W plan_live_full/two.jsonl live/two_W.jsonl world/live_two_W < /dev/null || exit 1
echo ALL DONE
