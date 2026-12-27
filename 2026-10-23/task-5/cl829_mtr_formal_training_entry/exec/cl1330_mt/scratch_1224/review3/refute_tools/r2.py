"""The proposed small changes tried on a copy of the tools: findings 1, 2, 4, 6, 10, 12, 13, 15; then the tools' own test."""
from common_t import *
import importlib
O = out_dir('r2')
W = O / 'w'
W.mkdir()
t = (HERE / 'w/look41.py').read_text('utf-8')
def sub(t, old, new):
    assert t.count(old) == 1, (t.count(old), old)
    return t.replace(old, new)
t = sub(t, "(sorted(a.glob('EXIT_%s_*.json' % s)) or [None])[-1]", "next((p for p in [a / starts[-1].name.replace('START', 'EXIT')] if p.exists()), None)")
t = sub(t, "return any(p.stat().st_mtime >= start.stat().st_mtime for p in a.glob('JOINT_step_*.json'))", "return any(p.stat().st_mtime >= start.stat().st_mtime and read(p)[0]['acceptance'] in (0, 2, 3) for p in a.glob('JOINT_step_*.json'))")
t = sub(t, "joint = any(a.glob('JOINT_step_*.json'))", "joint = any(read(p)[0]['acceptance'] in (0, 2, 3) for p in a.glob('JOINT_step_*.json'))")
t = sub(t, "codes += [5] * (there is False and not out.exists() and not over(a, p))",
        "lines += ['  it said ' + w for w in words(a / (name + '.out'))] * (there is False)\n            codes += [5] * (there is False and not out.exists() and not over(a, p) and not (a / ('START_%s_%02d.json' % (name[:-3], int(name[-2:]) + 1))).exists())")
(W / 'look41.py').write_text(t, 'utf-8')
u = (HERE / 'w/answer41.py').read_text('utf-8')
u = sub(u, "    from store41 import need, put, wire", "    sys.dont_write_bytecode = True\n    from store41 import need, put, wire")
u = sub(u, "need(who == 'owner' or word not in ('stage', 'finish') or", "need(who == 'owner' or")
(W / 'answer41.py').write_text(u, 'utf-8')
shutil.copy(HERE.parents[2] / 'first_read_final/watch/test_watch41.py', W / 'test_watch41.py')
sys.path.insert(0, str(W))
del sys.modules['look41']
import look41 as n
assert Path(n.__file__).parent == W
L78 = drop_seeds('20261007', '20261008')
def see(r, alive, *more):
    n.processes = lambda: alive
    lines, codes, _ = n.look(r, *more)
    return codes, lines
r = cut(O, 'review_03', 'A1', L78 + ('EXIT_20261006_02',)); os.utime(r / 'admin/HANDED_20261006.json')
print('1 just handed over', see(r, set())[0])
r = cut(O, 'plain_03', 'B2', ('EXIT_joint',))
p = r / 'admin/JOINT_step_01.json'
p.write_bytes(json.dumps(dict(J(p), acceptance=1)).encode())
print('2 joint refused, parent gone', see(r, set(), True)[0])
r = cut(O, 'review_03', 'H', L78 + ('EXIT_20261006', 'HANDED_', 'CHECK_20261006', 'STATE_20261006_02'))
print('10 closing at work', see(r, {argv(r, '20261006_02')})[0], 'and when it died as well', see(r, set())[0])
q = subprocess.run([PY, '-B', '-X', 'utf8', str(W / 'test_watch41.py'), str(BASE), str(O / 'tw')], capture_output=True, text=True, encoding='utf-8')
print('own test rc', q.returncode, q.stdout.strip().splitlines()[-1], [x for x in q.stdout.splitlines() if x.startswith('FAIL')], q.stderr[-300:])
