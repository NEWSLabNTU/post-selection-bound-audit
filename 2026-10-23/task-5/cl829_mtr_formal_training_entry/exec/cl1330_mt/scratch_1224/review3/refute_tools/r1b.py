"""Refutation checks beside the finder's own scripts."""
from common_t import *
import importlib._bootstrap_external as b, inspect, pathlib
O = out_dir('r1')
print('K1 how the importer treats a folder it may not write to')
T = (Path(inspect.__file__).parent / 'importlib/_bootstrap_external.py').read_text('utf-8'); src = T[T.index('def set_data(self, path, data, *, _mode'):][:1500]
try:
    print(src)
except Exception as e:
    print(e)
print('K2 Path.exists and an I/O error, version', sys.version.split()[0])
print(inspect.getsource(pathlib.Path.exists))
print('ignored', getattr(pathlib, '_IGNORED_ERRNOS', None))

L78 = drop_seeds('20261007', '20261008')
print('K3 first start alive and holding; a second start of the same seed was refused seed_is_running (EXIT_02 rc 10)')
r = cut(O, 'C_again_03', 'K3', L78 + ('EXIT_20261006', 'HANDED_20261006', 'CHECK_20261006', 'STATE_20261006_02', 'STATE_20261006_03', 'ORDER_'))
s1 = J(r / 'admin/START_20261006_01.json')
(r / 'admin/START_20261006_02.json').write_bytes(json.dumps(dict(s1, argv=s1['argv'], at='2026-12-24T01:51:15+0800')).encode())
(r / 'admin/EXIT_20261006_02.json').write_bytes(json.dumps(dict(at='2026-12-24T01:51:16+0800', rc=10, seconds=1, peak_mb=1)).encode())
(r / 'admin/20261006_02.out').write_bytes(json.dumps(dict(state='refused, nothing spent', category='seed_is_running')).encode() + b'\n')
look(r, {tuple(s1['argv'])})

print('K4 the proposed one-line change for finding 1: the EXIT of the newest START')
t = (HERE / 'w/look41.py').read_text('utf-8')
old = "(sorted(a.glob('EXIT_%s_*.json' % s)) or [None])[-1]"
new = "next((p for p in [a / starts[-1].name.replace('START', 'EXIT')] if p.exists()), None)"
assert t.count(old) == 1
(O / 'look_new.py').write_text(t.replace(old, new), 'utf-8')
sys.path.insert(0, str(O))
import look_new
look_new.processes = lambda: set()
for name, run, drop, young in (('A1', 'review_03', L78 + ('EXIT_20261006_02',), True), ('A1b', 'review_03', L78, False), ('A3', 'expires_03', L78 + ('EXIT_20261006_02',), False)):
    r = cut(O, run, name, drop)
    if name != 'A1b':
        os.utime(r / 'admin/HANDED_20261006.json', None if young else (1, 1))
    lines, codes, _ = look_new.look(r)
    print('  ', name, codes, [x[:200] for x in lines if 'EXIT rc 0' in x or 'no EXIT, because' in x])

print('K5 finding 2 with acceptance 1 and EXIT there (the parent alive to the end)')
r = cut(O, 'lasting_03', 'K5')
for p in sorted((r / 'admin').glob('*joint*')):
    print('  ', p.name, {k: v for k, v in J(p).items() if k in ('rc', 'acceptance')} if p.suffix == '.json' else '')
codes, lines = look(r, set(), True, ('20261006',), show=False)
print('  ', codes, [x for x in lines if 'joint' in x])
