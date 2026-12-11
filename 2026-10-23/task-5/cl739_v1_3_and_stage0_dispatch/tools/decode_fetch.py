"""CL739 own tooling: extract the base64 tar.gz of a saved fetch output into a NEW directory and compare every file
with the server-side sha256 list printed in the same output.  Prints counts and any mismatch."""
import base64, gzip, hashlib, io, os, sys, tarfile
src, out = sys.argv[1], sys.argv[2]
lines = open(src, encoding='utf-8').read().splitlines()
i = lines.index('--- sha256'); j = lines.index('--- base64 tar.gz')
expect = {}
for ln in lines[i + 1:j]:
    sha, name = ln.split(None, 1)
    expect[name.strip()] = sha
os.makedirs(out, exist_ok=False)
data = gzip.decompress(base64.b64decode(lines[j + 1]))
with tarfile.open(fileobj=io.BytesIO(data)) as t:
    t.extractall(out)
bad = 0
for name, sha in expect.items():
    got = hashlib.sha256(open(os.path.join(out, name), 'rb').read()).hexdigest()
    if got != sha:
        bad += 1; print('MISMATCH', name)
print('files=%d mismatches=%d' % (len(expect), bad))
