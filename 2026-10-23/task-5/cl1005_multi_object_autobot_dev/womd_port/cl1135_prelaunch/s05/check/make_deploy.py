"""make_deploy.py TEMPLATE OUT_SCRIPT FILE... : pack files (flat) into a tar, base64, fill __B64__ and __TARSHA__"""
import base64, hashlib, io, os, sys, tarfile
t, out, files = sys.argv[1], sys.argv[2], sys.argv[3:]
b = io.BytesIO()
with tarfile.open(fileobj=b, mode='w') as w:
    for f in files:
        d = open(f, 'rb').read()
        i = tarfile.TarInfo(os.path.basename(f)); i.size, i.mode = len(d), 0o600
        w.addfile(i, io.BytesIO(d))
        print(hashlib.sha256(d).hexdigest(), os.path.basename(f))
b = b.getvalue()
s = open(t, encoding='utf-8').read().replace('__TARSHA__', hashlib.sha256(b).hexdigest()).replace('__B64__', base64.b64encode(b).decode())
open(out, 'w', encoding='utf-8', newline='\n').write(s)
print('tar', hashlib.sha256(b).hexdigest(), len(b))
