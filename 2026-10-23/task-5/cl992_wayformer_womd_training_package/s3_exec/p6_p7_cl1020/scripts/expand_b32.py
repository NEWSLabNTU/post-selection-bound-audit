"""Expand drafts/B32_draft.md: folder names, digests, line numbers found by their text (each must be unique)."""
import hashlib, re
from pathlib import Path
D = Path(__file__).resolve().parents[1]
T5 = D.parents[2]
P = r'T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020'
t = (D / 'drafts/B32_draft.md').read_text(encoding='utf-8')
t = t.replace('@R5', P + r'\records\REHEARSAL_P7G_05_console.txt').replace('@REC', P + r'\records').replace('@P', P)
t = t.replace('{{GATES}}', (D / 'drafts/B32_gates.md').read_text(encoding='utf-8').strip())
extra = (D / 'drafts/B32_gates_claims.txt').read_text(encoding='utf-8').strip()
if extra:
    t = t.replace('N01 | nocode', extra.replace('@REC', P + r'\records').replace('@P', P) + '\nN01 | nocode', 1)
out = []
for line in t.split('\n'):
    path = lambda: T5 / line.split(' | ')[2].strip()[3:].replace('\\', '/')
    m = re.search(r'\| @LINE:(.*?) \| contains', line)
    if m:
        rows = [i for i, x in enumerate(path().read_text(encoding='utf-8').splitlines(), 1) if m.group(1) in x]
        assert len(rows) == 1, (m.group(1), rows)
        line = line.replace('@LINE:' + m.group(1), str(rows[0]))
    if line.endswith('| @SHA'):
        line = line[:-4] + hashlib.sha256(path().read_bytes()).hexdigest()
    out.append(line)
(D / 'drafts/B32_expanded.md').write_bytes('\n'.join(out).encode())
