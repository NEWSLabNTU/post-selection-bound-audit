set -u
# r2/r3: reads inputs_r2 and logs/build_r2.log (builder r2 576cde34); inputs_r1 receipt and log are listed too.
# CL829 WOMD throughput prep: read-only status (no writes, no signals). r2 = r1 plus a read-only queue readback of the
# serial driver's own per-seed records (fr10/s<seed>/admission.json, launch.json, exit.json), so the report states the
# seed-07 state only from what the driver wrote. Nothing in fr10 is changed and no process is signalled.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
date -Iseconds
echo "== queue readback (serial driver records, read-only)"
ps -o pid,etime,args -p 1693931 || echo "DRIVER_1693931_ABSENT"
F=/home/thsxw/mtr_formal_241/fr10
ls -la "$F"
for s in s20261006 s20261007 s20261008; do
  echo "-- $s"
  ls -la "$F/$s" 2>/dev/null || { echo "ABSENT $s"; continue; }
  for f in admission.json launch.json exit.json; do
    [ -f "$F/$s/$f" ] && { echo "--- $s/$f"; cat "$F/$s/$f"; echo; }
  done
  [ -f "$F/$s/seed_complete.json" ] && echo "SEED_COMPLETE_PRESENT $s $(stat -c '%y %s' "$F/$s/seed_complete.json")"
done
[ -f "$F/serial_exit.json" ] && { echo "--- serial_exit.json"; cat "$F/serial_exit.json"; echo; }
echo "== task root"
R=/home/thsxw/mtr_formal_241/throughput06_20261206
cd "$R" || { echo "NO_ROOT"; df -h /home/thsxw/mtr_formal_241; echo STATUS_END; exit 0; }
ls -la
echo "== build log"; tail -5 logs/build_r2.log 2>/dev/null
echo "== dry log"; tail -40 logs/dry_r1.log 2>/dev/null
echo "== build receipt"; cat inputs_r2/BUILD_RECEIPT.json 2>/dev/null
echo "== sizes"; du -sh inputs_r1 inputs_r2 dry_format_r1 dry_synth_r1 2>/dev/null
echo "== own processes"; ps -o pid,etime,args -u thsxw | grep -E 'build_womd_inputs|womd_throughput|verify_throughput' | grep -v grep
df -h /home/thsxw/mtr_formal_241
echo STATUS_END
