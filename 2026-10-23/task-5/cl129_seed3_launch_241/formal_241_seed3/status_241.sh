#!/usr/bin/env bash
# CL129: seed 3 (20261008) paths; adds a read-only seed-2 section (ps of its job pid, its step count and last step row). From CL128:
# CL128 (from CL125; adds the read-only steps summary section) formal seed-2 status read on 10.4.42.241 (copied from CL123 formal_139/status_139.sh, 0af66c54..., paths changed). Read-only: no write, no signal, no input to any process.
set -u
export LC_ALL=C
P=/mnt/evo/thsxw/unitraj_av2_v1
DDIR=/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008
WD=/home/thsxw/unitraj_formal/runtime/task_CL129_formal_s20261008
RUN=formal-s20261008-v1
sec() { echo; echo "=== $1"; }
sec "gpu (checked first)"; nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total,utilization.gpu --format=csv < /dev/null 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv < /dev/null 2>&1
sec "host"; hostname < /dev/null; date -Is < /dev/null; uptime < /dev/null
sec "job"; JPID=$(cat "$DDIR/job/job.pid" 2>/dev/null); echo "job_pid=$JPID"
ps -o pid,pgid,sid,etime,stat,cmd -u "$(id -un)" < /dev/null | grep -E 'job_formal_local|train_entry|entry_launcher' | grep -v grep || echo "no job or entry process of this account"
sec "job.out tail"; tail -c 4000 "$DDIR/job/job.out" 2>&1
sec "job.err tail"; tail -c 2000 "$DDIR/job/job.err" 2>&1
sec "terminal"; [ -e "$DDIR/job/terminal.json" ] && cat "$DDIR/job/terminal.json" || echo "terminal.json not present"
sec "entry logs tail"; tail -c 3000 "$DDIR/logs/$RUN.stdout" 2>&1; echo; tail -c 2000 "$DDIR/logs/$RUN.stderr" 2>&1
sec "run tree"; find "$WD/$RUN" -type f -printf '%s %p\n' 2>/dev/null | sort -k2 | tail -40
for f in $(find "$WD/$RUN" -name step_log_rank0.jsonl 2>/dev/null); do echo "step_log=$f lines=$(wc -l < "$f")"; tail -1 "$f" | cut -c1-300; done
for f in $(find "$WD/$RUN" -name RUN_LINEAGE.jsonl 2>/dev/null); do echo "lineage=$f lines=$(wc -l < "$f")"; sha256sum "$f"; done
sec "df"; df -B1 /home/thsxw /mnt/evo < /dev/null
sec "steps summary (CL128, read-only: first 500 step rows, timing, this run's GPU samples and others on the card)"
PYX=$P/env/miniforge3/envs/unitraj_cu128/bin/python
SL=$(find "$WD/$RUN" -name step_log_rank0.jsonl 2>/dev/null | head -1); TL=$(find "$WD/$RUN" -name timing_rank0.jsonl 2>/dev/null | head -1)
"$PYX" -I -S - "${SL:-none}" "${TL:-none}" "$DDIR/job/job.out" <<'PY_EOF'
import json, math, struct, sys
sl, tl, jo = sys.argv[1:4]
N = 500
def rows(path, n=None):
    out = []
    if path == 'none':
        return out
    try:
        with open(path, encoding='utf-8', errors='replace') as fh:
            for line in fh:
                if n is not None and len(out) >= n:
                    break
                try:
                    out.append(json.loads(line))
                except ValueError:
                    out.append(None)
    except OSError as exc:
        print('cannot read %s: %r' % (path, exc))
    return out
def q(xs):
    xs = sorted(xs)
    if not xs:
        return None
    def at(p):
        k = (len(xs) - 1) * p
        lo, hi = int(math.floor(k)), int(math.ceil(k))
        return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)
    return {'n': len(xs), 'q1': round(at(0.25), 4), 'median': round(at(0.5), 4), 'q3': round(at(0.75), 4), 'min': round(xs[0], 4), 'max': round(xs[-1], 4), 'mean': round(sum(xs) / len(xs), 4)}
