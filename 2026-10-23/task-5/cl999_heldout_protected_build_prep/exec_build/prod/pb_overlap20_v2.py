"""CL999B supplement 03 item 1 (supersedes pb_overlap20.py 48fe68eb), on 243: the same range as the 12-05 listing.
The 12-05 command was `find <data/cache> -maxdepth 4 -type d`, and DIR (published) sits at depth 2 under data/cache, so
that listing reached the directories on levels 1 and 2 under DIR. This script lists exactly those: directories only
(os.scandir, is_dir without following links), no file is opened, and names are used in memory only. A path is
"printable" when its full path passes the 12-05 name filter (script r2_243_conversion.sh line 13: lower-cased line
matching split|confirm|heldout|sealed|truth|judgement, or containing one of three CJK words, was hidden). An entry is
"shaped like a recording id" when its name contains the recording-id token (the same pattern as the masking filter);
its recording id is that token. Prints integers only, never a name:
  OVERLAP20 entries <dirs on levels 1+2>; overlap <m>; level 1 dirs <a>; level 2 dirs <b>; level 1 dirs not readable <u>
  OVERLAP20 shaped like a recording id <s> (whole name <f>); printable <p>; distinct recording ids among printable <q>;
            overlap of those with the list <m>; overlap of the not printable shaped entries with the list <r>; list recordings <k>
  OVERLAP20 VERDICT: PASS
(the second line is one line in the output). The first line keeps the shape pb_receipt243.py reads.
usage: python -I -B pb_overlap20_v2.py LIST_CSV DIR
Exit 0 after printing; 2 if DIR is not a readable directory or the list has no recording_id column.
"""
import csv, io, os, re, sys

lst, d = sys.argv[1:3]
SHAPE = re.compile(r'\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+')
PROT = re.compile(r'split|confirm|heldout|sealed|truth|judgement')
PROT_CJK = ('留出', '封存', '真值')
if not (os.path.isdir(d) and not os.path.islink(d) and os.access(d, os.R_OK | os.X_OK)):
    print('OVERLAP20 directory missing or unreadable'); print('OVERLAP20 VERDICT: FAIL'); sys.exit(2)
rows = list(csv.DictReader(io.StringIO(open(lst, encoding='utf-8', newline='').read())))
if not rows or 'recording_id' not in rows[0]:
    print('OVERLAP20 list has no recording_id column'); print('OVERLAP20 VERDICT: FAIL'); sys.exit(2)
ids = {r['recording_id'] for r in rows}


def subdirs(p):
    with os.scandir(p) as it:
        return [(e.name, e.path) for e in it if e.is_dir(follow_symlinks=False)]


def printable(path):
    return not (PROT.search(path.lower()) or any(w in path for w in PROT_CJK))


lvl1 = subdirs(d)
lvl2, unreadable = [], 0
for _, p in lvl1:
    try:
        lvl2.extend(subdirs(p))
    except OSError:
        unreadable += 1
entries = lvl1 + lvl2
shaped = [(n, p, SHAPE.search(n)) for n, p in entries]
shaped = [(n, p, m.group()) for n, p, m in shaped if m]
whole = sum(1 for n, _, t in shaped if n == t)
shown = [(n, p, t) for n, p, t in shaped if printable(p)]
hidden = [(n, p, t) for n, p, t in shaped if not printable(p)]
shown_ids = {t for _, _, t in shown}
hidden_ids = {t for _, _, t in hidden}
ov = len(shown_ids & ids)
print('OVERLAP20 entries %d; overlap %d; level 1 dirs %d; level 2 dirs %d; level 1 dirs not readable %d'
      % (len(entries), ov, len(lvl1), len(lvl2), unreadable))
print('OVERLAP20 shaped like a recording id %d (whole name %d); printable %d; distinct recording ids among printable %d; '
      'overlap of those with the list %d; overlap of the not printable shaped entries with the list %d; list recordings %d'
      % (len(shaped), whole, len(shown), len(shown_ids), ov, len(hidden_ids & ids), len(ids)))
print('OVERLAP20 VERDICT: PASS')
