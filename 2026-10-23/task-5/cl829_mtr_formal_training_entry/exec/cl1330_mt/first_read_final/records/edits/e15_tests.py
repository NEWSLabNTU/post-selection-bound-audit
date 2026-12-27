"""Edit 15: four expectations of old tests. The conditions of the release are the owner's five lines with the names of the two acceptance programs of this
version; F_decision is a name of the store that the acceptance does not ask for; a stand-in release says that it is not label-free."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]
for name, pairs in {
 'records/A_store_release/test_release.py': [
   ("('one more', dict(seeds={}), 'labels')", "('one more', dict(seeds=1), 'labels')"),
   ("check('conditions = lines 56 to 60 of the delivery c29eb015', (sha(source)[:8], r.CONDITIONS == source.decode().split('\\n')[55:60]), ('c29eb015', True))",
    "lines = [x.replace('check_records40.py', 'check_records42.py').replace('check_extra40.py', 'check_extra42.py') for x in source.decode().split('\\n')[55:60]]\n"
    "check('conditions = lines 56 to 60 of the delivery c29eb015, the names of two programs changed', (sha(source)[:8], r.CONDITIONS == lines, [i for i, x in enumerate(lines) if x != source.decode().split('\\n')[55 + i]]), ('c29eb015', True, [2, 4]))")],
 'records/A_store_release/test_store.py': [("set(records.ALL) | {'F', 'C'})", "set(records.ALL) | {'F', 'C', 'F_decision'})"), ("the eleven names = those check_records42 knows", "the eleven names = those check_records42 asks for, F, C and F_decision")],
 'records/split21.py': [("mode='made-up')", "mode='made-up', free=False)")], 'records/stand_in17.py': [("mode='made-up')", "mode='made-up', free=False)")],
 'records/final26.sh': [('for k in $("$P" -B -X utf8 "$R/records/state26.py" list); do', 'for k in $2; do')]}.items():
    p = R / name
    t = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:80])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
print('done')
