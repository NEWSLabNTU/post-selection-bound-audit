"""answer41 given without -B, on a copy of the program folder; then the program's own check of its folder."""
from common_t import *
O = out_dir('t2')
Q = HERE.parents[2] / 'first_read_final'
code = O / 'code'
shutil.copytree(Q / 'code', code)
sys.path.insert(0, str(Q / 'code'))
import release41
r = cut(O, 'C_again_03', 'run', drop_seeds('20261007', '20261008') + ('EXIT_20261006', 'HANDED_20261006', 'CHECK_20261006', 'STATE_20261006_02', 'STATE_20261006_03', 'ORDER_'))
d = J(r / 'admin/RELEASE.json')
d['code_root'] = str(code)
(r / 'admin/RELEASE.json').write_bytes(json.dumps(d).encode())
print('files of the program before:', len(release41.tree(code)))
env = {k: v for k, v in os.environ.items() if k != 'PYTHONDONTWRITEBYTECODE'}
for flags in (['-B'], []):
    for q in (r / 'orders').glob('*'):
        q.rename(O / ('order_' + str(len(flags))))
    p = subprocess.run([PY, *flags, '-s', str(HERE / 'w/answer41.py'), str(r), 'HOLD_20261006_01.json', 'stage', 'session'], capture_output=True, text=True, env=env)
    print('answer41', flags, 'exit', p.returncode, p.stdout[:60], p.stderr[-200:])
    print('   __pycache__ in the program folder:', [x.name for x in (code / '__pycache__').iterdir()] if (code / '__pycache__').exists() else None)
    try:
        print('   the check of the folder at every start:', len(release41.tree(code)), 'files, as before')
    except release41.Refused as e:
        print('   the check of the folder at every start: refused,', e)
