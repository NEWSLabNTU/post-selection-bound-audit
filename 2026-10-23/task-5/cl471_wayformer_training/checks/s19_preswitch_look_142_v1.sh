# CL565 B: read-only look on 142 right before the switch (before migrate r2 / stop r2 / start r4).  Prints only; no signal; writes nothing.
# start r4 refuses if any of these exists, and it runs only after v3.1 has been stopped, so they are looked at first (review START_R3-2).
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "NOW $(date -Iseconds)"
T=/tmp3/thsxw_wf
for p in "$T/formal_tmp" "$T/formal_v3_2" "$T/formal_logs/formal_daemon_v3_2.log" "$T/formal_v3_2/daemon_state.json.part"; do
  if [ -e "$p" ] || [ -L "$p" ]; then echo "PRESENT $(stat -c '%F %U %a' "$p") $p"; else echo "ABSENT $p"; fi
done
echo "V31_DAEMONS $(pgrep -u thsxw -fc '[f]ormal_daemon_v3_1[.]py')"
echo "V32_DAEMONS $(pgrep -u thsxw -fc '[f]ormal_daemon_v3_2[.]py')"
echo END_PRESWITCH
