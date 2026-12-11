"""Decode a fetch (base64 gzip tar on stdout; the trailing [ssh_log] line stripped) into a new local directory."""
import base64, gzip, io, os, sys, tarfile
raw = open(sys.argv[1], 'rb').read().decode('ascii', 'replace')
b64 = ''.join(l for l in raw.splitlines() if l and not l.startswith('[ssh_log]'))
data = gzip.decompress(base64.b64decode(b64))
dst = sys.argv[2]
os.makedirs(dst)
with tarfile.open(fileobj=io.BytesIO(data)) as t:
    for m in t.getmembers():
        if m.name.startswith('/') or '..' in m.name.split('/'):
            raise SystemExit('unsafe member %s' % m.name)
    t.extractall(dst)
print('extracted to', dst)
