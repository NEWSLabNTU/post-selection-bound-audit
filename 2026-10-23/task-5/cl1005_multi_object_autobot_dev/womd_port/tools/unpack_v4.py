"""Unpack the fetched archive into results/v4 and compare every file with the digest list the server printed."""
import base64, hashlib, io, os, re, sys, tarfile
raw = open(sys.argv[1], encoding='utf-8', errors='replace').read()
b = base64.b64decode(raw.split('B64BEGIN')[1].split('B64END')[0].strip())
want_tar = re.search(r'([0-9a-f]{64})  tmp/fetch_v4.tgz', raw).group(1)
assert hashlib.sha256(b).hexdigest() == want_tar
out = 'results/v4'
os.makedirs(out)                                     # new folder only
want = {p: h for h, p in re.findall(r'^([0-9a-f]{64})  (\S+)$', raw, re.M)}
n = 0
with tarfile.open(fileobj=io.BytesIO(b)) as t:
    for m in t.getmembers():
        assert m.isfile() and not m.name.startswith('/') and '..' not in m.name
        d = t.extractfile(m).read()
        assert hashlib.sha256(d).hexdigest() == want[m.name], m.name
        p = os.path.join(out, m.name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'wb').write(d)
        n += 1
print('files', n, 'all digests equal')
