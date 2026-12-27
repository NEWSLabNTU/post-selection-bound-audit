nvidia-smi
set -u
R=/tmp3/thsxw_mtr_formal/throughput06_20261206
W=/tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_mig_b1_r2
L=$R/launch_b1
O=$R/run_b1
date +%Y-%m-%dT%H:%M:%S%:z
echo "== waiter"
tail -n 3 "$W/state/waiter.log" 2>&1 | cut -c1-600
pgrep -af waiter_mig_b1_r2 | cut -c1-160
echo "== launch_b1"
ls -la "$L" 2>&1
for f in t_start_unix t_exit_unix t_release_unix t_compare_end_unix sup.rc CHAIN_DONE.json; do echo "$f: $(cat "$L/$f" 2>&1)"; done
cat "$L/chain.log" 2>&1
cat "$O/EVENTS.jsonl" 2>&1
tail -c 1500 "$L/sup.stderr" 2>&1
cat "$L/release_gpu.csv" "$L/release_apps.csv" 2>&1
for f in "$O"/worker_*.err; do test -s "$f" && { echo "== $f"; tail -c 600 "$f"; }; done 2>/dev/null
echo "== compare"
cat "$L/compare.stdout" 2>&1
tail -c 800 "$L/compare.stderr" 2>&1
echo "== SUMMARY_MIG.json"
cat "$O/SUMMARY_MIG.json" 2>&1; echo
sha256sum "$O/SUMMARY_MIG.json" "$O/COMPARE.json" 2>&1
echo "== GPU0 now"
nvidia-smi -i GPU-d675772b-2b14-5155-8855-14786b425f58 --query-compute-apps=pid,used_memory --format=csv
echo READ_MIG_B1_DONE
