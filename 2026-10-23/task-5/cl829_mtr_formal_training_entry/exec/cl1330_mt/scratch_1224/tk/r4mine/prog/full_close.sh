. "$1/prog/env.sh"; cd "$1"
for v in V W; do $PY prog/work_close.py $v plan_full/base.jsonl full/base_$v.jsonl world/full_base_$v || exit 1; done
$PY prog/work_close.py W plan_full/two.jsonl full/two_W.jsonl world/full_two_W || exit 1
for x in base two; do $PY prog/work_close.py A3 plan_s2/$x.jsonl full/s2_${x}_A3.jsonl world/full_s2_${x}_A3 || exit 1; done
echo ALL DONE
