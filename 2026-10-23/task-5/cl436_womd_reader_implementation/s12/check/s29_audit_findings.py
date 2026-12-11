"""CL436: re-derive from the files every audit finding that the correction cites. Read-only; nothing remote, no real data.

Expectations, written before the run:
P  the host modules on the arms path are byte for byte the same in dev32 and dev33; the runner, the timing wrapper and
   lib11 deployed with dev32 are the files read here.
M  memory evidence: in the stored joint of the small pre-run the sampled maximum exceeds both high-water figures, so the
   high-water mark is not an exact bound; phase parsing is all or nothing, so a missing later end loses the arms phase.
C  return code: the 12 GiB stop gives rc 1 and category unexpected_ResourceStop; other exceptions also give rc 1; a
   failed read of VmRSS passes; m_run itself ends 0 after a seed failed, and the master halts only at the next check.
G  what the limit and the budget bind: the budget is compared with MemAvailable only; the joint can govern it; chunk and
   budget are outside the manifest's input comparison; provider paths are put first after the manifest check; the noise
   stage has no guard; cl290_run has no importer.
S  stand-in facts named as limits: uniform speeds, chunk 64, two native failures.
Not shown: kernel accounting, external modules, real inputs, any failure actually happening.
"""
import hashlib
import importlib
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True
S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
D = S / 'stage/dev33'
D32 = R / 's10/stage/dev32'
n = failed = 0


def ok(cond, what):
    global n, failed
    n += 1
    failed += not cond
    print(('ok   ' if cond else 'FAIL ') + what)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def at(rel, line, part, what, base=R):
    lines = (base / rel).read_text(encoding='utf-8').split('\n')
    ok(line <= len(lines) and part in lines[line - 1], '%s | %s:%d %r' % (what, rel, line, part[:90]))


# P
for rel in ('womdr/arms.py', 'womdr/seed_main.py', 'womdr/entry.py', 'womdr/hooks.py', 'womdr/environment.py',
            'womdr/release.py', 'womdr/provider.py', 'womdr/noise.py', 'cl298/cl298_core.py', 'cl298/cl259_core.py'):
    ok(sha(D / rel) == sha(D32 / rel), 'P dev32 and dev33 equal: %s' % rel)
table = (R / 's11/records/T00_TEST_SCRIPTS.txt').read_text(encoding='utf-8')
for name in ('m_run.py', 'm_timed.py', 'lib11.py'):
    ok('| %s | %s' % (name, sha(R / 's11/tests' / name)) in table, 'P deployed with dev32: %s' % name)

# M
sys.path[:0] = [str(R / 's11/tests'), str(R / 's10/tests')]
lib11 = importlib.import_module('lib11')
text = (S / 'records/SSH_r11_memory_state.txt').read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
doc, _ = json.JSONDecoder().raw_decode(text[text.index('{\n "address_space_limit"'):])
j = doc['steps']['joint']
ok(j['sampled_peak'] - j['maxrss'] == 2318336 and j['sampled_peak'] > j['phases']['process']['peak_upper'],
   'M joint: sampled %d above maxrss %d and above the process high-water mark' % (j['sampled_peak'], j['maxrss']))
m = [('begin', 'process', 1.0), ('begin', 'arms.run', 2.0), ('end', 'arms.run', 3.0)]
try:
    lib11.phases([dict(event=e, name=k, t=t, rss=1, hwm=1) for e, k, t in m], [], [])
    lost = False
except ValueError:
    lost = True
ok(lost, 'M a completed arms phase is dropped when the process mark has no end')
at('s11/tests/m_run.py', 63, 'print(json.dumps({step: one}', 'M second copy of each step, in out/formal_run.txt')
at('s11/tests/m_timed.py', 34, "mark('end', name)", 'M the end mark is written on a raise too (finally at 33)')

# C
sys.path.insert(0, str(D))
W = importlib.import_module('womdr.writers')
E = importlib.import_module('womdr.entry')


