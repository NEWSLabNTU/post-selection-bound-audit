"""CL739 own tooling: decode the two base64 blocks of a saved stage-0 ssh output into OUT_DIR; print SHA-256."""
import base64, gzip, hashlib, os, sys
src, out = sys.argv[1], sys.argv[2]
lines = open(src, encoding='utf-8').read().splitlines()
os.makedirs(out, exist_ok=False)
for tag, name, gz in (('--- base64 of stage0.json', 'stage0.json', False), ('--- base64 of overlap_pairs.csv.gz', 'overlap_pairs.csv', True)):
    data = base64.b64decode(lines[lines.index(tag) + 1])
    if gz:
        data = gzip.decompress(data)
    open(os.path.join(out, name), 'wb').write(data)
    print(hashlib.sha256(data).hexdigest(), name)
