# read only: wait up to 53 minutes for the queue of rehearsal cases
R=/home/thsxw/cl131/cl1005_multiobj/heldout
for i in $(seq 1 320); do grep -q "^ALL ENDED" $R/reh/run_all_2.log && break; sleep 10; done
date -Iseconds; grep -v "^sample\|^pid=\|^gpu0\|^last_event" $R/reh/run_all_2.log | tail -40 | cut -c1-600
for k in a b c d e; do [ -f $R/reh/$k/root/run/EVENTS.jsonl ] && { echo "-- $k"; tail -2 $R/reh/$k/root/run/EVENTS.jsonl | cut -c1-300; }; done
