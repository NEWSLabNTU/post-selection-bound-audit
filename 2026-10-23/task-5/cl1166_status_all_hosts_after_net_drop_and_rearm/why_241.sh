nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "== now $(date -Iseconds)"
for d in /home/thsxw/mtr_formal_241/cl1138_gpu1 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020 /home/thsxw/cl131/cl1005_multiobj/womd; do
  echo "== newest in $d"
  ls -lt --time-style=long-iso "$d" 2>&1 | head -25 | cut -c1-200
done
echo "== newest files under mtr cl1138_gpu1 (depth 3)"
find /home/thsxw/mtr_formal_241/cl1138_gpu1 -maxdepth 3 -type f -newermt '2026-12-14 00:00' -printf '%TY-%Tm-%Td %TH:%TM %s %p\n' 2>/dev/null | sort | tail -40 | cut -c1-220
echo "== newest files under wf_p7_cl1020 (depth 3, names only)"
find /mnt/evo/thsxw/womd_eval/wf_p7_cl1020 -maxdepth 3 -type f -newermt '2026-12-13 20:00' -printf '%TY-%Tm-%Td %TH:%TM %s %p\n' 2>/dev/null | sort | tail -40 | cut -c1-220
echo "== tails of logs changed today under both (waiter, chain, queue, watch logs only)"
for f in $(find /home/thsxw/mtr_formal_241/cl1138_gpu1 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020 -maxdepth 3 -type f \( -name '*wait*.log' -o -name '*chain*.log' -o -name '*queue*.log' -o -name '*arm*.log' -o -name '*launch*.log' -o -name 'STATUS*' -o -name '*.rc' -o -name 'EXIT*' \) -newermt '2026-12-13 20:00' 2>/dev/null | head -14); do
  echo "---- $f"; tail -n 8 "$f" | cut -c1-260
done
echo "== memory events"
dmesg -T 2>/dev/null | grep -i -E 'out of memory|oom_reaper' | tail -5 | cut -c1-200
echo "== tmux panes"
tmux list-panes -a -F '#{session_name} #{pane_pid} #{pane_dead} #{pane_current_command}' 2>&1 | cut -c1-200
echo "== end"
