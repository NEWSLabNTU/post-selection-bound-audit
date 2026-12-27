nvidia-smi --query-gpu=index,memory.used --format=csv
date '+%F %T %z'
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
R=$W/rehearsal_cl1058_04/run
echo "== sessions of the rehearsals (names only)"; tmux ls -F '#{session_name} #{session_created}' | grep -E '^(c38|c58|wfp7_rehearsal)'
echo "== programs under rehearsal_cl1058_01 / _04"; for p in /proc/[0-9]*; do c=$(tr '\0' ' ' < $p/cmdline 2>/dev/null); case "$c" in *rehearsal_cl1058_0[14]*) echo "${p#/proc/} ${c:0:230}";; esac; done
echo "== console of 01"; cut -c1-260 $W/rehearsal_cl1058_01/console.txt
for x in 01 04; do for t in zb fc za; do echo "== $x $t created"; stat -c '%w %n' $W/rehearsal_cl1058_$x/run/$t $W/rehearsal_cl1058_$x/run/$t/s0[78]_main_first_* $W/rehearsal_cl1058_$x/run/$t/s07_main_first_failed_let_go_a1 2>/dev/null; done; done
echo "== 04 fc start step"; cut -c1-300 $R/fc/s07_main_first_2_start/events.jsonl
echo "== 04 fc let go"; cut -c1-300 $R/fc/s07_main_first_failed_let_go_a1/events.jsonl
echo "== 04 fc waiter_s07"; grep -h segment_ $R/fc/waiter_s07/events.jsonl | cut -c1-260
echo "== 04 za chain segment 11, pause of 08"; grep -h '"n": 11' $R/za/waiter_s06_later/events.jsonl | cut -c1-300; cut -c1-300 $R/za/s08_main_first_1_pause/events.jsonl
ls $R/za $R/fc
