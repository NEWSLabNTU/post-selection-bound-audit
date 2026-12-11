# CL471 supplement 06: read-only state at delivery.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "compute processes: [$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)]"
echo "NOW $(date -Iseconds)"
echo "formal_daemons $(pgrep -u thsxw -fc '[f]ormal_daemon[^ ]*[.]py')"
echo "train_or_launch $(pgrep -u thsxw -fc '[t]rain_entry[.]py|[e]ntry_launcher[.]py')"
echo "repack_daemon $(pgrep -u thsxw -f '[r]epack_daemon.sh' | tr '\n' ' ')"
for p in /tmp3/thsxw_wf/train /tmp3/thsxw_wf/formal_logs /home/thsxw/wf_train/tools/formal_daemon_v3_1.py; do
  if [ -e $p ]; then echo "present $p"; else echo "absent $p"; fi
done
echo "state_sha $(sha256sum /home/thsxw/wf_train/daemon_state.json | cut -d' ' -f1)"
echo "acceptance_sha $(sha256sum /home/thsxw/wf_train/frozen/acceptance_train-s02-batch-0001-wayformer-full-a2.json | cut -d' ' -f1)"
echo "AVAIL /home $(df -B1 --output=avail /home | tail -1 | tr -d ' ')"
echo "AVAIL /tmp3 $(df -B1 --output=avail /tmp3 | tail -1 | tr -d ' ')"
echo "OUR_HOME_ALL $(du -sB1 /home/thsxw 2>/dev/null | cut -f1)"
echo "markers:"; ls /tmp3/thsxw_wf/repack/markers | tail -3
