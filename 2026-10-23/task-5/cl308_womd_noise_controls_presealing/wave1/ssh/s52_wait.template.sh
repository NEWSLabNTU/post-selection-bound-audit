nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 w1r6 bounded wait, ignoring the expected STOP_cl417card (hold before the next stage) (partition-time rule of RESUME6; CL417 card check) (both CL308 workers when two chains run on two cards) (at most __MAXMIN__ min; returns early on __UNTIL__.rc, a STOP or a YIELD record).
# Training protection no longer applies (dispatch resume-2 item 8).  I/O (item 9 / ruling 0025 item 4): when no other
# own task (/home/thsxw/cl131/* other than cl308, /home/thsxw/womd_training, /mnt/evo/thsxw/*) runs, the current CL308 worker still in the idle
# class is moved to best-effort level 7 with `ionice -c2 -n7 -p`; before/after readings go to ctl/IONICE_w1r2.log.
T=/home/thsxw/cl131/cl308_womd_noise_w1; S=$T/work/status; L=$T/ctl/IONICE_w1r5.log
io() {
  OTHER=$(ps -o pid=,args= -u thsxw | grep -E "/home/thsxw/cl[0-9]|/home/thsxw/womd_training|/mnt/evo/thsxw/" | grep -v -E "cl308_womd_noise_w1|grep" | cut -c1-160)
  for p in $(pgrep -u thsxw -f "python -I -B $T/code/cl308_(cpu|gpu).py"); do
    case "$(cat /proc/$p/comm 2>/dev/null)" in python*) ;; *) continue;; esac
    CUR=$(ionice -p "$p" 2>&1)
    case "$CUR" in
      idle*)
        if [ -z "$OTHER" ]; then
          ionice -c2 -n7 -p "$p"; RC=$?
          echo "$(date -Ins) pid $p args [$(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-140)] before [$CUR] rc $RC after [$(ionice -p "$p" 2>&1)]" >> "$L"
        else
          echo "$(date -Ins) pid $p stays [$CUR]: other own task running: $(echo "$OTHER" | head -n 2 | tr '\n' ';')" >> "$L"
        fi;;
    esac
  done
}
for i in $(seq 1 __MAXMIN__); do
  if [ -e "$S/__UNTIL__.rc" ] || ls "$S"/STOP* 2>/dev/null | grep -v STOP_cl417card | grep -q . || [ -e "$S/YIELD" ]; then break; fi
  if [ -f "$S/H5GUARD.jsonl" ] && grep -v -E '"h5_open_refused": 0, "h5py_file_calls": 0' "$S/H5GUARD.jsonl" | grep -q .; then
    echo "$(date -Ins) H5GUARD nonzero count recorded: $(grep -v -E '"h5_open_refused": 0, "h5py_file_calls": 0' "$S/H5GUARD.jsonl" | tail -n 1)" > "$S/STOP_h5guard"; break
  fi
  io
  for p in $(nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader | grep GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f | cut -d, -f2); do
    if tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | grep -q "cl417.*train_entry"; then
      [ -e "$S/STOP_cl417card" ] || echo "$(date -Ins) CL417 training process $p appeared on GPU 0 (our card); hold before the next stage (RESUME5 item 3)" > "$S/STOP_cl417card"
    fi
  done
  for st in $(ls "$S" | grep -E '^pos_.*\.start$'); do
    nm=${st%.start}; [ -e "$S/$nm.rc" ] && continue
    el=$(( $(date +%s) - $(cut -d. -f1 "$S/$st") )); lim=17640; case "$nm" in *_N2_*) lim=18288;; esac
    if [ "$el" -gt "$lim" ] && [ ! -e "$S/STOP_partition_time" ]; then
      echo "$(date -Ins) $nm running $el s > 2 x forecast ($lim s) (RESUME6); stop at the stage boundary" > "$S/STOP_partition_time"
    fi
  done
  echo "hb $(date +%H:%M:%S)"
  sleep 60
done
date -Ins; cat /proc/loadavg
tail -n 6 "$S/stages.log"; ls "$S"; cat "$S/YIELD" 2>/dev/null
tail -n 4 "$L" 2>/dev/null
for f in "$T"/work/logs/r_2026100*.log "$T"/work/logs/v_2026100*.log "$T"/work/logs/pos_*.log; do [ -e "$f" ] && { echo "== $f"; grep -E "\] (K |start|done|PSEUDO|pseudo)" "$f" | tail -n 22 | cut -c1-160; tail -n 2 "$f" | cut -c1-300; }; done
ps -o pid,ni,stat,etimes,time,args -u thsxw --no-headers | grep -E "cl308_(cpu|gpu)" | grep -v -E "bwrap|grep" | cut -c1-140
for p in $(pgrep -u thsxw -f "python -I -B $T/code/cl308_"); do echo "ionice $p $(cat /proc/$p/comm): $(ionice -p $p)"; done
tail -n 3 "$S/H5GUARD.jsonl" 2>/dev/null | cut -c1-300
df -B1 /home | tail -1
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do echo "app $p $(ps -o user= -p $p) $(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | cut -c1-160)"; done
grep -hE "pos [0-9]|\"pos\"|seal|accept" $T/work/logs/pos_*.log $T/work/logs/seal_*.log $T/work/logs/accept_*.log 2>/dev/null | grep -v H5GUARD | tail -n 12 | cut -c1-260
for d in $(find "$T/work/data" -name INDEX.jsonl 2>/dev/null | sort); do echo "IDX $d $(wc -l < "$d") $(stat -c %y "$d" | cut -c1-19)"; done
for f in $(ls "$S" | grep -E "^pos_.*\.(start|end)$"); do echo "T $f $(cut -d. -f1 "$S/$f")"; done
echo === end
