"""fill.py TEMPLATE OUT TAR: replaces __B64__ (base64 of TAR, 76-column lines) and __TARSHA__; writes LF endings."""
import base64
import hashlib
import sys

tpl, out, tar = sys.argv[1:4]
data = open(tar, 'rb').read()
t = open(tpl, 'rb').read().replace(b'\r\n', b'\n').decode('utf-8')
t = t.replace('__B64__', base64.encodebytes(data).decode().strip()).replace('__TARSHA__', hashlib.sha256(data).hexdigest())
open(out, 'wb').write(t.encode('utf-8'))
print(out, len(t))
