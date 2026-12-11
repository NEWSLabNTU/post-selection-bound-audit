nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL477 wave-2 bounded wait (at most __MAXMIN__ min; returns early on __UNTIL__.rc, a STOP or a YIELD).  Keeps the h5py
# nonzero check and the CL417-training-on-GPU-0 check (both write a STOP for the next stage boundary).  Heartbeat each minute.
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work; S=$W/status
for i in $(seq 1 __MAXMIN__); do
  if [ -e "$S/__UNTIL__.rc" ] || ls "$S"/STOP* >/dev/null 2>&1 || [ -e "$S/YIELD" ]; then break; fi
  if [ -f "$S/H5GUARD.jsonl" ] && grep -v -E '"h5_open_refused": 0, "h5py_file_calls": 0' "$S/H5GUARD.jsonl" | grep -q .; then
    echo "$(date -Ins) H5GUARD nonzero count recorded" > "$S/STOP_h5guard"; break
  fi
  for p in $(nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader | grep GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f | cut -d, -f2); do
    if tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | grep -q "cl417.*train_entry"; then
      [ -e "$S/STOP_cl417card" ] || echo "$(date -Ins) CL417 training process $p on GPU 0; hold before the next stage" > "$S/STOP_cl417card"
    fi
  done
  echo "hb $(date +%H:%M:%S)"
  sleep 60
done
date -Ins; cat /proc/loadavg
grep -E "_w2|20261008|chain" "$S/stages.log" | tail -n 10
ls "$S" | grep -E "^STOP|^YIELD"; cat "$S"/STOP* 2>/dev/null
for f in k_w2 pseudo_w2 r_20261008 v_20261008 pin_w2 pincheck_w2; do [ -e "$W/logs/$f.log" ] && { echo "== $f"; grep -vE "Warning|append\(nn|self\.(temporal|social)" "$W/logs/$f.log" | grep -E "K 2026|passed|pseudo 2026|R 2026|V 2026|pin |Traceback|Stop|Error|\"R\"|\"V\"" | tail -n 6 | cut -c1-240; }; done
grep -E "_w2|20261008" "$S/H5GUARD.jsonl" | tail -n 4 | cut -c1-200
for d in $(find "$W/ktest" -name INDEX.jsonl 2>/dev/null | sort | tail -n 2); do echo "KIDX $d $(wc -l < "$d")"; done
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
df -B1 /home | tail -1
echo === end
