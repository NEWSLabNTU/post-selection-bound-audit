# CL992-S3 phase B: extract the base64 tar a read-only probe printed between "=== tar.b64 begin" and
# "=== tar.b64 end" in a wrapper stdout log, into an empty directory; prints the SHA-256 of every extracted file.
# Refuses absolute names, '..' parts and non-regular members.  Usage: python -I -B extract_b64tar.py STDOUT OUTDIR
import base64, hashlib, io, os, sys, tarfile

def main(log, out):
    lines = open(log, encoding='utf-8').read().splitlines()
    i = lines.index('=== tar.b64 begin')
    j = lines.index('=== tar.b64 end')
    data = base64.b64decode(''.join(lines[i + 1:j]))
    os.makedirs(out, exist_ok=False)
    with tarfile.open(fileobj=io.BytesIO(data)) as t:
        for m in t.getmembers():
            if m.name.startswith('/') or '..' in m.name.split('/') or not (m.isfile() or m.isdir()):
                raise SystemExit('REFUSED member %r' % m.name)
        for m in t.getmembers():
            if m.isfile():
                dest = os.path.join(out, *m.name.split('/'))
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                with t.extractfile(m) as src, open(dest, 'xb') as dst:
                    dst.write(src.read())
    for root, _, files in os.walk(out):
        for n in sorted(files):
            p = os.path.join(root, n)
            print(hashlib.sha256(open(p, 'rb').read()).hexdigest(), os.path.relpath(p, out).replace(os.sep, '/'))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
