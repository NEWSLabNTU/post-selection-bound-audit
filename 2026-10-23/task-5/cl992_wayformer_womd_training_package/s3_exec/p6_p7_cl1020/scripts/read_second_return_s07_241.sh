# read-only: everything for the second return of CL1058 (seed 07's two main segments, hand-over, chain 06 after step 3, GPU1 readings)
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
date '+NOW %F %T %z'
for d in s07_main_first_1_pause s07_main_first_2_start s07_main_first_3_resume s07_noise_from_ledger waiter_s07 handover_s07_main waiter_s07_main waiter_s06_later; do
  echo "== $d"; grep -v '"kind": "state"' $W/$d/events.jsonl | cut -c1-900
done
for s in s07_reference_xy30 s07_full_actions s06_full_actions; do
  for f in HEADER.json S0_COMPARISON.json SEAL.json; do [ -f $W/sets/$s/$f ] && { echo "JSON $s $f $(stat -c %s $W/sets/$s/$f) $(tr -d '\n' < $W/sets/$s/$f | cut -c1-6000)"; }; done
  sha256sum $W/sets/$s/SEAL.json
done
ls $W/waiter_s07 $W/waiter_s07_main
echo "== console ledger"; tail -n 3 $W/waiter_s07_main/console_00*.txt | cut -c1-300
echo "== release files"; sha256sum $W/RELEASE/*S07* $W/RELEASE/RELEASE_P7_S06_LATER.json
echo "== arm"; grep -rh "ALLOCATOR" $W/handover_s07_main/ 2>/dev/null | head -3
echo "BEGIN_CARD"; awk '$2>="13:20:00" && $1=="2026-12-13"' $W/observer_gpu1_a01/gpu1_readings.log; echo "END_CARD"
df -B1 --output=avail $W | tail -n 1 | sed 's/^/DISK_FREE /'
echo READ_OK
