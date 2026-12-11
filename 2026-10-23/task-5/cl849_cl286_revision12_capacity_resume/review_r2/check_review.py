from pathlib import Path
import hashlib
import re
import difflib

here = Path(__file__).resolve().parent
root = here.parents[1]
dispatch = here.parent / 'DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2.md'
receipt = here.parent / 'CLAIMS_DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2_2.txt'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def check(label, got, want):
    print(label, 'observed=', got, 'expected=', want, flush=True)
    if got != want:
        raise SystemExit(1)

check('dispatch', sha(dispatch), 'e43eca24d9f488cccf8ff0f5e0d2eda1f3c6d4c53eb990100f83209490834bd9')
text = dispatch.read_text(encoding='utf-8-sig')
received = receipt.read_text(encoding='utf-8-sig').splitlines()
check('receipt final', received[-1], 'RESULT: PASS')
check('receipt identity', received[1].split(': ')[1], sha(dispatch))
for key, kind, rel, rest in re.findall(r'^(C\d+) \| (sha|exec|line) \| T5\\([^|]+?) \| (.+)$', text, re.M):
    p = root / rel
    if kind in ('sha', 'exec'):
        check(key, sha(p), rest.strip())
    else:
        n, phrase = re.fullmatch(r'(\d+) \| contains "(.*)"', rest).groups()
        line = p.read_text(encoding='utf-8-sig').splitlines()[int(n)-1]
        print(key, 'source=', rel, 'line=', n, 'text=', line)
        check(key, phrase in line, True)
for name in ('DISPATCH_CL286_REVISION_12_CAPACITY_RESUME.md', dispatch.name):
    p = here.parent / name
    with (here / (p.stem+'.numbered.txt')).open('x', encoding='utf-8') as out:
        for n, line in enumerate(p.read_text(encoding='utf-8-sig').splitlines(), 1):
            print(f'{n:4} {line}', file=out)
old = (here.parent/'DISPATCH_CL286_REVISION_12_CAPACITY_RESUME.md').read_text(encoding='utf-8-sig')
with (here/'r1_to_r2.diff').open('x', encoding='utf-8') as out:
    out.writelines(difflib.unified_diff(old.splitlines(True), text.splitlines(True), fromfile='r1', tofile='r2'))
sources = [('driver', root/'cl286_noise_controls_execution/c827_go/p14_small_native_cl562.py', [(36,58),(77,96)]),
           ('runtime', root/'cl286_noise_controls_execution/amendment04_revision11_candidate/amendment04/cl286_truth.py', [(29,59),(318,339),(433,451),(465,493),(580,588),(766,775),(1030,1046)]),
           ('parity', root/'cl843_reviewer_candidate_root_parity/candidate_root_parity.py', [(26,39)])]
with (here/'source_excerpts.txt').open('x', encoding='utf-8') as out:
    for name, p, ranges in sources:
        print(name, p, sha(p), file=out)
        lines = p.read_text(encoding='utf-8-sig').splitlines()
        for start, end in ranges:
            for n in range(start,end+1):
                print(f'{n:4} {lines[n-1]}', file=out)
print('PASS: 16 bound claims, dispatch, receipt, diff and numbered sources recorded')
