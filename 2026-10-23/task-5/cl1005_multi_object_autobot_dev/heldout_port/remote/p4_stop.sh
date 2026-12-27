# ends only my own rehearsal processes: the queue session and the label process of case d (synthetic labels, before any opening)
R=/home/thsxw/cl131/cl1005_multiobj/heldout/reh; date -Iseconds
tmux kill-session -t =ho_reh_queue2 && echo queue ended
P=$(cat $R/d_launch/2*/PID); C=$(tr '\0' ' ' < /proc/$P/cmdline 2>/dev/null); echo "pid $P [$C]"
case "$C" in "python -B ho_label.py --mode standin "*"/heldout/reh/d/root "*) kill -TERM $P; sleep 20;; *) echo "not killed";; esac
ls $R $R/*_launch/; for k in a b c d e; do tail -n 1 $R/$k/root/run/EVENTS.jsonl | cut -c1-200; cat $R/${k}_launch/2*/EXIT; done; pgrep -u thsxw -af "ho_label.py|ho_child.py"; tail -2 $R/a_launch/2*/EVIDENCE_CHECK.txt