FMT = {'torch.float32': '<f', 'torch.float64': '<d', 'torch.float16': '<e'}
s = rows(sl, N)
finite, bad, losses = 0, [], []
for i, r in enumerate(s):
    try:
        v = struct.unpack(FMT[r['loss_dtype']], bytes.fromhex(r['loss_hex']))[0]
        losses.append(v)
        if math.isfinite(v):
            finite += 1
        else:
            bad.append([i, repr(v)])
    except Exception as exc:
        bad.append([i, repr(exc)[:120]])
print('step_rows_read_first%d=%d finite=%d not_finite_or_unreadable=%d first_bad=%s' % (N, len(s), finite, len(bad), bad[:5]))
if losses:
    print('loss first=%r last=%r min=%r max=%r' % (losses[0], losses[-1], min(losses), max(losses)))
t = [r for r in rows(tl, N) if isinstance(r, dict)]
if t:
    wait = [r['before_batch_s'] for r in t]; comp = [r['batch_s'] for r in t]
    print('timing_rows_first%d=%d' % (N, len(t)))
    print('step_s (before_batch_s + batch_s) %s' % json.dumps(q([a + b for a, b in zip(wait, comp)])))
    print('data_wait_s (before_batch_s) %s' % json.dumps(q(wait)))
    print('compute_s (batch_s) %s' % json.dumps(q(comp)))
    if len(t) > 20:
        print('step_s without the first 20 rows %s' % json.dumps(q([a + b for a, b in zip(wait[20:], comp[20:])])))
peak, samples, others, gates = None, 0, {}, {}
try:
    with open(jo, encoding='utf-8', errors='replace') as fh:
        for line in fh:
            try:
                r = json.loads(line)
            except ValueError:
                continue
            sec_ = r.get('section')
            if sec_ == 'gpu_sample' and r.get('state') == 'read' and isinstance(r.get('used_mib'), int):
                samples += 1
                peak = r['used_mib'] if peak is None else max(peak, r['used_mib'])
            elif sec_ == 'gpu_other':
                k = '%s %s' % (r.get('pid'), r.get('name'))
                o = others.setdefault(k, {'sightings': 0, 'max_memory_mib': None, 'uids': r.get('uids')})
                o['sightings'] += 1
                try:
                    o['max_memory_mib'] = max(int(r.get('memory_mib')), o['max_memory_mib'] or 0)
                except (TypeError, ValueError):
                    pass
            elif sec_ == 'gpu_gate':
                gates[r.get('state')] = gates.get(r.get('state'), 0) + 1
except OSError as exc:
    print('cannot read job.out: %r' % (exc,))
print('gpu_gate_states=%s' % json.dumps(gates, sort_keys=True))
print('this_run_gpu_samples=%d observed_peak_used_mib=%s' % (samples, peak))
print('others_on_card distinct=%d' % len(others))
for k in sorted(others)[:40]:
    print('  other %s %s' % (k, json.dumps(others[k], sort_keys=True)))
PY_EOF
sec "seed 2 (CL129, read only: its job pid, step count and last step row; nothing of it is touched)"
S2WD=/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007; S2RUN=formal-s20261007-v1
ps -o pid,etime,stat,cmd -p 1466080 < /dev/null || echo "seed-2 job pid 1466080 not listed"
ps -o pid,etime,stat,cmd -u "$(id -un)" < /dev/null | grep -E 'task_CL125_formal_s20261007/(job_formal_local|train_entry|entry_launcher)' | grep -v grep || echo "no seed-2 job or entry process"
for f in $(find "$S2WD/$S2RUN" -name step_log_rank0.jsonl 2>/dev/null); do echo "seed2_step_log=$f lines=$(wc -l < "$f")"; tail -1 "$f" | cut -c1-300; done
[ -e /home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007/job/terminal.json ] && echo "seed-2 terminal.json present" || echo "seed-2 terminal.json not present"
sec "end"
