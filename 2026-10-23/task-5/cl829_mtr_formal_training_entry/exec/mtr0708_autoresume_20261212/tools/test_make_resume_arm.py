"""Local test of make_resume_arm.py: one good document passes; wrong digest, receipt without PASS and a document without a facts digest are refused."""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()
names = [sha((HERE / p).read_bytes()) for p in ('tools/auto_resume_142.py', 'facts/FACTS_S07.json', 'facts/FACTS_S08.json')]
ok = []
with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    def case(tag, text, receipt='RESULT: PASS', digest=None, good=False):
        d = t / (tag + '.md')
        d.write_bytes(text.encode())
        want = digest or sha(d.read_bytes())
        (t / (tag + '.txt')).write_text(want + '\n' + receipt + '\n')
        p = subprocess.run([sys.executable, '-B', str(HERE / 'tools/make_resume_arm.py'), str(d), want, str(t / (tag + '.txt')), str(t / tag)], capture_output=True, text=True)
        made = (t / tag / 'arm_resume.sh').is_file()
        ok.append((tag, (p.returncode == 0 and made) if good else (p.returncode != 0 and not made)))
        if good:
            print(p.stdout)
            print((t / tag / 'arm_resume.sh').read_text())
    case('good', ' '.join(names), good=True)
    case('wrong_digest', ' '.join(names), digest='0' * 64)
    case('no_pass', ' '.join(names), receipt='RESULT: REFUSED')
    case('no_facts', ' '.join(names[:2]))
for n, r in ok:
    print('PASS' if r else 'FAIL', n)
sys.exit(0 if all(r for _, r in ok) else 1)
