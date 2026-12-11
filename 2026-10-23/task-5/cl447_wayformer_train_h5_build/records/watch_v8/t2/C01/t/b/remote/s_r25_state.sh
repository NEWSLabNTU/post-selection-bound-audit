# CL447 read-only: state of 243 (drivers, shells, events since 13:50, receipts of 0011+), then small evidence as base64
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader 1>&2
S=/mnt/disk1/thsxw/cl447_wayformer_h5
{
date -Iseconds; uptime; df -B1 /mnt/disk1 | tail -1; grep -E "MemAvailable|SwapFree" /proc/meminfo
echo "=== processes"
ps -eo pid,etime,args | grep -E "cl447_wayformer_h5/code/(wf_|run_full|verify_full|memwatch)|task_CL83_h5_serial_v4_1/expected_set.py|corrected_target_gate" | grep -v grep | sed -E 's#/mnt/disk1/thsxw/[^ ]*/(python|wf_|run_full|verify_full|expected_set|corrected)#\1#g' | cut -c1-170
echo "=== control"; for f in STOP STOP_V3 STOP_V3C STOP_V3D STOP_V3E STOP_V3F LANES_V3F; do [ -f $S/runtime/$f ] && echo "$f $(cat $S/runtime/$f)"; done
echo "=== events"
cat $S/runtime/driver-run-*.stdout.log | python3 -c "
import sys,json
out=[]
for l in sys.stdin:
    try: d=json.loads(l)
    except Exception: continue
    if d.get('t','')<'2026-11-22T13:50': continue
    if d.get('event') in ('shell_start','shell_end','driver_start','driver_end','auto_retry','external_kill','refuse') or (d.get('event')=='step' and d.get('step') in ('xcheck','two_snapshots','expected_set_judgement')):
        out.append((d.get('t_ns',0),d['t'],d.get('batch','')[-4:],d.get('event'),d.get('step') or d.get('role') or '',d.get('status',''),d.get('ok',''),d.get('returncode',''),','.join(x[-4:] for x in d.get('remaining',[]))))
for r in sorted(out,key=lambda r:r[0]): print(*r[1:])"
echo "=== progress"; tail -3 $S/runtime/progress.jsonl
} 1>&2
cd $S
tar --sort=name -czf - runtime/progress.jsonl runtime/space_ledger.jsonl runtime/train-s02-batch-001[0-9]/attempt-*/BATCH_RECEIPT.json 2>/dev/null | base64 -w0
echo
