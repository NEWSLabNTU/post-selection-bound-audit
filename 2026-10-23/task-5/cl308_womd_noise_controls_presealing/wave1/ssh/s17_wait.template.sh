nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 w1r1 bounded wait (at most __MAXMIN__ min; returns early on __UNTIL__.rc, STOP or YIELD).  Operator-side
# training protection for the resume (no code change): if the two most recent complete epochs that started after the
# resume start (16:16:55) average > 41.92 min, write the task-owned YIELD so the worker leaves at the next window
# boundary (dispatch item 8).  Otherwise read-only.
T=/home/thsxw/cl131/cl308_womd_noise_w1; S=$T/work/status
CK=/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints
chk() {
python3 - "$CK" <<'PY'
import glob, os, sys, datetime as dt
R = dt.datetime(2026, 11, 19, 16, 16, 55, tzinfo=dt.timezone(dt.timedelta(hours=8))).timestamp()
ck = sorted((int(os.path.basename(p)[6:9]), os.path.getmtime(p)) for p in glob.glob(sys.argv[1] + '/epoch=*.ckpt'))
ep = [(e1, t0, (t1 - t0) / 60) for (e0, t0), (e1, t1) in zip(ck, ck[1:]) if t0 >= R]
last = ep[-2:]
m = sum(x[2] for x in last) / 2 if len(last) == 2 else None
print('EPOCHS_AFTER_RESUME', [(e, round(d, 2)) for e, _, d in ep], 'latest_two_mean', m and round(m, 2), 'ckpts', len(ck))
sys.exit(1 if (m is not None and m > 41.916) else 0)
PY
}
for i in $(seq 1 __MAXMIN__); do
  if [ -e "$S/__UNTIL__.rc" ] || ls "$S"/STOP* >/dev/null 2>&1 || [ -e "$S/YIELD" ]; then break; fi
  if ! chk > /dev/null; then
    echo "$(date -Ins) training protection (resume w1r1): latest two complete epochs after 16:16:55 average > 41.92 min" > "$S/YIELD"; break
  fi
  echo "hb $(date +%H:%M:%S) $(wc -l < $(ls -t $T/work/ktest/*/*/*/INDEX.jsonl 2>/dev/null | head -1) 2>/dev/null)"
  sleep 60
done
date -Ins; cat /proc/loadavg; chk; ps -o pid,args -p 588710 --no-headers | cut -c1-60 || echo "training PID gone"
tail -n 6 "$S/stages.log"; ls "$S"; cat "$S/YIELD" 2>/dev/null
for f in "$T"/work/logs/__UNTIL__.log "$T"/work/logs/pseudo.log; do [ -e "$f" ] && { echo "== $f"; grep -E "\] (K |start|done|PSEUDO|pseudo)" "$f" | tail -n 22 | cut -c1-160; tail -n 2 "$f" | cut -c1-300; }; done
ps -o pid,ni,stat,etimes,time,args -u thsxw --no-headers | grep -E "cl308_(cpu|gpu)" | grep -v -E "bwrap|grep" | cut -c1-140
for d in $(find "$T/work/ktest" -name INDEX.jsonl 2>/dev/null | sort | tail -n 1); do echo "$d $(wc -l < "$d") $(stat -c %y "$d")"; done
grep -E ' sdb ' /proc/diskstats
df -B1 /home | tail -1
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo === end
