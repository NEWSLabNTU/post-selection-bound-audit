"""Check quoted text against cited file:line in every row file. Opens only the named papers and the program files."""
import json
import re
from pathlib import Path

STOPS = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/stops')
CODE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_s_donor/code')
T5 = Path('D:/Codex/2026-10-23/task-5')
PAPERS = {
    'REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md': T5 / 'cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md',
    'WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md': T5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md',
    'CONTEXT.md': STOPS / 'CONTEXT.md',
}
for d in ('cl_mainline_mtr_first_read_20261224', 'cl_mainline_signatures_20261224'):
    for p in (T5 / d).iterdir():
        PAPERS[p.name] = p
for p in (CODE / 'projection_sign').rglob('*'):
    if p.is_file() and p.suffix in ('.md', '.json', '.txt', '.py'):
        PAPERS.setdefault(p.name, p)
LINES = {}


def lines(name):
    if name in LINES:
        return LINES[name]
    p = CODE / name
    if not p.is_file():
        p = PAPERS.get(name.split('/')[-1])
    if p is None:
        hits = [q for q in (CODE / 'fit29' / name, CODE / 'primary_local' / name, CODE / 'projection_sign' / name) if q.is_file()]
        p = hits[0] if hits else None
    LINES[name] = p.read_text(encoding='utf-8').splitlines() if p else None
    return LINES[name]


CITE = re.compile(r'([A-Za-z0-9_./:\\-]*[A-Za-z0-9_]+\.(?:md|py|txt|json|tsv)):(\d+)(?:-(\d+))?\s*(?:条件第 \d 条\s*)?[“"「]([^”"」]+)[”"」]')
norm = lambda s: re.sub(r'[\s`*]+', '', s)
n = bad = 0
for area in 'ABCDEF':
    for x in json.loads((STOPS / 'rows' / (area + '.json')).read_text(encoding='utf-8')):
        for field, v in x.items():
            if not isinstance(v, str):
                continue
            for m in CITE.finditer(v):
                name, a, b, q = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2)), m.group(4)
                name = name.replace('\\', '/')
                name = name.split('code/')[-1]
                t = lines(name)
                if t is None:
                    t = lines(name.split('/')[-1])
                n += 1
                if t is None:
                    print(x['id'], field, 'NOFILE', name, a, q[:80])
                    continue
                have = norm(''.join(t[a - 1:b]))
                parts = [norm(z) for z in re.split(r'\.\.\.|…', q) if norm(z)]
                if not all(z in have for z in parts):
                    bad += 1
                    full = norm(''.join(t))
                    where = []
                    for z in parts:
                        k = full.find(z)
                        if k >= 0:
                            c = 0
                            for i, l in enumerate(t, 1):
                                c += len(norm(l))
                                if c > k:
                                    where.append(i)
                                    break
                        else:
                            where.append(None)
                    print(x['id'], field, name, '%d-%d' % (a, b), 'QUOTE', q[:140], '| found at', where)
print(n, 'quoted citations looked at;', bad, 'not at the line')
