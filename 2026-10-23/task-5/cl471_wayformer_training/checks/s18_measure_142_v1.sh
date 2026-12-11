# CL555: measurements the deadlines and the 720 s bound are derived from.  Read-only (note 02 A.1): prints only, no signal, nothing started
# that stays, nothing written.  Named paths of this task only; the only listings are one level of named run directories.  No data content.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "NOW $(date -Iseconds) EPOCH $(date +%s)"
T=/tmp3/thsxw_wf
echo "DATE_PARSE $(date -d '2026-11-23T09:40:01+0800' +%s) $(date -d '2026-11-23T01:40:01+0000' +%s)"
echo "### v3.1 log, every line (cut at 160 characters)"
cut -c1-160 "$T/formal_logs/formal_daemon_v3_1.log" | grep -n ''
echo "### repack job logs (start, end)"
for f in "$T"/repack/logs/repack_train-s02-batch-*.log; do
  echo "JOB ${f##*/} $(grep -m1 '^start ' "$f") | $(grep -m1 '^end ' "$f")"
done
echo "### hash rate: 1 GiB of one finished lzf file, read and hashed as the repack daemon would (nice 19)"
F=$T/repack/lzf/train-s02-batch-0001-wayformer-full/0.h5
s=$(date +%s.%N); nice -n 19 ionice -c2 -n7 dd if="$F" bs=16M count=64 status=none | nice -n 19 sha256sum > /dev/null; e=$(date +%s.%N)
echo "HASH_1GIB start=$s end=$e"
echo "LZF_BYTES $(stat -c '%s %n' "$T"/repack/lzf/train-s02-batch-*/0.h5 | awk '{s+=$1; n++} END {print n, s}')"
echo "### runs of the entry on 142 (gate and DDP test), timing and events"
/usr/bin/python3 -I -S -B - <<'RUNS'
import glob
import json
import os

T = '/tmp3/thsxw_wf'
for parent in ('gates/gate1_s1_nopin', 'gates/gate2_s1_pin', 'ddptest/ddpt_single_s20261006', 'ddptest/ddpt_single2_s20261006',
               'ddptest/ddpt_ddp3_s20261006'):
    for d in sorted(glob.glob('%s/%s/runs/*/' % (T, parent))):
        print('RUN', d)
        for t in sorted(glob.glob(d + 'timing_rank*.jsonl')):
            rows = [json.loads(x) for x in open(t)]
            gaps = [(b['end_s'] - a['end_s'], a['epoch'], b['epoch']) for a, b in zip(rows, rows[1:])]
            inner = [g for g, x, y in gaps if x == y]
            cross = [round(g, 3) for g, x, y in gaps if x != y]
            print('TIMING %s rows=%d span_s=%.3f first_before_batch_s=%.3f max_inner_gap_s=%.3f epoch_cross_gaps_s=%s'
                  % (os.path.basename(t), len(rows), rows[-1]['end_s'] - rows[0]['end_s'], rows[0]['before_batch_s'], max(inner), cross))
        for e in sorted(glob.glob(d + 'run_events*.jsonl')):
            print('EVENTS', os.path.basename(e), os.path.getsize(e))
            for i, x in enumerate(open(e)):
                if i < 400:
                    print('  E', x.rstrip()[:260])
        print('MTIMES', {os.path.basename(p): int(os.stat(p).st_mtime) for p in sorted(glob.glob(d + '*'))})
RUNS
echo END_MEASURE
