# Read-only administrative readback of the NDPNet T1 short-step chains r03 and r04 (research 11, 2026-12-23; SUPP01
# section 2 item 3, SUPP02 section 1).  Writes nothing.  From admin/result.json prints only administrative fields:
# status, journal, spent seeds, per-seed peaks, timing, out file sizes (names and bytes), journal bytes, peak bytes,
# the judge's pass flag and line count (not its lines), and the module logs' lengths.  No output file is opened.
for A in NDPNet-T1-REHEARSAL-r03 NDPNet-T1-REHEARSAL-r04; do
  R=/home/thsxw/cl1330_ndp_t1_$A
  echo "== $A"
  /usr/bin/python3 -I -B - "$R/admin/result.json" <<'PY'
import json, sys
r = json.load(open(sys.argv[1], encoding='utf-8'))
print('KEYS', sorted(r))
for k in ('attempt', 'mode', 'status', 'cpus', 'journal', 'spent', 'seed_peaks', 'timing', 'out_bytes', 'journal_bytes',
          'peak_bytes'):
    print('F', k, json.dumps(r.get(k), sort_keys=True))
j = r.get('judge') or {}
print('JUDGE ok', j.get('ok'), 'lines', len(j.get('lines') or []))
for k in ('flags_log', 'fde_log', 'win_log', 'watched_imported_again'):
    print('LEN', k, len(r.get(k) or []))
for name, size in sorted((r.get('out_files') or {}).items()):
    print('OUT', size, name)
PY
done
date '+DATE %F %T %z'
