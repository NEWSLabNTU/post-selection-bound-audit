"""NAMES36.txt: every name that the programs under test write into a record or a member, for closed() of check_extra36.py.
Taken from complete made-up runs (good, refused, faulty, small cells), plus the names below, which the code writes only in
cases those runs do not reach. Usage: make_names36.py <folder of a finished drive35/drive36 run>"""
import json
import re
import sys
from pathlib import Path

MORE = dict(F_product=['nonfinite', 'absent'],                     # fields31.plain; executed29 when the share cannot be formed
            F_projection=['suppressed_small_cell', 'label'], F_endpoint=['suppressed_small_cell'],
            projection=['suppressed_small_cell', 'label'], endpoint=['suppressed_small_cell', 'seeds'],
            statistics=['nonfinite', 'joint_failure', 'absent'])
MEMBERS = dict(projection='MTR_F_PROJECTION_PRIVATE.json', profile='MTR_F_PROFILE_PRIVATE.json',
               endpoint='MTR_F_ENDPOINT_PRIVATE.json', statistics='MTR_F_STATISTICS_PRIVATE.json')
RECORD = re.compile(r'(F_product|F_statistics|F_projection|F_profile|F_endpoint|C_product|C_profile)(_\d+)?')
names = {k: set(v) for k, v in MORE.items()}


def walk(kind, x, at=''):
    if isinstance(x, dict):
        for k, v in x.items():
            if not at.endswith('suppressed'):
                names.setdefault(kind, set()).add(k)
            walk(kind, v, at + '/' + k)
    elif isinstance(x, list):
        for v in x:
            walk(kind, v, at)


data = Path(sys.argv[1])
for p in sorted(data.glob('*/*')) + sorted(data.glob('[sx]0*/later/*')):
    m = RECORD.fullmatch(p.name)
    if m and (p.parent.name + p.parent.parent.name).count('records') == 0:
        try:
            walk(m[1], json.loads(p.read_bytes().partition(b'\n')[0]))
        except ValueError:
            pass                                                   # the partial file of a refused write
for folder in [data / 'jointA/aggregate', data / 'jointB/aggregate'] + sorted(data.glob('refuse/[124]*')):
    for kind, name in MEMBERS.items():
        p = next((q / name for q in (folder, folder / 'aggregate') if (q / name).exists()), None)
        if p:
            walk(kind, json.loads(p.read_bytes()))
lines = ['%s\t%s' % (k, x) for k in sorted(names) for x in sorted(names[k])]
(Path(__file__).resolve().parent / 'NAMES36.txt').write_text('\n'.join(lines) + '\n', 'utf-8', newline='\n')
print({k: len(v) for k, v in names.items()})
