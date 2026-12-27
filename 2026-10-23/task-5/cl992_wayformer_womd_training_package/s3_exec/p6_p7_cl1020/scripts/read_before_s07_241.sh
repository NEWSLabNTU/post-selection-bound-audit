# read-only: cards, disk, size of each sealed set, seed 06's chain, leftover sessions and waiting steps (no names of protected folders are listed)
nvidia-smi
date '+NOW %F %T %z'
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
df -B1 --output=avail /mnt/evo
for s in reference_xy30 full_actions zero_gates N1_a0 N1b_a0 N2_a0 N2_a1 N1_a1 N1b_a1; do d=$W/sets/s06_$s; [ -d $d ] && du -sB1 $d; done
tail -n 4 $W/waiter_s06_later/events.jsonl | cut -c1-600
tmux ls -F '#{session_name} created #{t:session_created}' | grep '^wfp7_\|^wfobs_\|^c38z\|^c58z'
for p in /proc/[0-9]*; do c=$(tr '\0' ' ' < $p/cmdline 2>/dev/null); case "$c" in *card_step.py*|*later_step.py*|*waiter.py*|*handover.py*) [ "$(stat -c %U $p 2>/dev/null)" = thsxw ] && echo "PROC ${p#/proc/} $(echo "$c" | cut -c1-260)";; esac; done
ls -d $W/s07_* $W/waiter_s07* $W/handover_s07* $W/preflight_s07* 2>/dev/null
echo READ_DONE
