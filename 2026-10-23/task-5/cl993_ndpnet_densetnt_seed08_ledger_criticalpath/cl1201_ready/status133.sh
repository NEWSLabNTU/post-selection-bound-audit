cd /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/n0_ndp08_133 || exit 1
date -Is
tmux list-sessions -F '#S' | grep cl1201_num133 || true
tail -16 job.log | cut -c1-1200
for t in two p1 p2; do if test -e "$t/timing.jsonl"; then echo "$t $(grep -c window_setup "$t/timing.jsonl")"; fi; if test -e "$t.json"; then sha256sum "$t.json"; cat "$t.json"; echo; fi; done
date -Is
