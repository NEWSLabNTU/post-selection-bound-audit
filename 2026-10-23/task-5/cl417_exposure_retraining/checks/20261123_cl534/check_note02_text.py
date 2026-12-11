"""The named note 02 r2 file against the copy embedded in CL534's ruling; both bound by SHA.  Opens these two named files only.

Compared: the lines that are not blank, trailing blanks removed, from the note's title to the end.  usage: python -I -B check_note02_text.py"""
import difflib, hashlib, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
D = 'D:/Codex/2026-10-23/task-5/cl534_server_first_and_three_rulings/'
FILES = (('ruling', D + 'RULING_CL417_HARNESS_V2.md', '1610498982daf2c2bd48ec9eb21af38042e513e44017ba69f5722e73a4c178b1'),
         ('note', D + 'NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md', '60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185'))
got = {}
for tag, path, want in FILES:
    with open(path, 'rb') as f:
        data = f.read()
    seen = hashlib.sha256(data).hexdigest()
    print('SHA', tag, seen, 'as named' if seen == want else 'DIFFERS from the named one')
    lines = [x.rstrip() for x in data.decode('utf-8').splitlines() if x.strip()]
    first = next((i for i, x in enumerate(lines) if x.startswith('# ') and '02' in x and '核对纪律' in x), None)
    got[tag] = (seen == want, lines[first:] if first is not None else [])
diff = list(difflib.unified_diff(got['ruling'][1], got['note'][1], 'embedded', 'named file', lineterm='', n=0))
print('lines embedded=%d file=%d differing_diff_lines=%d' % (len(got['ruling'][1]), len(got['note'][1]), len(diff)))
for x in diff:
    print(x)
ok = all(v[0] for v in got.values()) and not diff and got['note'][1]
print('RESULT', 'SAME' if ok else 'DIFFERENT')
sys.exit(0 if ok else 10)
