"""Make ndp_t1/r5/entry36/entry36.py from entry35.py (3c9bb7a2...) with seal36 pinned and entered first (research 11,
2026-12-23, PC only).  usage: mk_entry36.py <seal36 sha256>.  Each replacement must occur exactly once."""
import hashlib, sys
from pathlib import Path

R5 = Path(__file__).resolve().parent
t = (R5 / 'entry35' / 'entry35.py').read_bytes().decode('utf-8')
assert hashlib.sha256(t.encode()).hexdigest() == '3c9bb7a2a511ee4e0931fc2e03024625081d38f72c05fb95fd16082d593deb84'


def rep(old, new):
    global t
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)


rep('''fde33.py are r4's bytes.  No reader byte and no other check changed.
"""''', '''fde33.py are r4's bytes.  No reader byte and no other check changed.

Version r6 (research 11, 2026-12-23, ndp_t1/r5/entry36): copies r5 (entry35.py 3c9bb7a2...) and adds seal36 (pinned in
MODULES), entered first, before win35, flags31 and fde33: before each seed's policy training it writes the seed's
private files without the policy controls into <out>/early_seal/<seed>/, and after main.private compares them with the
final files (SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md, ed9732bc..., section 2).  win35.py, accept30.py,
flags31.py and fde33.py are r5's bytes.  No reader byte and no other check changed.
"""''')
rep("""         'win35':'b400a7d51a23ca9b94b06b5f7efb0d1962d2e2a758c47e3b9778649d13673356'}""",
    """         'win35':'b400a7d51a23ca9b94b06b5f7efb0d1962d2e2a758c47e3b9778649d13673356',
         'seal36':'""" + sys.argv[1] + """'}""")
rep("""    import main,parent30,paper1309,paper23,paper24,paper29,training30,env_link_pc,bind_pc,flags31,fde33,win35
""", """    import main,parent30,paper1309,paper23,paper24,paper29,training30,env_link_pc,bind_pc,flags31,fde33,win35,seal36
""")
rep("""    import main,parent30,paper1309,training30,env_link_pc,flags31,fde33,win35
""", """    import main,parent30,paper1309,training30,env_link_pc,flags31,fde33,win35,seal36
""")
rep("""        with win35.attached(main), flags31.attached(main), fde33.attached(main,out):
""", """        with seal36.attached(main,out), win35.attached(main), flags31.attached(main), fde33.attached(main,out):
""")
assert '\\r' not in t
with open(R5 / 'entry36' / 'entry36.py', 'xb') as f:
    f.write(t.encode('utf-8'))
print('entry36', hashlib.sha256(t.encode('utf-8')).hexdigest())
