# Seed-08 preparation (2026-12-11): extract the base64 payloads (between "<<'TAG'" and "TAG") of a 142 script into
# files under OUTDIR, named <script stem>.<TAG>.json, and print each file's sha256.  Writes new files only ('x').
# usage: python -I -B extract_payloads.py SCRIPT OUTDIR
import base64, hashlib, pathlib, re, sys

src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
lines = src.read_text(encoding='utf-8').split('\n')
i = 0
while i < len(lines):
    m = re.search(r"base64 -d > \S+ <<'(\w+)'$", lines[i])
    if m:
        tag = m.group(1)
        j = lines.index(tag, i + 1)
        data = base64.b64decode(''.join(lines[i + 1:j]))
        p = out / ('%s.%s.json' % (src.stem, tag))
        with open(p, 'xb') as f:
            f.write(data)
        print(hashlib.sha256(data).hexdigest(), p.name, len(data))
        i = j
    i += 1
