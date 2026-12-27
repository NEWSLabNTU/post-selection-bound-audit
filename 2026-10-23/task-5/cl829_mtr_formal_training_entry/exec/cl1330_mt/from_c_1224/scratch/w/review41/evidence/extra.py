"""More scenarios for the present programs, through run41.scenario() with other entries, and releases with other fields.
Usage: extra.py <name>"""
import json, sys, time, types
from pathlib import Path
W = Path(__file__).resolve().parent
TOP = W.parents[1]
READY = TOP / 'run41/v2'
Q = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else W / 'snap/first_read_parent'
sys.modules['varied41'] = types.ModuleType('varied41')
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import run41
run41.data = lambda base, gates: json.loads((READY / ('varied_' + gates) / 'parts.json').read_bytes())
SCI = dict(tolerance=[1e-8, 1e-9], cv_rule='last_two_valid', annotation_absent='empty_set')
X = {
    # name: the row of run41.SCENARIOS, other fields of the release, a spare root
    'tol0': (('ppp', {}, {'20261006': ['stage', 'stage', 'end']}, 20, None, [3, 0, 0], None, None), dict(science=dict(SCI, tolerance=[0., 1e-9])), False),
    'spare': (('ppp', {'seed_20261006': ['write:F_product:2', 'paths_stream', 'write:F_acted:4'], 'seed_20261007': ['write:C_product:4', 'cert_stream']}, {}, 0, [0, 0, 0], [0, 0, 0], [3, 3, 1], (0, 2)), {}, True),
    'pair': (('ppp', {}, {}, 0, [0, 0, 0], [0, 0, 0], [1, 1, 1], (0, 2)), dict(science=dict(SCI, cv_rule='latest_consecutive_pair')), False),
    'accept': (('ppp', {'seed_20261006': ['refuse:1'], 'seed_20261007': ['C_shard', 'refuse:1'], 'seed_20261008': ['refuse:2']}, {'20261006': ['accept'], '20261007': ['accept'], '20261008': ['check', 'accept']}, 0, [1, 1, 1], [1, 1, 2], [1, 1, 1], (0, 2, 3)), {}, False),
    'open_end': (('ppp', {'seed_20261006': ['paths_stream', 'F_later']}, {'20261006': ['end']}, 20, None, [1, 0, 0], None, None), {}, False),
}
name = sys.argv[1]
row, more, spare = X[name]
run41.SCENARIOS[name] = row
right = run41.issue41.issue
def issue(folder, code_root, parts, **changes):
    changes['rehearsal'] = dict(changes['rehearsal'], root=str(TOP))
    changes.update(more)
    if spare:
        s = Path(changes['root']).parent / 'spare'
        s.mkdir(mode=0o700)
        changes['spare_root'] = str(s)
    return right(folder, code_root, parts, **changes)
run41.issue41.issue = issue
base = W / 'x'
base.mkdir(exist_ok=True)
t = time.time()
try:
    run41.scenario(base, name)
    end = ''
except Exception as e:
    end = 'driver stopped: %s %s' % (type(e).__name__, e)
print('RESULT extra %s: checks=%d failed=%d %s %.0f s' % (name, len(run41.LOG), run41.LOG.count(False), end, time.time() - t), flush=True)
