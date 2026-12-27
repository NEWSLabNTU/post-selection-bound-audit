# Read-only look at the fault record of the NDPNet T1 first read, attempt NDPNet-CL1330-T1-a01 (research 11, 2026-12-25).
# The run ended at 08:32:39 with result status=fault, rc 1, after joint_start (08:31:54).  Prints from admin/result.json
# only: status, stage, error type; error_text and the trace with every digit masked as '#', except the trace's
# 'File "...", line N, in f' location lines, printed whole; journal, spent, fetched, consumers; the lengths of the
# flags/fde/win/seal logs and the first field of each fde_log entry (masked); seed_peaks; judge ok and line count, the
# lines themselves only when they are the program's fixed no-file / raised texts; out_files names and sizes; byte totals;
# label_guard; tables29 identity; imports during once.  Also lists restricted/ names, sizes and times (no content) and
# the root's admin/ names and sizes.  Writes nothing, signals nothing.
set -u
A=NDPNet-CL1330-T1-a01
R=/home/thsxw/cl1330_ndp_t1_$A
say() { echo "$(date '+%F %T') $*"; }
say "FAULT start $A"
ls -l --time-style=+%F_%T "$R/admin" | awk 'NR > 1 {print "  ADMIN", $5, $6, $7}'
say "RESTRICTED_LIST"
find "$R/restricted" -printf '  %y %s %TY-%Tm-%Td_%TH:%TM:%.2TS %P\n' 2>&1 | sort -k5 | head -80
say "RESULT_FIELDS"
/usr/bin/python3 -I -B - "$R/admin/result.json" <<'PY'
import json, re, sys
r = json.load(open(sys.argv[1], encoding='utf-8'))
m = lambda s: re.sub(r'\d', '#', str(s))
loc = re.compile(r'^\s*File "[^"]+", line \d+, in \S+$')
print('  keys', sorted(r))
for k in ('status', 'stage', 'error'):
    print('  %s %s' % (k, r.get(k)))
print('  error_text_masked', m(r.get('error_text')))
for line in r.get('trace') or []:
    print('  TRACE', line if loc.match(line) else m(line))
for k in ('journal', 'spent', 'fetched', 'consumers', 'seed_peaks', 'out_bytes', 'journal_bytes', 'peak_bytes',
          'label_guard', 'tables29_before', 'tables29_after', 'imports_during_once', 'watched_imported_again', 'timing'):
    print('  %s %s' % (k, r.get(k)))
for k in ('flags_log', 'fde_log', 'win_log', 'seal_log'):
    v = r.get(k) or []
    print('  %s entries %d' % (k, len(v)))
for e in r.get('fde_log') or []:
    print('  FDE_LOG_FIRST', m(e[0]) if e else '')
j = r.get('judge') or {}
lines = j.get('lines') or []
fixed = all(x == 'no joint.json' or x.startswith('judge raised') for x in lines)
print('  judge ok', j.get('ok'), 'lines', len(lines), lines if fixed else '(not printed)')
for name, size in sorted((r.get('out_files') or {}).items()):
    print('  OUT', size, name)
PY
say "FAULT end"