class ResourceStop(RuntimeError):                          # same name and base as cl298_core.py:42
    pass


class NoWrite:
    def json(self, *a):
        pass


for exc, want in ((ResourceStop('x'), 'unexpected_ResourceStop'), (MemoryError(), 'unexpected_MemoryError'),
                  (ValueError(), 'unexpected_ValueError')):
    rec = W.stop_record(NoWrite(), 'arms', exc)
    rc = E.return_code({'state': 'stopped', 'stop': rec, 'unexpected': True})
    ok(rec['category'] == want and rec['stage'] == 'arms' and rc == 1, 'C %s gives rc %d' % (want, rc))
at('cl298/cl298_core.py', 42, 'class ResourceStop(RuntimeError)', 'C the stop is not a registered Stop', D)
at('cl298/cl298_core.py', 64, 'if g is not None and g > RSS_LIMIT_GB', 'C an unreadable value passes', D)
at('womdr/seed_main.py', 337, "'unexpected': not isinstance(e, Stop)", 'C unexpected means rc 1', D)
run = (R / 's11/tests/m_run.py').read_text(encoding='utf-8')
ok('sys.exit' not in run and 'raise SystemExit' not in run, 'C m_run has no exit code of its own')
at('s11/tests/m_run.py', 65, 'break', 'C m_run only stops the loop after a failed seed')
at('s11/remote/master11.sh', 51, 'step formal_check', 'C the halt comes at the next check')
at('s12/remote/master33.sh', 51, 'return 1', 'C a dev32 STOP means no dev33 formal run')

# G
at('womdr/environment.py', 99, 'if mem_available() < ram', 'G the budget only meets MemAvailable', D)
g = 1 << 30
ok(lib11.budget([g], 3 * g, 0, 0)['ram_bytes'] == 4 * g, 'G the joint alone can set the single budget of every seed')
ok(lib11.budget([11 * g], g, 0, 0)['ram_bytes'] > 12 * g, 'G the proposed budget can exceed 12 GiB')
at('s12/tests/t33_check11.py', 268, "return max(rec[step]['maxrss'], rec[step]['phases']['process']['peak_upper'])",
   'G the budget peak does not use sampled_peak')
REL = importlib.import_module('womdr.release')
ok(REL.cfg_inputs({'chunk': 64, 'budget': {'ram_bytes': 1, 'disk_bytes': 1}}) == {},
   'G chunk and budget are absent from the compared inputs')
at('womdr/seed_main.py', 162, 'REL.match_manifest', 'G manifest first', D)
at('womdr/seed_main.py', 168, 'select_provider', 'G provider after it', D)
at('womdr/provider.py', 251, 'sys.path.insert(0, code)', 'G provider directory put first', D)
at('womdr/seed_main.py', 111,"W.seed_state(seed, 'preflight')", 'G a seed is marked before its own read', D)
ok('rss_check' not in (D / 'womdr/noise.py').read_text(encoding='utf-8'), 'G no memory guard in the noise stage')
bad = [p.name for p in sorted(D.rglob('*.py'))
       if re.search(r'^\s*(import|from)\s+[^#\n]*cl290_run', p.read_text(encoding='utf-8'), re.M)]
ok(not bad, 'G no importer of cl290_run in the package %r' % bad)

# S
at('s11/tests/m_cohort.py', 20, 'uniform(0.0, 12.0', 'S uniform speeds')
at('s11/tests/t11_cohort.py', 771, "'chunk': 64", 'S chunk 64')
at('s11/tests/t11_cohort.py', 544, 'native_failures=2', 'S two native failures')
at('cl298/cl259_core.py', 29, "N_ARMS = ('N1', 'N2', 'N3', 'N4', 'N5', 'N6')", 'S six N arms', D)
print('## audit findings re-derived: compared %d, failed %d' % (n, failed))
sys.exit(1 if failed else 0)
