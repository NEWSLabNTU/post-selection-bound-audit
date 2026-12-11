"""Probe: does native trajectory_filter (8eb457b6, line 1024-1025) mutate trajs in place?
Extracts the method source from the SHA-bound file via ast; synthetic data only."""
import ast, hashlib, sys, textwrap
import numpy as np
SRC = sys.argv[1]
assert hashlib.sha256(open(SRC, 'rb').read()).hexdigest() == '8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6'
tree = ast.parse(open(SRC, encoding='utf-8').read())
fn = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == 'trajectory_filter')
ns = {'np': np}
exec(compile(ast.Module([fn], []), SRC, 'exec'), ns)
tf = ns['trajectory_filter']
T = 81
def make():
    trajs = np.ones((3, T, 10), dtype=np.float64)
    summ = {'ego': {'type': 'VEHICLE', 'valid_length': T, 'track_length': T, 'moving_distance': 1.0},   # filtered (<2m)
            'car': {'type': 'VEHICLE', 'valid_length': T, 'track_length': T, 'moving_distance': 10.0},  # passes
            'ped': {'type': 'PEDESTRIAN', 'valid_length': T, 'track_length': T, 'moving_distance': 0.5}} # passes (non-vehicle)
    return {'track_infos': {'trajs': trajs}, 'current_time_index': 20, 'object_summary': summ}
d = make()
out = tf(None, d)
v = d['track_infos']['trajs'][:, -1, -1]
print('selected:', sorted(out))
print('last-frame validity after filter  ego/car/ped:', v.tolist())
