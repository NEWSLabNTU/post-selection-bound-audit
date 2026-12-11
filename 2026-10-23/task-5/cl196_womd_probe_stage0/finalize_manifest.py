"""Hash and independently verify the complete CL196 delivery, excluding this manifest itself."""
import hashlib
from pathlib import Path

here = Path(__file__).resolve().parent
assert hashlib.sha256((here / 'REPORT_CL196.md').read_bytes()).hexdigest() == '02ef7f3519da112ea577c82c2c9aabf3c24f84755a2c5c785959fa8b455c15a8'
assert (here / 'REPORT_CL196_FINAL.md').is_file()
manifest = here / 'SHA256SUMS_CL196.txt'
files = sorted(p for p in here.rglob('*') if p.is_file() and p != manifest)
lines = [hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.relative_to(here).as_posix() for p in files]
manifest.write_bytes(('\n'.join(lines) + '\n').encode('utf-8'))
for line in manifest.read_text(encoding='utf-8').splitlines():
    expected, relative = line.split('  ', 1)
    assert hashlib.sha256((here / relative).read_bytes()).hexdigest() == expected
print('Verified manifest files:', len(files))
print('REPORT_CL196.md SHA-256:', hashlib.sha256((here / 'REPORT_CL196.md').read_bytes()).hexdigest())
print('REPORT_CL196_FINAL.md SHA-256:', hashlib.sha256((here / 'REPORT_CL196_FINAL.md').read_bytes()).hexdigest())
