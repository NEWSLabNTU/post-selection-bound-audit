import sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/rehearsal')
import numpy as np, truths53 as t
print('SHAPE first, last', t.SHAPE[0], t.SHAPE[-1], 'mean', t.SHAPE.mean())
for ax, m in (('across', .45), ('across', .9), ('along', .9), ('along', .45)):
    e = np.stack([t.noise('before06', 'w%05d' % k, m, ax) for k in range(5858)])
    end = np.linalg.norm(e[:, -1], axis=1)
    mean = np.linalg.norm(e, axis=2).mean(1)
    print(ax, m, 'median end distance m %.3f' % np.median(end), '| share ending below metres %.3f' % (end < m).mean(), '| median mean distance mm %.0f' % (1000 * np.median(mean)),
          '| median |x| end %.3f |y| end %.3f' % tuple(np.median(np.abs(e[:, -1]), axis=0)))
x = json.load(open('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json', encoding='utf-8'))
for k in x:
    if k not in ('code', 'inputs', 'ledgers', 'tables'):
        print(k, '=', json.dumps(x[k], ensure_ascii=False)[:1500])
