"""with_without49.py on made-up pairs of run folders: the records of plain_06 as the new version, the same without the two as the other version. Usage: e_with_without.py <new folder>"""
import json, os, shutil, subprocess, sys
from pathlib import Path
R = Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept')
RUN = Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\w\run41\v2\plain_06\root')
OUT = Path(sys.argv[1]).resolve(); OUT.mkdir()
SEEDS = (20261006, 20261007, 20261008)


def run(name, leave, joint=True):
    root = OUT / name / 'run' / 'root'; (root / 'admin').mkdir(parents=True)
    for s in SEEDS:
        f = root / ('records_%d' % s) / 'stage_01'; f.mkdir(parents=True)
        for p in (RUN / ('records_%d' % s) / 'stage_01').iterdir():
            if not leave(s, p.name):
                shutil.copy(p, f / p.name)
        (root / 'admin' / ('HANDED_%d.json' % s)).write_text(json.dumps(dict(folders=[str(f)])))
    if joint:
        shutil.copytree(RUN / 'joint' / 'a01', root / 'joint')
        (root / 'admin' / 'JOINT_step_01.json').write_text(json.dumps(dict(folder=str(root / 'joint'))))
    return OUT / name


two = ('F_gain', 'F_pick')
old = run('old', lambda s, k: k in two)
for name, leave in (('both there', lambda s, k: False), ('F_pick nowhere', lambda s, k: k == 'F_pick'), ('F_gain nowhere', lambda s, k: k == 'F_gain'),
                    ('only F_gain of one seed', lambda s, k: k in two and (s, k) != (20261006, 'F_gain')), ('neither', lambda s, k: k in two)):
    new = run(name.replace(' ', '_'), leave)
    p = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(R / 'rehearsal/with_without49.py'), str(new), str(old), 'run'], capture_output=True, text=True)
    print('%-26s exit %d | %s' % (name, p.returncode, p.stdout.split('\n')[0][:230]))
a, b = run('no_joint_new', lambda s, k: False, False), run('no_joint_old', lambda s, k: k in two, False)
p = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(R / 'rehearsal/with_without49.py'), str(a), str(b), 'run'], capture_output=True, text=True)
print('%-26s exit %d | %s' % ('no joint step in either', p.returncode, p.stdout.split('\n')[0][:230]))
