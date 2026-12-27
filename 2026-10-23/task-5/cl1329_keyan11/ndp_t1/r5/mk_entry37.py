"""Make ndp_t1/r5/entry37/entry37.py from entry36/entry36.py (785a348c...) with seal37 in place of seal36 (research 11,
2026-12-24, PC only), and copy entry36's four unchanged modules (accept30, flags31, fde33, win35) into entry37/ with
their digests checked.  usage: mk_entry37.py <seal37 sha256>.  Each replacement must occur exactly once; files are
written exclusively."""
import hashlib
import sys
from pathlib import Path

R5 = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()
t = (R5 / 'entry36' / 'entry36.py').read_bytes().decode('utf-8')
assert sha(t.encode()) == '785a348c0c31002517dfa4cc63ac870d3fbe529af92397f340e62d5d4542c7c8'
assert sha((R5 / 'entry37' / 'seal37.py').read_bytes()) == sys.argv[1]


def rep(old, new):
    global t
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)


rep('''flags31.py and fde33.py are r5's bytes.  No reader byte and no other check changed.
"""''', '''flags31.py and fde33.py are r5's bytes.  No reader byte and no other check changed.

Version r7 (research 11, 2026-12-24, ndp_t1/r5/entry37): copies r6 (entry36.py 785a348c...) with seal37 in place of
seal36 (seal37 lets the rows' object-id lists 'slots' and 'outside' pass its no-coordinates check when every entry is an
integer; on 241 the r07 walk refused every seal on them).  No other change.
"""''')
rep("""         'seal36':'71f3d54227f5e43151716b0b96ea326a0712f2e03f9bd8869a7a487807c86f63'}""",
    """         'seal37':'""" + sys.argv[1] + """'}""")
rep("""bind_pc,flags31,fde33,win35,seal36
    for name,h in MODULES.items()""", """bind_pc,flags31,fde33,win35,seal37
    for name,h in MODULES.items()""")
rep("""    import main,parent30,paper1309,training30,env_link_pc,flags31,fde33,win35,seal36
""", """    import main,parent30,paper1309,training30,env_link_pc,flags31,fde33,win35,seal37
""")
rep("""        with seal36.attached(main,out), win35.attached(main)""", """        with seal37.attached(main,out), win35.attached(main)""")
assert '\r' not in t and "'seal36'" not in t and ',seal36' not in t and 'seal36.' not in t
assert "'seal37':" in t and t.count(',seal37') == 2 and t.count('seal37.attached(') == 1
COPY = {'accept30.py': 'dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d',
        'flags31.py': '4e81e2c8d75bafb70e73661377b347e3d754111d1e32b509156ec930abaea2bc',
        'fde33.py': 'cb9293281c3e3270f6d00cdaeaa3485ae65e76924a0f78d9f3d36fa54a18a1a4',
        'win35.py': 'b400a7d51a23ca9b94b06b5f7efb0d1962d2e2a758c47e3b9778649d13673356'}
for name, h in COPY.items():
    raw = (R5 / 'entry36' / name).read_bytes()
    assert sha(raw) == h, name
    with open(R5 / 'entry37' / name, 'xb') as f:
        f.write(raw)
with open(R5 / 'entry37' / 'entry37.py', 'xb') as f:
    f.write(t.encode('utf-8'))
print('entry37', sha(t.encode('utf-8')))
