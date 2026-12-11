"""CL530: is the rule 13 this session was given (CL526 section 6) the text of the v3 file CL530 binds?  Three named files, opened one by one.

Expected, written before the run: rules 1-13 are the same 13 blocks in both files.

usage: python -I -B check_rule13_text.py"""
import hashlib, re, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
T5 = 'D:/Codex/2026-10-23/task-5/'
FILES = (('cl530_rule13_application/NOTE_RULE13_APPLICATION.md', '7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d'),
         ('cl527_check_discipline_v3/DISPATCH_CHECK_DISCIPLINE_v3.md', 'e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9'),
         ('cl526_cl417_cpu_rebuild/RULING_CL417_CPU_REBUILD.md', '4b41fc01a69fd60616680716b586c744c63964376a629313a50506f8b2fedfed'))
texts = []
for rel, want in FILES:
    with open(T5 + rel, 'rb') as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    print('input %s %s %s' % (rel, got, 'ok' if got == want else 'MISMATCH'))
    if got != want:
        sys.exit(20)
    texts.append(data.decode('utf-8').replace('\r\n', '\n').split('\n'))


def rules(lines):
    start = max(i for i, ln in enumerate(lines) if ln.startswith('1. **报不一致就停'))
    out, n = {}, None
    for ln in lines[start:]:
        m = re.match(r'(\d+)\. \*\*', ln)
        if m:
            n = int(m.group(1))
            out[n] = [ln.rstrip()]
        elif n is not None and re.match(r'\s+- ', ln):
            out[n].append(ln.rstrip())
        elif ln.strip():
            break
    return out


a, b = rules(texts[1]), rules(texts[2])
bad = [k for k in range(1, 14) if a.get(k) is None or a.get(k) != b.get(k)]
bad += sorted((set(a) | set(b)) - set(range(1, 14)))
print('RESULT %s rules_compared=13 differing=%s' % ('SAME' if not bad else 'DIFFERENT', bad or 'none'))
sys.exit(1 if bad else 0)
