"""CL772 s44 (local; builds the deliverable, checks nothing): replace each marker line of the CL772 report draft with the content of a
generated table file, unchanged: <!--R_TABLE--> <- records\\R_TABLE_run2.md, <!--M_TABLE--> <- records\\M_TABLE_run1.md. Each marker
must occur exactly once; the draft (not delivered yet) is rewritten in place.
usage: python -E -s -B s44_splice_cl772.py REPORT.md R_TABLE.md M_TABLE.md
"""
import sys

rep_path, r_path, m_path = sys.argv[1:4]
rep = open(rep_path, encoding='utf-8').read()
for marker, path in (('<!--R_TABLE-->', r_path), ('<!--M_TABLE-->', m_path)):
    if rep.count(marker) != 1:
        raise SystemExit('marker %s occurs %d times' % (marker, rep.count(marker)))
    rep = rep.replace(marker, open(path, encoding='utf-8').read().rstrip() + '\n')
with open(rep_path, 'w', encoding='utf-8', newline='\n') as fh:
    fh.write(rep)
print('spliced; lines', rep.count('\n'))
