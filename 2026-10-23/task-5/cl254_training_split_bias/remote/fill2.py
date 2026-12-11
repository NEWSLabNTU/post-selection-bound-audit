"""fill2.py TEMPLATE OUT KEY=FILE[:gz] ... : replaces __KEYB64__ with base64 (gzipped when ':gz') of FILE in 76-column
lines and __KEYSHA__ with the SHA-256 of the raw FILE; KEY '' maps to __B64__ / __TARSHA__.  LF endings."""
import base64
import gzip
import hashlib
import sys

tpl, out = sys.argv[1:3]
t = open(tpl, 'rb').read().replace(b'\r\n', b'\n').decode('utf-8')
for spec in sys.argv[3:]:
    key, path = spec.split('=', 1)
    gz = path.endswith(':gz')
    if gz:
        path = path[:-3]
    hexm = path.endswith(':hex')          # hex text (0-9a-f only) for large payloads: no accidental words in it
    if hexm:
        path = path[:-4]
    data = open(path, 'rb').read()
    if hexm:
        h = data.hex()
        t = t.replace('__%sHEX__' % key, '\n'.join(h[i:i + 120] for i in range(0, len(h), 120)))
        t = t.replace('__%sSHA__' % key, hashlib.sha256(data).hexdigest())
        continue
    enc = base64.encodebytes(gzip.compress(data, mtime=0) if gz else data).decode().strip()
    if key == 'TAR':
        t = t.replace('__B64__', enc).replace('__TARSHA__', hashlib.sha256(data).hexdigest())
    else:
        t = t.replace('__%sB64__' % key, enc).replace('__%sSHA__' % key, hashlib.sha256(data).hexdigest())
open(out, 'wb').write(t.encode('utf-8'))
print(out, len(t))
