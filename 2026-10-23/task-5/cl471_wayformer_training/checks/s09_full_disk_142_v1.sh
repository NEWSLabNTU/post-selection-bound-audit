# CL522: read-only, our own processes and files, while /home is full.  Writes nothing.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "compute processes: [$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)]"
echo "NOW $(date -Iseconds)"
echo "AVAIL /home $(df -B1 --output=avail /home | tail -1 | tr -d ' ')"
echo "IAVAIL /home $(df --output=iavail /home | tail -1 | tr -d ' ')"
echo "AVAIL / $(df -B1 --output=avail / | tail -1 | tr -d ' ')"
W=/home/thsxw/wf_train; T=/tmp3/thsxw_wf
d=$(pgrep -u thsxw -f '[t]ools/formal_daemon_v3_1[.]py')
echo "daemon_pids [$d]"
echo "### daemon state file"
ls -la --time-style=full-iso $W | grep daemon_state
sha256sum $W/daemon_state.json
echo "### daemon log, last 8"
tail -n 8 $T/formal_logs/formal_daemon_v3_1.log
echo "### signal dispositions of the daemon"
grep -E '^(SigBlk|SigIgn|SigCgt)' /proc/$d/status
echo "### repack daemon"
r=$(pgrep -u thsxw -f '[r]epack_daemon[.]sh' | head -1)
echo "pid [$r] MAXJ [$(tr '\0' '\n' < /proc/$r/environ | grep '^MAXJ=')]"
echo "lzf entries:"
ls -A $T/repack/lzf
echo "lzf bytes $(du -sB1 $T/repack/lzf | cut -f1)"
echo "END_FULL_DISK"
