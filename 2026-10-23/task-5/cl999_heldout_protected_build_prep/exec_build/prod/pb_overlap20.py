"""CL999B supplement 02 item 7, on 243: how many entry names of one directory equal a recording_id of the checked list.
Reads only the entry names of DIR (os.listdir; no file or subdirectory under DIR is opened) and the recording_id column
of LIST. Prints integers only, never a name:
  OVERLAP20 entries <n>; overlap <m>; entries shaped like a recording id <s>; list recordings <k>
  OVERLAP20 VERDICT: PASS
usage: python -I -B pb_overlap20.py LIST_CSV DIR
Exit 0 after printing; 2 if DIR is not a readable directory or the list has no recording_id column.
"""
import csv, io, os, re, sys

lst, d = sys.argv[1:3]
SHAPE = re.compile(r'\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+')
if not (os.path.isdir(d) and os.access(d, os.R_OK | os.X_OK)):
    print('OVERLAP20 directory missing or unreadable'); print('OVERLAP20 VERDICT: FAIL'); sys.exit(2)
rows = list(csv.DictReader(io.StringIO(open(lst, encoding='utf-8', newline='').read())))
if not rows or 'recording_id' not in rows[0]:
    print('OVERLAP20 list has no recording_id column'); print('OVERLAP20 VERDICT: FAIL'); sys.exit(2)
ids = {r['recording_id'] for r in rows}
names = os.listdir(d)
print('OVERLAP20 entries %d; overlap %d; entries shaped like a recording id %d; list recordings %d'
      % (len(names), len(ids.intersection(names)), sum(1 for n in names if SHAPE.fullmatch(n)), len(ids)))
print('OVERLAP20 VERDICT: PASS')
