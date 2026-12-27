"""Names inside the zip files of the named folders that look like the builder, the reader or a qualification receipt."""
import re
import sys
import zipfile
from pathlib import Path

T5 = Path('D:/Codex/2026-10-23/task-5')
WANT = re.compile(sys.argv[1], re.I)
for d in sys.argv[2:]:
    for z in sorted((T5 / d).rglob('*.zip')):
        try:
            names = zipfile.ZipFile(z).namelist()
        except Exception as e:
            print('UNREADABLE', z, type(e).__name__)
            continue
        hit = [n for n in names if WANT.search(n)]
        print(z.relative_to(T5).as_posix(), len(names), 'hits', len(hit))
        for n in hit[:40]:
            print('    ', n)
