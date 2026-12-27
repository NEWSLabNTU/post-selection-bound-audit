"""Reads every copy on D: once more and compares it with the manifests, the way delete_c_1224.py does before it removes anything. Changes nothing. Usage: check_copies.py <folder>=<sha256 of its MANIFEST.tsv> ..."""
import sys, time
from hashlib import sha256
from pathlib import Path
bad = 0
for a in sys.argv[1:]:
    folder, pin = a.rsplit('=', 1)
    t, n, size = time.perf_counter(), 0, 0
    b = (Path(folder) / 'MANIFEST.tsv').read_bytes()
    ok = sha256(b).hexdigest() == pin
    for x in b.decode('utf-8').splitlines()[1:]:
        h, _, _, p, _, equal = x.split('\t')
        with open('\\\\?\\' + str((Path(folder) / p)).replace('/', '\\'), 'rb') as f:
            c = f.read()
        n += 1; size += len(c)
        if equal != 'yes' or sha256(c).hexdigest() != h:
            bad += 1; print('not equal', p)
    print(folder, '| manifest as expected', ok, '| files', n, 'bytes', size, '| not equal', bad, '| seconds', round(time.perf_counter() - t, 1), flush=True)
    bad += not ok
print('wrong', bad); sys.exit(bool(bad))
