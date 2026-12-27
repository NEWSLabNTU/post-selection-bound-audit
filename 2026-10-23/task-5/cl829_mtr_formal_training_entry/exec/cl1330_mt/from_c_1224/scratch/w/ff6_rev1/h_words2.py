"""Do the words written in the records describe the numbers beside them? C journal fixed columns, chosen input, cv_mm; C_product;
F_statistics arms and S_choice. All rebuilt from the generator and the saved corrections."""
import json, sys
from pathlib import Path
HERE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
FF6 = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff6')
sys.path.insert(0, str(HERE))
import made35 as d
import numpy as np
from d_tools import journal, record
J = lambda p, y: 1000 * np.sqrt(((p - y) ** 2).sum(-1)).mean()
for f, seed in (('s06', 20261006), ('s07', 20261007), ('s08', 20261008)):
    t = json.loads((FF6 / f / 'test_only.json').read_text('utf-8'))
    h, rows = journal(FF6 / f / 'C'); hf, frows = journal(FF6 / f / 'F')
    ph, prod = record(FF6 / f / 'C_product'); sh, st = record(FF6 / f / 'F_statistics')
    fp, fv = record(FF6 / f / 'F_product')
    w = dict(fixed=0., cv=0., base=0., S=0., N6=0., errors=0.); sel = True
    for i, (r, x, o) in enumerate(rows):
        m, raw, y, cv, _ = d.window(seed, i, 6, True, 'raw')
        c, q = np.array(t['calibration'][i]), np.array(t['n6'][i])
        S, N, k = t['acted']['S'][i], t['acted']['N6'][i], t['s_choice'][i]
        rep = [a for a, z in enumerate(m.physical) if z[0] == 2]
        a = rep[k] if S else 0
        def five(raw):
            p = raw['traj'][np.arange(len(raw['probs'])), raw['probs'].argmax(1)].astype(float)
            return [J(p[0] - c, y), J(p[0] - c - q * N, y), J(p[a] - c, y), J(p[0], y), J(p[0] - .007, y)]
        v, u = five(d.certificate(seed, i, raw)), five(raw)
        w.setdefault('cols', np.zeros(5)); w['cols'] = np.maximum(w['cols'], np.abs(np.array(v) - r['fixed'])); w['fixed'] = max(w['fixed'], np.abs(np.array(v) - r['fixed']).max(), np.abs(np.array(v) - prod['locked'][i]).max())
        sel &= r['selected'] == a and frows[i][0]['selected'] is None and frows[i][0]['fixed'] is None
        want = None if cv is None else J(cv, y)
        sel &= (r['cv_mm'] is None) == (want is None) and r['cv_mm'] == frows[i][0]['cv_mm']
        if want is not None: w['cv'] = max(w['cv'], abs(want - r['cv_mm']))
        w['base'] = max(w['base'], abs(st['baseline'][i] - (u[3] - u[0]))); w['N6'] = max(w['N6'], abs(st['N6|F0'][i] - (u[3] - u[1])))
        w['S'] = max(w['S'], abs(st['S|F0'][i] - (u[3] - u[2]))); w['errors'] = max(w['errors'], abs(fv['errors'][i] - u[3]))
    print(f, h['fixed_columns'], '| largest differences mm', {k: str(v) for k, v in w.items()}, '| selected, cv_mm and nulls as described', sel,
          '| S_choice', np.array_equal(st['S_choice'], t['s_choice']), '|', sh['arms'])
