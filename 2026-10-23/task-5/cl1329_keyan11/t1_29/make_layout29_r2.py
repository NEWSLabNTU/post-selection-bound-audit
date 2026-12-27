"""Research 11, CL1329. PC only, static: bring the dormant DenseTNT T1 binding of Research 10
(cl1324_mt/t1_later: LAYOUT.tsv, entry24.py) to the versions that carry the executed-window
fields (D_A, T_off) of da29/r2, and check that every pinned file really has the pinned bytes.
  LAYOUT29.tsv = LAYOUT.tsv with the rows of bridge/link18.py and main_candidate_CL1318.py
                 re-pinned to da29/r2/cand/t1, plus rows executed29.py and tables29.py (76 rows)
  entry29.py   = entry24.py with the layout pin and the row count changed and an on-disk digest
                 check of the two added files; nothing else changed
Candidates for review. Dormant: nothing here loads, registers, reads or sends anything.
r2 supersedes make_layout29.py, which assumed the original rows were sorted by name and stopped
before writing anything. r2 keeps the original row order and appends the two added rows.
Usage: python -B make_layout29_r2.py <T5 root> <output folder (new)>
"""
import hashlib, sys
from pathlib import Path

T5, OUT = Path(sys.argv[1]), Path(sys.argv[2])
LATER = T5 / 'cl829_mtr_formal_training_entry/exec/cl1324_mt/t1_later'
J = 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main/'
CAND = 'cl1329_keyan11/da29/r2/cand/t1/'
REPIN = {'bridge/link18.py': CAND + 'link18.py', J + 'main_candidate_CL1318.py': CAND + 'main.py'}
ADDED = {'executed29.py': CAND + 'executed29.py', 'tables29.py': CAND + 'tables29.py'}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


layout = (LATER / 'LAYOUT.tsv').read_bytes()
assert sha(layout) == '14ce4545b25aac7713fb4156a70e476b912d1f14fba5f7ddbc7ac7f4379ac8c8'
entry = (LATER / 'entry24.py').read_bytes()
assert sha(entry) == 'e494d83561e52224c0ccf7b4d709d8a2eb352e578a00fafa1039db45817e3b7a'
rows = [line.split('\t') for line in layout.decode().splitlines()]
assert len(rows) == 74 and all(len(r) == 3 for r in rows) and len({r[0] for r in rows}) == 74
checks, bad = [], 0
old_ok = 0
for name, pin, src in rows:           # the 74 original rows against the files they name
    p = T5 / src
    ok = p.is_file() and sha(p.read_bytes()) == pin
    old_ok += ok
    if not ok:
        bad += 1
        checks.append('ORIGINAL ROW DIFFERS\t%s\t%s' % (name, src))
new = []
for name, pin, src in rows:
    if name in REPIN:
        src = REPIN[name]
        pin = sha((T5 / src).read_bytes())
    new.append([name, pin, src])
for name, src in ADDED.items():
    assert name not in {r[0] for r in new}
    new.append([name, sha((T5 / src).read_bytes()), src])
pins ={r[0]: r[1] for r in new}
assert len(new) == len(pins) == 76
new_ok = sum((T5 / src).is_file() and sha((T5 / src).read_bytes()) == pin for _, pin, src in new)
raw = ''.join('\t'.join(r) + '\n' for r in new).encode()
# linkage that entry.bind241 will demand, checked here on the bytes
link = (T5 / REPIN['bridge/link18.py']).read_text('utf-8')
link_ok = all(("%s='%s'" % (k, pins[n])) in link for k, n in (
    ('MERGED', J + 'main_candidate_CL1318.py'), ('PAPER', J + 'paper1309.py'), ('CALL', 'same_pass.py')))
main_text = (T5 / REPIN[J + 'main_candidate_CL1318.py']).read_text('utf-8')
tables29 = (T5 / ADDED['tables29.py']).read_text('utf-8')
call_ok = ('import tables29\n' in main_text and 'tables29.t1(products,j,1e-9)' in main_text
           and 'import tables21\n' not in main_text
           and 'import tables21 as base' in tables29 and 'import executed29 as e' in tables29)
# the unchanged shared files: same bytes in the T1 layout and in the files da29/r2 was tested with
same_tables21 = pins['tables21.py'] == sha((T5 / 'cl1321_keyan10/candidate/t1/tables21.py').read_bytes())
e = entry.decode('utf-8')
e = once(e, "LAYOUT='14ce4545b25aac7713fb4156a70e476b912d1f14fba5f7ddbc7ac7f4379ac8c8'", "LAYOUT='%s'" % sha(raw))
e = once(e, "need(len(pins)==74 and sys.version_info>=(3,10))",
         "need(len(pins)==76 and sys.version_info>=(3,10))\n"
         "    # CL1329: the two added files of the executed-window fields, checked on disk before any load.\n"
         "    for name in ('executed29.py','tables29.py'):\n"
         "        need(sha256((root/name).read_bytes()).hexdigest()==pins[name])")
e = once(e, '"""Dormant T1 binding.', '"""Dormant T1 binding, CL1329 candidate of Research 11 derived from entry24.py (not reviewed).\n')
OUT.mkdir()
for name, data in (('LAYOUT29.tsv', raw), ('entry29.py', e.encode('utf-8'))):
    with (OUT / name).open('xb') as f:
        f.write(data)
report = ['original layout rows 74, files with the pinned bytes %d' % old_ok,
          'new layout rows %d, files with the pinned bytes %d' % (len(new), new_ok),
          're-pinned: ' + '; '.join('%s -> %s %s' % (n, s, pins[n]) for n, s in REPIN.items()),
          'added: ' + '; '.join('%s -> %s %s' % (n, s, pins[n]) for n, s in ADDED.items()),
          'link18 MERGED/PAPER/CALL equal the new layout pins: %s' % link_ok,
          'main calls tables29.t1 and no longer tables21 directly; tables29 imports tables21 and executed29: %s' % call_ok,
          'tables21.py pin equals the file the candidate was tested with: %s' % same_tables21,
          'LAYOUT29.tsv %s %d' % (sha(raw), len(raw)),
          'entry29.py %s %d' % (sha(e.encode('utf-8')), len(e.encode('utf-8'))),
          'slim K6 timing-tree files (tree E) in this T1 layout: none; cl240_core, draws, reader_r2 keep the original pins %s' % (
              (pins['cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl240_core.py'][:8],
               pins['cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/draws.py'][:8],
               pins['cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py'][:8]),),
          'RESULT %s' % ('PASS' if bad == 0 and old_ok == 74 and new_ok == 76 and link_ok and call_ok and same_tables21 else 'FAIL')] + checks
with (OUT / 'LAYOUT29_CHECK.txt').open('x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(report) + '\n')
print('\n'.join(report))
