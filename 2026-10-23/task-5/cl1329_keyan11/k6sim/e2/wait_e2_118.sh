# 118, own folder, read-only on my own run logs: wait until the queued checks of the revised
# tree E have passed the full-size timing (runs/e2_timing.done), then print their compact results.
set +e
cd /home/thsxw/k11_k6sim
while test ! -e runs/e2_timing.done && tmux has-session -t k11_e2 2>/dev/null; do sleep 30; done
sleep 2
date +%Y-%m-%dT%H:%M:%S%z
cat runs/e2_start.txt runs/e2_faults.done runs/e2_timing.done 2>&1
echo "#### refit distance test"
cat runs/e2_menu_01.term | cut -c1-400
echo "#### one-sided faults"
for f in flt_E2_none_01 flt_E2_main_01 flt_E2_refit_01 flt_E_main_01; do
  echo "== $f"
  grep -E '"event": "start"' runs/$f.jsonl | grep -oE '"(mode|refit19|refit_reuses_core|tree|python|numpy)": [^,}]*' | tr '\n' ' '; echo
  grep -E '"event": "outcome"' runs/$f.jsonl | cut -c1-1500
  tail -n 1 runs/$f.term | cut -c1-200
done
echo "reference digest of plan index 0, first sweeps:"
for t in A E; do grep -m1 '"index": 0,' runs/eq_${t}_01.jsonl | grep -oE '"digest": "[0-9a-f]+"' | sed "s/^/eq_${t}_01 /"; done
echo "#### full-size timing of the revised tree E"
grep '"event": "start"' runs/E2_full_01.jsonl | cut -c1-700
grep '"event": "cache"' runs/E2_full_01.jsonl | sed -E 's/, "status": \{[^}]*\}//' | cut -c1-500
grep -E '"event": "(group|memory|end)"' runs/E2_full_01.jsonl | cut -c1-3500
for f in A_full_01 E_full_01 E2_full_01; do echo "$f cells $(grep -c '"cells"' runs/$f.jsonl) $(grep '"cells"' runs/$f.jsonl | sha256sum)"; done
tail -n 1 runs/E2_full_01.term | cut -c1-200
echo "#### still running"
pgrep -u "$(id -u)" -af 'k6groups_0|k6synth_01|k6fault_01' | cut -c1-140
grep -c '"event": "group"' runs/eq4_E2_01.jsonl 2>&1
cat /proc/loadavg
exit 0
