"""Expand drafts/B28R2_draft.md; the observer console has \\r\\r\\n line ends, so a copy with plain line ends is cited (same text)."""
import hashlib, re
from pathlib import Path
D = Path(__file__).resolve().parents[1]
T5 = D.parents[2]
P = r'T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020'
lf = D / 'records/OBSERVE_SEG1X_console_LF.txt'
data = re.sub(rb'\r*\n', b'\n', (D / 'records/OBSERVE_SEG1X_console.txt').read_bytes())
if not lf.exists():
    lf.write_bytes(data)
assert lf.read_bytes() == data
t = (D / 'drafts/B28R2_draft.md').read_text(encoding='utf-8')
R = P + r'\records' + '\\'
for k, v in (('@B2', R + 'OBSERVE_SEG1X_console_LF.txt'), ('| @O |', '| ' + R + 'OBSERVE_SEG1X_console_LF.txt |'), ('| @A |', '| ' + R + 'READ_AFTER_SEG1X_241.txt |'),
             ('| @N |', '| ' + R + 'SEG1_NUMBERS.txt |'), ('| @B |', '| ' + R + 'READ_LATER_S06_AFTER_REBOOT.txt |'),
             ('| @S |', '| ' + R + 'START_CHAIN_RECORDER_241.txt |'), ('| @F |', '| ' + R + 'READING1_LATER_S06_241_LF.txt |'), ('@P\\', P + '\\')):
    t = t.replace(k, v)
out = []
for line in t.split('\n'):
    path = lambda: T5 / line.split(' | ')[2].strip()[3:].replace('\\', '/')
    m = re.search(r'\| @LINE(1?):(.*?) \| contains', line)
    if m:
        rows = [i for i, x in enumerate(path().read_text(encoding='utf-8').splitlines(), 1) if m.group(2) in x]
        texts = {path().read_text(encoding='utf-8').splitlines()[i - 1] for i in rows}
        assert rows and (m.group(1) or len(texts) == 1), (m.group(2), rows)
        line = line.replace('@LINE' + m.group(1) + ':' + m.group(2), str(rows[0]))
    if line.endswith('| @SHA'):
        line = line[:-4] + hashlib.sha256(path().read_bytes()).hexdigest()
    out.append(line)
(D / 'drafts/B28R2_expanded.md').write_bytes('\n'.join(out).encode())
print('expanded', sum(1 for x in out if re.match(r'[CN]\d\d \|', x)))
