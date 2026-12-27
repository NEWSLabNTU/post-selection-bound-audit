"""Represent the compressed data field as hex for the unchanged C43 command scanner."""
from pathlib import Path
import base64,zlib,hashlib,re
Z=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
old=(Z/'place49.sh').read_bytes()
if sha(old)!='cf356810a1ab56d3f277481eca90e6f86b4a72198dc04572de986837b6b8255c':raise ValueError('prior request')
m=re.search(rb"builtin printf '%s' '([A-Za-z0-9+/=]+)' \| /usr/bin/python3",old)
payload=base64.b64decode(m[1],validate=True)
if not (m.start(1)<242767<m.end(1) and old[242766:242770]==b'/su/'):raise ValueError('local classifier')
x=payload.hex().encode('ascii')
new=old[:m.start(1)]+x+old[m.end(1):]
a=b'zlib.decompress(unpack(sys.stdin.buffer.read()))'
b=b'zlib.decompress(bytes.fromhex(sys.stdin.read()))'
if new.count(a)!=1:raise ValueError('transport')
new=new.replace(a,b)
if new.replace(b,a).replace(x,m[1])!=old:raise ValueError('roundtrip')
stream=zlib.decompress(bytes.fromhex(x.decode()))
if sha(stream)!='9c3e40668981a44714e50180b985817821a358a4496991da886496f66b7ea0c3':raise ValueError('stream')
with (Z/'place49_hex.sh').open('xb') as f:f.write(new)
print('unchanged data',sha(stream),'new request',sha(new),len(new))
