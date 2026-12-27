"""NDPNet's projection program, projected.py 5fb6d2b0 with the registered dev35 files, on made-up seeds of kind 'six'.
Import in a process of its own: it uses the same module names as projection33."""
import ast
import sys

import made33 as d
import numpy as np

T = d.T5 / 'cl436_womd_reader_implementation/k31_cl1027/cl1114_h/projection'
M = d.T5 / 'cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py'
assert d.H((T / 'projected.py').read_bytes()) == '5fb6d2b0e44c24f52a04f8379b9ab6295a93704f58df239fdfcebc418a28c3e1'
assert d.H(M.read_bytes()) == '267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e'
sys.path.insert(0, str(T))
import projected
import cl240_core
import cl247_core


def theirs(seed, large, good, pairs, certificate=False):
    """The projection, then item 12b. certificate: item 12b on arm C's trajectories."""
    scenes, actions, targets, speeds, history = [], [], [], [], []
    for i in range(d.n):
        m, raw, y, cv, _ = d.window(seed, i, large, good, 'six')
        if certificate:
            raw = d.certificate(seed, i, raw)
        q, kinds = raw['traj'][:, :6].astype(np.float64), np.array([t[0] for t in m.physical])
        top = raw['top1'].astype(int)
        scenes.append(dict(id=m.sid, slots=m.slots, outside=m.outs, top1=top.tolist(), donor_indices=pairs[i]))
        actions.append(dict(M6=q[0], deletion6=q[kinds == 1], replacement6=q[kinds == 2], kind=kinds, k0=top[0],
                            Y=q[np.arange(len(q)), top]))
        targets.append(y)
        speeds.append(m.history['s0_obj_trajs'][0, 20, 35])
        history.append(m.history)
    code = next(x for x in ast.parse(M.read_text('utf-8')).body if isinstance(x, ast.FunctionDef) and x.name == 'profiles')
    space = dict(np=np, draws=projected.draws, profile=cl247_core, r=d.NS(C=cl240_core))
    exec(compile(ast.Module([code], []), 'main.py: profiles', 'exec'), space)
    return (None if certificate else projected.seed('NDPNet', seed, scenes, actions, targets, speeds),
            space['profiles'](history, actions, targets, speeds, d.draws))
