# CL992-S3 phase B step 2 (241): the P11 metadata list of one read-only input root, with the task's name rule applied.
# It stands in for `s3checks_r2.py mkmeta` on 241 (plan r2 row P11 names mkmeta; this is a stated deviation): mkmeta
# lists every name under the root, so a protected name would be listed.  The line format is mkmeta's
# ('D <rel>' for a directory, 'F <size> <mtime_ns> <rel>' for anything else), so `s3checks_r2.py metadiff` compares two
# lists unchanged.
# Name rule: an entry whose name contains truth, sealed, confirmation or judgement (any case), or 真值 or 封存, is not
# listed, and a directory so named is not entered; a directory whose name ends in lower-case '_s' or has a digit
# followed by a lower-case 's' is not listed and not entered (owner's ruling of 2026-12-06 19:40: lower-case only).
# Only the count of such entries is printed, never a name.  Reads metadata only (lstat); opens no file; follows no link.
# usage: python -I -B s3_meta_241.py ROOT OUT      (OUT must not exist)
import os
import re
import sys

BAD = re.compile(r'(?i)(truth|sealed|confirmation|judgement)|真值|封存')
BADDIR = re.compile(r'(_s$|[0-9]s)')


def listing(root):
    rows, hidden = [], 0
    for dp, dns, fns in os.walk(root, topdown=True, followlinks=False):
        rel0 = os.path.relpath(dp, root).replace(os.sep, '/')
        keep = []
        for d in dns:
            if BAD.search(d) or BADDIR.search(d):
                hidden += 1
                continue
            keep.append(d)
        dns[:] = sorted(keep)
        for d in dns:
            rows.append((d if rel0 == '.' else rel0 + '/' + d, None))
        for f in fns:
            if BAD.search(f):
                hidden += 1
                continue
            rel = f if rel0 == '.' else rel0 + '/' + f
            st = os.lstat(os.path.join(dp, f))
            rows.append((rel, (st.st_size, st.st_mtime_ns)))
    rows.sort(key=lambda r: r[0])
    return ['D %s' % rel if m is None else 'F %d %d %s' % (m[0], m[1], rel) for rel, m in rows], hidden


def main(root, out):
    if not os.path.isdir(root):
        raise SystemExit('META_ROOT_MISSING %s' % root)
    lines, hidden = listing(root)
    with open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    print('META %s root=%s entries=%d hidden_by_name_rule=%d' % (out, root, len(lines), hidden))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
