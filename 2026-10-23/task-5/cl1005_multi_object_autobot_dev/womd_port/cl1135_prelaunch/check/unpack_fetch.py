"""Write the files of a fetch output below DEST and compare each with the digest the server printed.
usage: unpack_fetch.py SSH_OUTPUT DEST"""
import base64
import hashlib
import os
import sys
n = 0
for l in open(sys.argv[1], encoding='utf-8'):
    if l.startswith('FILE '):
        p = l.split()
        b = base64.b64decode(p[3]) if len(p) > 3 else b''
        assert hashlib.sha256(b).hexdigest() == p[2], p[1]
        q = os.path.join(sys.argv[2], p[1]); os.makedirs(os.path.dirname(q), exist_ok=True)
        open(q, 'xb').write(b); n += 1
print('files', n, 'all digests equal')
