"""Read-only: print the lines of the a05 guest code that mention the per-seed index or event files."""
import io
import re
import sys
import zipfile
from pathlib import Path

outer = zipfile.ZipFile(Path(sys.argv[1]))
pat = re.compile(sys.argv[2])
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 0
for name in outer.namelist():
    raw = outer.read(name)
    if name.endswith('.zip'):
        inner = zipfile.ZipFile(io.BytesIO(raw))
        items = [(name + '!' + n, inner.read(n)) for n in inner.namelist()]
    else:
        items = [(name, raw)]
    for label, data in items:
        if not label.endswith('.py'):
            continue
        lines = data.decode('utf-8', 'backslashreplace').splitlines()
        hit = [i for i, line in enumerate(lines) if pat.search(line)]
        if not hit:
            continue
        print('==', label, len(lines), 'lines')
        shown = set()
        for i in hit:
            for j in range(max(0, i - ctx), min(len(lines), i + ctx + 1)):
                if j not in shown:
                    shown.add(j)
                    print('%5d %s' % (j + 1, lines[j][:260]))
