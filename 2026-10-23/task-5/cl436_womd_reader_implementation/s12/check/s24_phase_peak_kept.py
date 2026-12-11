"""CL436, CL538 section 3: does RUN.json keep the largest sampled VmRSS inside a phase? Read-only; local files by name.

Expectations, written before the run:
A  lib11.phases, high-water mark rises inside the phase: two sample series with different maxima give the same record, so
   the in-phase sampled maximum is not recoverable from the record.
B  the mark does not rise: peak_lower is the largest of begin, end and the samples, a combined value.
C  the stored small pre-run (dev32, SSH record of r11): no phase field names a sampled maximum; the step keeps
   sampled_peak, which is of the whole process.
D  in that pre-run, arms.run of all three seeds is the rising case.
E  m_run.py and lib11.py of the dev33 run are the files read here (digest in the deployment table).
Not compared: any formal-scale output (none exists yet).
"""
import hashlib
import json
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(R / 's11/tests'), str(R / 's10/tests')]
import lib11  # noqa: E402

n = failed = 0


def ok(cond, what):
    global n, failed
    n += 1
    failed += not cond
    print(('ok   ' if cond else 'FAIL ') + what)


def one(hwm0, hwm1, inner):
    marks = [{'event': 'begin', 'name': 'arms.run', 't': 1.0, 'rss': 100, 'hwm': hwm0},
             {'event': 'end', 'name': 'arms.run', 't': 4.0, 'rss': 120, 'hwm': hwm1}]
    return lib11.phases(marks, [2.0, 3.0], inner)['arms.run']


a, b = one(100, 500, [200, 300]), one(100, 500, [400, 450])
ok(a == b, 'A two series, sampled maxima 300 and 450: identical records')
ok(300 not in a.values() and 450 not in b.values(), 'A neither maximum is in its record')
c = one(500, 500, [200, 300])
ok(c['peak_lower'] == 300 and not c['exact'], 'B mark not risen: the sample maximum is the lower value here')
d = one(500, 500, [90, 95])
ok(d['peak_lower'] == 120, 'B mark not risen: an end value above every sample replaces the sample maximum')

text = (S / 'records/SSH_r11_memory_state.txt').read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
doc, _ = json.JSONDecoder().raw_decode(text[text.index('{\n "address_space_limit"'):])
want = {'exact', 'peak_lower', 'peak_upper', 'rss_begin', 'rss_end', 'samples', 'seconds'}
keys = [set(p) for st in doc['steps'].values() for p in st['phases'].values()]
ok(all(k == want for k in keys), 'C %d stored phase records, each with exactly the seven fields %s' % (len(keys), sorted(want)))
ok(all('sampled_peak' in st for st in doc['steps'].values()), 'C sampled_peak is kept per process, %d steps' % len(doc['steps']))
for s in ('20261006', '20261007', '20261008'):
    p = doc['steps'][s]['phases']['arms.run']
    ok(p['exact'] and p['peak_lower'] == p['peak_upper'],
       'D seed %s arms.run: exact, both peak fields are the high-water mark %d' % (s, p['peak_upper']))
table = (S / 'records/T00_TEST_SCRIPTS.txt').read_text(encoding='utf-8')
for name in ('m_run.py', 'm_timed.py', 'lib11.py'):
    got = hashlib.sha256((R / 's11/tests' / name).read_bytes()).hexdigest()
    ok(re.search(r'\| %s \| %s' % (re.escape(name), got), table) is not None, 'E %s %s is the deployed one' % (name, got))
for step, st in doc['steps'].items():
    print('note %s | sampled_peak %d | maxrss %d | difference %d bytes' % (
        step, st['sampled_peak'], st['maxrss'], st['sampled_peak'] - st['maxrss']))
print('## what the phase records keep: compared %d, failed %d' % (n, failed))
sys.exit(1 if failed else 0)
