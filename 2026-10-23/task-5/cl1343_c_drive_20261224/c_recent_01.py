"""Bytes written recently, per measured folder, on the C drive (research 11, 2026-12-24, PC only; read-only).
usage: python -I -B c_recent_01.py <out tsv> <since 1> [<since 2> ...]      times as 2026-12-23T00:00 (local)
For every item c_scan_r2.py measures (its own targets() and exclusion rule, imported from c_scan_r2.py 8a39f74f..., no
file opened), sums the sizes of the files whose modification time is at or after each given time.  A file rewritten in
place counts with its whole size; a file deleted since is not seen.  Writes only the out tsv."""
import datetime
import os
import stat
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import c_scan_r2 as cs


def recent(paths, cuts):
    if isinstance(paths, str):
        paths = [paths]
    tot = [0] * len(cuts)
    allb = 0
    for root in paths:
        try:
            st = os.stat(root, follow_symlinks=False)
        except OSError:
            continue
        if not stat.S_ISDIR(st.st_mode):
            allb += st.st_size
            for i, c in enumerate(cuts):
                if st.st_mtime >= c:
                    tot[i] += st.st_size
            continue
        stack = [root]
        while stack:
            d = stack.pop()
            try:
                it = os.scandir(d)
            except OSError:
                continue
            with it:
                for e in it:
                    try:
                        s = e.stat(follow_symlinks=False)
                    except OSError:
                        continue
                    if getattr(s, 'st_file_attributes', 0) & cs.REPARSE:
                        continue
                    if stat.S_ISDIR(s.st_mode):
                        if not cs.excluded(e.path, e.name):
                            stack.append(e.path)
                        continue
                    allb += s.st_size
                    for i, c in enumerate(cuts):
                        if s.st_mtime >= c:
                            tot[i] += s.st_size
    return allb, tot


def main():
    out, names = sys.argv[1], sys.argv[2:]
    cuts = [datetime.datetime.fromisoformat(n).timestamp() for n in names]
    rows = []
    for group, label, paths in cs.targets():
        allb, tot = recent(paths, cuts)
        rows.append((tot[0], group, label, allb, tot))
    rows.sort(key=lambda r: -r[0])
    lines = ['group\tbytes_now\t' + '\t'.join('since_' + n for n in names) + '\tlabel']
    for _, group, label, allb, tot in rows:
        lines.append('%s\t%d\t%s\t%s' % (group, allb, '\t'.join(map(str, tot)), label))
    with open(out, 'x', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    print('rows', len(rows), 'at', datetime.datetime.now().astimezone().isoformat(timespec='seconds'))


if __name__ == '__main__':
    main()
