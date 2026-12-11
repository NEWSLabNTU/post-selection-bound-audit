# CL528 section 1 step 3: read-only look after the one send of hold_sums_v1.sh.  Writes nothing.  Only named paths of this task; no recursion.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "compute processes: [$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)]"
echo "NOW $(date -Iseconds)"
W=/home/thsxw/wf_train; T=/tmp3/thsxw_wf
F=$T/repack/markers/HOLD_CL522.running
if [ -f "$F" ] && [ ! -L "$F" ]; then
  echo "hold present regular $(stat -c '%U %a %s bytes %y' "$F")"
  echo "hold content: $(cat "$F")"
  echo "hold sha $(sha256sum "$F" | cut -d' ' -f1)"
else
  echo "hold NOT a regular file"
fi
for p in $T/repack/lzf/SHA256SUMS_LZF.txt $T/repack/lzf/SHA256SUMS_LZF.txt.part $T/train $W/frozen/frozen_h_manifest_f20.jsonl $W/frozen/frozen_roots_f20.json $W/frozen/train_roots_f20.json $W/frozen/FREEZE_RECORD_f20.json; do
  if [ -e "$p" ] || [ -L "$p" ]; then echo "present $p"; else echo "absent $p"; fi
done
echo "ok_markers $(ls $T/repack/markers | grep -c '[.]ok$')"
echo "running_markers [$(ls $T/repack/markers | grep '[.]running$' | tr '\n' ' ')]"
echo "failed_markers $(ls $T/repack/markers | grep -c '[.]FAILED$')"
echo "verified_markers $(ls $T/xfer/markers | grep -c '[.]verified$')"
echo "daemon_pids [$(pgrep -u thsxw -f '[t]ools/formal_daemon_v3_1[.]py' | tr '\n' ' ')]"
echo "repack_pids [$(pgrep -u thsxw -f '[r]epack_daemon[.]sh' | tr '\n' ' ')]"
echo "state $(sha256sum $W/daemon_state.json | cut -d' ' -f1)"
echo "acceptance_0001 $(sha256sum $W/frozen/acceptance_train-s02-batch-0001-wayformer-full-a2.json | cut -d' ' -f1)"
echo "AVAIL /home $(df -B1 --output=avail /home | tail -1 | tr -d ' ')"
echo "AVAIL /tmp3 $(df -B1 --output=avail /tmp3 | tail -1 | tr -d ' ')"
tail -n 2 $T/formal_logs/formal_daemon_v3_1.log
echo "END_HOLD_LOOK"
