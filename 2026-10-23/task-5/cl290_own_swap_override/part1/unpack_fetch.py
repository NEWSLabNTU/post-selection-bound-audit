import base64, gzip, io, tarfile, sys, os, json, hashlib
root = sys.argv[1]
raw = open(os.path.join(root, 'remote', sys.argv[2]), 'rb').read().decode('utf-8', 'replace')
if raw.startswith('\ufeff'): raw = raw[1:]
b = raw.split('[ssh_log]')[0].strip().replace('\r', '').replace('\n', '').replace('\x00', '')
data = gzip.decompress(base64.b64decode(b))
dst = os.path.join(root, 'results', sys.argv[3]); os.makedirs(dst, exist_ok=True)
with tarfile.open(fileobj=io.BytesIO(data)) as t:
    for m in t.getmembers():
        assert not m.name.startswith('/') and '..' not in m.name
        if m.isfile():
            p = os.path.join(dst, m.name); os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, 'wb').write(t.extractfile(m).read())
            print(hashlib.sha256(open(p, 'rb').read()).hexdigest(), m.name)