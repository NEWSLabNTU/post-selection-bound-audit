"""Run only the bound local v6 gate. Leave its raw receipt and the original exit."""
from intake_l import here, root, refs, bound, checked, eq, receipt
from pathlib import Path
from hashlib import sha256
import os, subprocess, sys

me, filename, expected = sys.argv[1:]
draft = here / filename
out = here / ('CLAIMS_' + draft.stem + '.txt')
checked(Path(__file__), me)
bound(5)
eq('local document', draft.parent == here and draft.suffix == '.md', True)
checked(draft, expected)
eq('previous receipt', out.exists(), False)
r = subprocess.run([sys.executable, '-B', str(root/refs[5][0]), str(draft),
                    '--t5', str(root), '--expect-sha', expected], cwd=root,
                   env={**os.environ, 'PYTHONIOENCODING':'utf-8'},
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
sys.stdout.buffer.write(r.stdout)
sys.stdout.flush()
checked(Path(__file__), me)
bound(5)
final = sha256(draft.read_bytes()).hexdigest()
print('document', filename, final, flush=True)
if out.is_file():
    print('receipt', out.name, sha256(out.read_bytes()).hexdigest(), flush=True)
eq('v6 exit', r.returncode, 0)
receipt(out.read_bytes(), final)
