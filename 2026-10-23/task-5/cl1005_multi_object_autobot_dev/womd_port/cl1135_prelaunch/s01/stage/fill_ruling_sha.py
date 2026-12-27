"""make_release.py with the approved digest of the signature record put in; one line changes.
usage: python -B fill_ruling_sha.py SRC DST SHA256"""
import hashlib
import re
import sys
src, dst, h = sys.argv[1:]
if not re.fullmatch('[0-9a-f]{64}', h):
    sys.exit('NOT WRITTEN: digest')
b = open(src, 'rb').read()
old, new = b"RULING_SHA256 = 'NOT_APPROVED_YET'\n", b"RULING_SHA256 = '" + h.encode() + b"'\n"
if b.count(old) != 1:
    sys.exit('NOT WRITTEN: the literal line is not there once')
b = b.replace(old, new)
with open(dst, 'xb') as f:
    f.write(b)
print(hashlib.sha256(b).hexdigest(), dst)
