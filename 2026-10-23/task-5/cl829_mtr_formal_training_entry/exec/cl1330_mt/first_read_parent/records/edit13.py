"""After the fourth review (numbers). Usage: edit13.py <folder with code/ and rehearsal/>"""
import os, sys
from pathlib import Path
Q = Path(sys.argv[1])
def edit(name, *pairs):
    p = Q / name
    t = p.read_text('utf-8')
    for a, b, *n in pairs:
        assert t.count(a) == (n[0] if n else 1), (name, t.count(a), a)
        t = t.replace(a, b)
    q = p.with_suffix('.new')
    q.write_text(t, 'utf-8', newline='\n')
    os.replace(q, p)
edit('code/ledger41.py',
 ("        need(x['rank'] == i and type(x['current_valid']) is bool and ", "        need(x['rank'] == i and type(x['object_type']) is str and type(x['current_valid']) is bool and "),
 ("            need(tuple(totals) == self.counts, 'roster_totals')\n",
  "            need(tuple(totals) == self.counts, 'roster_totals')\n"
  "            # other words would leave the registered cells by type empty without a message\n"
  "            need({'VEHICLE', 'PEDESTRIAN', 'CYCLIST'} <= {x['object_type'] for r in rows for x in r[3]['context'] + r[3]['outside']}, 'stage_object_types')\n"))
edit('code/seed41.py',
 ("            found = self.source.annotations(ids)\n",
  "            found = self.source.annotations(ids)\n"
  "            need(set(found) <= set(ids) and all(isinstance(a['selected'], (set, frozenset)) and all(type(x) is str for x in a['selected'])\n"
  "                                                for a in found.values()), 'annotation_form')      # numbers would match no object, silently\n"),
 ("  accept  a person has judged what the acceptance refused; the records stay as they are. Not offered where it gave no verdict\n",
  "  accept  a person has judged. Where a record stays open for good: the acceptance runs and names it. Where the acceptance refused:\n"
  "          the seed is handed over as it is, marked as judged; not offered where the acceptance gave no verdict\n"),
 ("                    x = self.wait('records_open', ('finish', 'end'),", "                    x = self.wait('records_open', ('finish', 'accept', 'end'),"),
 ("fault=last)\n                    if x['action'] == 'end':\n                        return 20\n",
  "fault=last)\n                    if x['action'] == 'end':\n                        return 20\n                    if x['action'] == 'accept':\n                        break\n"),
 ("tries, action = 0, 'finish'\n", "tries = 0\n"))
edit('rehearsal/issue41.py', ("cv_rule='last_two_valid'", "cv_rule='latest_consecutive_pair'"))
edit('rehearsal/hooks41.py',
 ("  marks                the annotations raise, once\n", "  marks                the annotations raise, once\n  lasting              the endpoint table raises at every window, always\n"),
 ("            elif name == 'marks':\n", "            elif name == 'lasting':\n                endpoint40.window = raises(ValueError)\n            elif name == 'marks':\n"))
edit('rehearsal/run41.py',
 ("for p in Path(folder).rglob('*') if p.is_file()}\n", "for p in Path(folder).rglob('*') if p.is_file() and p.name != 'LOCK'}   # LOCK holds the last pid\n"),
 ("TWICE = {'review': ('seed_20261006', 'handed, closed from the sealed records'), 'expires': ('seed_20261006', None)}   # the same line is given again\n", "TWICE = ('review', 'expires')                             # the same line is given again\n"),
 ("    'archive': (", "    # one analysis of 06 never succeeds: a person lets the rest through, twice\n"
  "    'lasting': ('ppp', {'seed_20261006': ['lasting']}, {'20261006': ['accept', 'accept']}, 1, [1, 0, 0], [2, 0, 0], [3, 1, 1], (1,)),\n    'archive': ("),
 ("        due = ALL if g == 'p' and x['acceptance'] == 0 else ALL[:7]\n", "        due = ALL if g == 'p' and x['acceptance'] != 3 else ALL[:7]\n"),
 ("    was = tree(root)\n", "    if name == 'lasting':\n        check('what the last acceptance names', ['endpoint 20261006' in j[0]['out'], j[0]['out'].count('endpoint 2026100')], [True, 1])\n        return\n    was = tree(root)\n"))
print('ok')
