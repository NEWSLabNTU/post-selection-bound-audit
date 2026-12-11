nvidia-smi
set -u
W=/tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_cl1008
R=/tmp3/thsxw_mtr_formal/throughput06_20261206
L=$R/launch_a1
date +%Y-%m-%dT%H:%M:%S%:z
echo "== waiter state"
ls -la "$W/state"
cut -c1-2000 "$W/state/waiter.log" | tail -n 25
cat "$W/state/called" 2>&1
tail -c 3000 "$W/state/launch.stdout" 2>&1
tail -c 1500 "$W/state/launch.stderr" 2>&1
echo "== launch_a1"
ls -la "$L" 2>&1
for f in t_start_unix t_exit_unix t_release_unix t_readback_end_unix tp.rc CHAIN_DONE.json; do echo "$f: $(cat "$L/$f" 2>&1)"; done
tail -n 20 "$L/chain.log" 2>&1
tail -c 2000 "$L/tp.stderr" 2>&1
cat "$L/release_apps.csv" 2>&1
echo "== run_a1"
ls -la "$R/run_a1" 2>&1
head -c 4000 "$R/run_a1/SUMMARY.json" 2>&1; echo
echo "== GPU1 now"
nvidia-smi -i GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe --query-compute-apps=pid,used_memory --format=csv
echo READ_WAITER_DONE
