"""Make ndp_t1/r5/host241d/t1_run.py (r7) from host241c/t1_run.py r6 (d0ec7336...) (research 11, 2026-12-24, PC only).
The entry becomes entry37 (seal37 in place of seal36; see mk_seal37.py for the cause, the r07 walk on 241).  seal37
replaces seal36 in the import, the module place check, the watch list and result.json's seal_log.  Nothing else changes;
t1_prog36.py, t1_site.py and t1_outer.py stay r5b's bytes (host241b).  Each replacement must occur exactly once; the file
is written exclusively."""
import hashlib
from pathlib import Path

R5 = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()
r6 = (R5 / 'host241c/t1_run.py').read_bytes().decode('utf-8')
assert sha(r6.encode()) == 'd0ec73361367d4aa81fff5a9f28c224fcbb004ddbe44d2d3c6ee8656f674e387'


def rep(t, old, new):
    assert t.count(old) == 1, old[:70]
    return t.replace(old, new)


r7 = rep(r6, '''item 1).  No other change.
Exit codes:''', '''item 1).  No other change.
Version r7 (ndp_t1/r5/host241d, 2026-12-24): the entry is r7 (entry37 with seal37: the rows' object-id lists 'slots'
and 'outside' pass the seal's no-coordinates check when every entry is an integer; on 241 the r07 walk refused every
seal on them).  seal37 replaces seal36 in the import, the module place check, the watch list and seal_log.  No other
change.
Exit codes:''')
r7 = rep(r7, """'flags31', 'win35', 'seal36')""", """'flags31', 'win35', 'seal37')""")
r7 = rep(r7, '''    import entry36 as t
''', '''    import entry37 as t
''')
r7 = rep(r7, '''accept30, t1_judge_r2, seal36
''', '''accept30, t1_judge_r2, seal37
''')
r7 = rep(r7, '''fde33, win35, seal36, accept30, t1_judge_r2,''', '''fde33, win35, seal37, accept30, t1_judge_r2,''')
r7 = rep(r7, '''for x in seal36.LOG]''', '''for x in seal37.LOG]''')
code = r7.split('Exit codes:', 1)[1]
assert 'seal36' not in code and 'entry36' not in code and code.count('seal37') == 4 and code.count('import entry37 as t') == 1 and '\r' not in r7
(R5 / 'host241d').mkdir()
with open(R5 / 'host241d' / 't1_run.py', 'xb') as f:
    f.write(r7.encode('utf-8'))
print('t1_run.py', sha(r7.encode('utf-8')))
