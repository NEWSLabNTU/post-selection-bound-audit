"""Run the fetch script and unpack the base64 tar into wave1/fetched/<label>/ (receipts and summaries only)."""
import base64
import io
import pathlib
import subprocess
import sys
import tarfile

HERE = pathlib.Path(__file__).resolve().parent
label, extra = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else '')
tpl = (HERE / 's06_fetch.template.sh').read_text(encoding='utf-8').replace('__EXTRA__', extra)
script = HERE / ('s06_fetch_%s.sh' % label)
script.write_bytes(tpl.encode('utf-8'))
p = subprocess.run([sys.executable, str(HERE / 'run_ssh.py'), str(script), '--timeout', '600'], capture_output=True)
out = p.stdout.decode('utf-8', 'replace')
head, _, rest = out.partition('=== B64 BEGIN')
b64, _, tail = rest.partition('=== B64 END')
dest = HERE.parent / 'fetched' / label
dest.mkdir(parents=True, exist_ok=True)
with tarfile.open(fileobj=io.BytesIO(base64.b64decode(b64.strip())), mode='r') as tf:
    for m in tf.getmembers():
        if m.name.startswith('/') or '..' in m.name or not m.isfile():
            raise SystemExit('unsafe member %s' % m.name)
    tf.extractall(dest)
(dest / 'remote_listing.txt').write_text(head, encoding='utf-8')
print(head[-3000:])
print(tail.strip()[-300:])
print('extracted to', dest)
