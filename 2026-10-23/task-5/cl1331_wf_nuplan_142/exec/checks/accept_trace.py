"""PC. W5 direct evidence, criteria written before the traced forward started. usage: python accept_trace.py
Pass criterion given by the coordinator on 2026-12-25: the system-call record has no opened .pkl list and no opened h5 file.
Rows marked INFO are printed for reading and decide nothing."""
import json, sys
from pathlib import Path
EXEC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(EXEC / 'prog'))
import pump
P = pump.Pump(EXEC / 'walk/walk03/pump_r3.json')
R, PY, F = P.c['root']['142'], P.c['python']['142'], '/tmp3/thsxw_wf/wf1206'
S, bad = 's20261006', 0


def ask(script, args, seconds):
    code = (EXEC / 'checks' / script).read_bytes().hex()
    code = '\n'.join(code[i:i + 4000] for i in range(0, len(code), 4000))
    return P.ask('142', "P=$(xxd -r -p <<'PYEND'\n%s\nPYEND\n)\nCUDA_VISIBLE_DEVICES= %s -I -B -c \"$P\" %s 2>&1 | tail -n 5\n" % (code, PY, args), script[:-3], seconds)


def row(name, ok, seen=''):
    global bad
    bad += not ok
    print('PASS' if ok else 'FAIL', name, seen, flush=True)


neg = json.loads([x[5:] for x in (EXEC / 'records/w5trace/trace_pre.txt').read_text('utf-8').splitlines() if x.startswith('JSON {')][0])['judge']
names = ' '.join(neg['named_list_or_h5'])
row('must-catch: h5 by name, h5 through a neutral link, .pkl by name', all(x in names for x in ('neg/scene.h5 ->', 'neg/neutral_link ->', 'neg/file_list.pkl ->')))
row('must-catch: h5 bytes under a neutral file name', any(x.endswith('neg/neutral.dat') for x in neg['hdf5_bytes']))
t = ask('trace_side.py', 'forward %s/w5trace/forward %s %s' % (R, R, F), 300)
(EXEC / 'records/w5trace/forward_side.json').write_text(json.dumps(t, indent=1, sort_keys=True), encoding='utf-8')
d = ask('side.py', '%s dev %s' % (R, S), 300)
(EXEC / 'records/w5trace/dev_side.json').write_text(json.dumps(d, indent=1, sort_keys=True), encoding='utf-8')
x = P.show('142', S)
j = t['judge']
row('forward 06 finished: exit 0 and done', x['exit'] is not None and x['exit']['exit'] == 0 and x['done'])
row('runner of 06 started once inside the trace, 07 and 08 not started', t['runner_started'] == 1 and t['other_forwards_started'] == 0)
row('every process and thread has a closed trace file', t['trace']['files'] == t['trace']['ended'] > 0, t['trace']['files'])
row('no trace line that the reader did not understand', t['trace']['other'] == [], t['trace']['other'])
row('no open by handle and no io_uring, which would hide names', t['handles'] == [])
row('trace has every absolute path of the Python hook', t['hook']['not_in_trace_count'] == 0 and t['hook']['absolute'] > 0, t['hook'])
row('all 100 cache windows and 100 ledger windows are in the trace', t['cache_shards'] == 100 and t['ledger_shards'] >= 100, [t['cache_shards'], t['ledger_shards']])
row('h5py was loaded, the case W5 asks about', t['hook']['h5py'] is True)
inv = json.loads((EXEC / 'walk/walk03/inventory.json').read_text())['142']['sources']
row('forward142.py is the bound source', t['forward142_sha256'] == inv['forward142.py'])
row('predictions equal the archive bit for bit, 100 windows', d['diff'] == {} and d['windows'] == 100 and bool(d['must_fail_one_bit']), d['actions'])
row('W5: no .pkl list and no h5 opened, by asked and by resolved name', j['named_list_or_h5'] == [], j['named_list_or_h5'])
row('W5: no opened file has HDF5 bytes, whatever its name', j['hdf5_bytes'] == [], j['hdf5_bytes'])
for k in ('tried_list_or_h5', 'starts_like_pickle', 'refused_not_library_text', 'gone_or_unreadable', 'regular_files_read_back'):
    print('INFO', k, j[k])
for k in ('programs', 'against_formal_06', 'outside_libraries'):
    print('INFO', k, json.dumps(t[k], indent=1))
print('RESULT', 'FAIL' if bad else 'PASS')
sys.exit(bool(bad))
