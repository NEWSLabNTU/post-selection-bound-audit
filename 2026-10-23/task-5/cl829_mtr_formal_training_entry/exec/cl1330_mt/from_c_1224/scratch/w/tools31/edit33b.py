"""made33.py from made32.py: exact replacements."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
t = (F / 'made32.py').read_text('utf-8')
for a, b in (
('"""Made-up data for supplement 02. Extends made31.py (unchanged)', '"""Made-up data for supplement 02 and reply 03. Supersedes made32.py (kept): the stream carries the usability gate\'s own\nconstant velocity, two windows have gaps where it differs from the registered one of item 12b, stored probabilities\nof kind raw do not sum to exactly one, and arm C has its own trajectories and probabilities.\nExtends made31.py (unchanged)'),
('def window(seed, i, large, good, kind=\'raw\'):\n', '''def gate_cv(xy, seen):
    """The gate's rule (dev35 scorer/reference_predictors.py cv_state): latest consecutive valid pair, from frame 20."""
    for j in range(20, 0, -1):
        if seen[j] and seen[j - 1]:
            return xy[20] + (xy[j] - xy[j - 1]) / .1 * TIME[:, None]
    return None


def window(seed, i, large, good, kind='raw'):
'''),
('    if i == n - 1:\n', '    if i == 7:\n        seen[0, 19] = False                              # two rules for constant velocity give two answers\n    if i == 8:\n        seen[0, :18] = seen[0, 19] = False               # frames 18 and 20 only: the gate has none, item 12b has one\n    if i == n - 1:\n'),
('    cv = cl247_core.cv_pred(h[0, :, :2], seen[0])\n', '    cv = gate_cv(h[0, :, :2], seen[0])\n'),
('        if i == n - 2:\n', '        if i in (n - 2, n - 3):\n'),
('    p /= p.sum(1)[:, None]\n', "    p /= p.sum(1)[:, None]\n    if kind == 'raw':\n        p *= 1 + (4e-7, -4e-7)[i % 2]                    # inside the reader's 1e-6\n"),
('''            q = a['traj'].copy()
            if seed == SEEDS[-1]:
                q[0, :, :, 0] += .008
            yield m, dict(a, traj=q, kept_traj=q[np.arange(len(q))[:, None], a['kept_ids']])
''', '''            yield m, certificate(seed, m.superset_index, a)
'''),
('def seed_inputs(seed, large, good, reads', '''def certificate(seed, i, a):
    """Arm C of one window: small own differences in coordinates and probabilities."""
    rng = np.random.default_rng([seed, i, 33])
    q, p = a['traj'].copy(), a['probs'] * (1 + 1e-3 * rng.random(a['probs'].shape))
    q += (.002 * rng.normal(size=q.shape)).astype(np.float32)
    if seed == SEEDS[-1]:
        q[0, :, :, 0] += .008
    p /= p.sum(1)[:, None]
    return dict(a, traj=q, kept_traj=q[np.arange(len(q))[:, None], a['kept_ids']], probs=p, top1=p.argmax(1).astype(np.int16))


def seed_inputs(seed, large, good, reads'''),
):
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
(F / 'made33.py').write_text(t, 'utf-8', newline='\n')
