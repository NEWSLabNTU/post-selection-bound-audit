date -Iseconds
B=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
echo "== release for the later steps"; cat $B/RELEASE/RELEASE_P7_S07_LATER.json | head -c 6000; echo; ls -la --time-style=+%m-%dT%H:%M:%S $B/RELEASE
echo "== all waiter configs"; for f in $B/waiter_s06.json $B/waiter_s06_r2.json $B/waiter_s06_x.json $B/waiter_s06_later.json $B/waiter_s07.json $B/waiter_s07_main.json; do echo "-- $f"; cat $f; echo; done
echo "== live old waiters: last decisions and events"; for d in waiter_s06 waiter_s06_r2; do echo "-- $d"; ls -la --time-style=+%m-%dT%H:%M:%S $B/$d; for f in $B/$d/decisions.jsonl $B/$d/events.jsonl; do tail -n 3 $f | cut -c1-600; done; done
echo "== s06 later"; ls -la --time-style=+%m-%dT%H:%M:%S $B/waiter_s06_later; tail -n 5 $B/waiter_s06_later/events.jsonl | cut -c1-500
echo "== consoles of the current chain, first lines"; for f in $B/waiter_s07_later/console_0*.txt; do echo "-- $f"; head -n 12 $f | cut -c1-400; done
echo "== params 02, scene and row fields"; grep -o '"[a-z_]*\(rows\|scenes\|batch\|amplitude\|output\|noise\|draws\|segment\)[a-z_]*": [^,}]*' $B/waiter_s07_later/params_02_positive.json
echo "=== end"
