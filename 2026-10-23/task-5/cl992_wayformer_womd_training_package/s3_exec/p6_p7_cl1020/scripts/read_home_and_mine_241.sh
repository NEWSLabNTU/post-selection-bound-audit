# read-only: the disk below /home, and what the three old programs of mine on 241 are and do
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+NOW %F %T %z'
df -B1 /home; df -i /home | tail -n 1; findmnt -no SOURCE,FSTYPE,OPTIONS -T /home; S=$(findmnt -no SOURCE -T /home); lsblk -sno NAME,TYPE,ROTA,SIZE,MODEL $S
ls -la /home/thsxw/wf_p7_cl1020 2>&1 | head
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
for s in wfobs_gpu1 wfp7_s06 wfp7_s06_r2; do
  for p in $(tmux list-panes -s -t "=$s" -F '#{pane_pid}'); do echo "SESSION $s pane $p $(ps -o lstart= -p $p) | $(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-420)"; ps --ppid $p -o pid=,args= | cut -c1-300; done
done
for d in $W/waiter_s06 $W/waiter_s06_r2; do [ -d $d ] && { echo "== $d"; grep -v '"kind": "state"' $d/events.jsonl | cut -c1-260; tail -n 1 $d/events.jsonl | cut -c1-420; ls $d | head; }; done
ls $W/RELEASE
echo READ_OK
