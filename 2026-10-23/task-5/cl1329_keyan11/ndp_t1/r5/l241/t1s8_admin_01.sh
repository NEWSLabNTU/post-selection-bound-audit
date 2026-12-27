# Read-only administrative readback of the NDPNet T1 early-seal chain r08 on 241 (r08 copy of t1s7_admin_01.sh, attempt name only) (research 11, 2026-12-24; SUPP03
# section 2: the timing item re-estimates the formal total; section 3: core list for the release draft).  Writes nothing.
# From admin/result.json: status, journal, spent seeds, cpus, per-seed peaks, timing, sizes (names and bytes), peak,
# the judge's pass flag and line count (not its lines), module log lengths, seal_log stage names.  From admin/log.jsonl:
# the 'settings' and 'configured' lines (cpus, threads, budgets, kernel bytes, numeric inventory digest) and the progress
# lines' stage names, seeds, times and seconds.  admin/exit.json whole.  No output file under restricted/ is opened.
A=NDPNet-T1-REHEARSAL-r08
R=/home/thsxw/cl1330_ndp_t1_$A
echo "== $A"
ls -la "$R/admin" | awk 'NR>1{print "ADMIN", $5, $9}'
/usr/bin/python3 -I -B - "$R" <<'PY'
import json, sys
from pathlib import Path
R = Path(sys.argv[1])
r = json.loads((R / 'admin/result.json').read_text(encoding='utf-8'))
print('KEYS', sorted(r))
for k in ('attempt', 'mode', 'status', 'cpus', 'journal', 'spent', 'seed_peaks', 'timing', 'out_bytes', 'journal_bytes',
          'peak_bytes'):
    print('F', k, json.dumps(r.get(k), sort_keys=True))
j = r.get('judge') or {}
print('JUDGE ok', j.get('ok'), 'lines', len(j.get('lines') or []))
for k in ('flags_log', 'fde_log', 'win_log', 'seal_log', 'watched_imported_again'):
    print('LEN', k, len(r.get(k) or []))
print('SEAL_LOG', json.dumps([[str(x[0])[:12], str(x[1])[:40]] for x in r.get('seal_log') or []]))
for name, size in sorted((r.get('out_files') or {}).items()):
    print('OUT', size, name)
KEEP = ('cpus', 'policy_threads', 'policy_budgets', 'kernel_bytes', 'timing_steps', 'inventory')
STAGES = ('seed start', 'policies start', 'policies end', 'seed scored', 'seed private', 'seed written')
for line in (R / 'admin/log.jsonl').read_text(encoding='utf-8').splitlines():
    d = json.loads(line)
    if d.get('t') in ('settings', 'configured'):
        print('LOG', d['t'], json.dumps({k: d[k] for k in KEEP if k in d}, sort_keys=True))
    elif d.get('t') in STAGES:
        print('PROG', json.dumps({k: d.get(k) for k in ('t', 'seed', 'at_ns', 'seconds', 'VmHWM')}, sort_keys=True))
print('EXIT', (R / 'admin/exit.json').read_text(encoding='utf-8').strip())
PY
date '+DATE %F %T %z'
