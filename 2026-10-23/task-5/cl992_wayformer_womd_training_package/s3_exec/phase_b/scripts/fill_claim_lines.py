# CL992-S3 phase B: own drafting aid (not a check).  Reads a report draft; for every claims row of the form
#   Cnn | line | T5\path | ? | contains "TEXT"
# it finds the 1-based line numbers of T5\path whose text contains TEXT and writes the row with the line number when
# exactly one line matches.  Rows with no match or several matches keep '?' and are listed on stdout (several: the
# first five line numbers), so a contains text can be made unique by hand.  Every other line is copied unchanged.
# usage: python -I -B fill_claim_lines.py DRAFT OUT --t5 T5_ROOT
import argparse, re, sys
from pathlib import Path

ROW = re.compile(r'^(?P<tag>[CN]\d+) \| line \| (?P<path>[^|]+?) \| \? \| contains "(?P<text>.*)"\s*$')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('draft'); ap.add_argument('out'); ap.add_argument('--t5', required=True)
    a = ap.parse_args()
    t5 = Path(a.t5)
    cache = {}
    out, filled, open_rows = [], 0, []
    for line in Path(a.draft).read_text(encoding='utf-8').splitlines(keepends=True):
        m = ROW.match(line.rstrip('\n'))
        if not m:
            out.append(line)
            continue
        rel = m.group('path').strip()
        p = t5 / rel[3:].replace('\\', '/') if rel.startswith('T5\\') else Path(rel)
        if p not in cache:
            try:
                cache[p] = p.read_text(encoding='utf-8', errors='replace').splitlines()
            except OSError as e:
                cache[p] = None
                print('UNREADABLE %s %s' % (m.group('tag'), e))
        lines = cache[p]
        hits = [i + 1 for i, s in enumerate(lines or []) if m.group('text') in s]
        if len(hits) == 1:
            out.append('%s | line | %s | %d | contains "%s"\n' % (m.group('tag'), rel, hits[0], m.group('text')))
            filled += 1
        else:
            out.append(line)
            open_rows.append((m.group('tag'), len(hits), hits[:5]))
    with open(a.out, 'w', encoding='utf-8', newline='') as f:  # the PC's python predates write_text(newline=)
        f.write(''.join(out))
    for tag, n, first in open_rows:
        print('OPEN %s matches=%d first=%s' % (tag, n, first))
    print('FILLED %d OPEN %d -> %s' % (filled, len(open_rows), a.out))
    return 0 if not open_rows else 2


if __name__ == '__main__':
    sys.exit(main())
