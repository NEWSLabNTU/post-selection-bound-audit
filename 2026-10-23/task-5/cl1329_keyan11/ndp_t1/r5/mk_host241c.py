"""Make ndp_t1/r5/host241c/t1_run.py (r6) from host241b/t1_run.py r5b (research 11, 2026-12-24, PC only).
SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md (43ab8a21...) section 1 item 1 (FORMAL_BYTES 34,359,738,368) and section 2
(the entry becomes entry36, which enters seal36 first).  Each replacement must occur exactly once; the file is written
exclusively.  t1_prog36.py, t1_site.py and t1_outer.py stay r5b's bytes (host241b)."""
import hashlib
from pathlib import Path

R5 = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()
r5b = (R5 / 'host241b/t1_run.py').read_bytes().decode('utf-8')
assert sha(r5b.encode()) == 'cf227ab52c21e9f8cd553a9d3e22aa0a2dfd9d536fb9ba417cf4cbaedd68b4e7'


def rep(t, old, new):
    assert t.count(old) == 1, old[:70]
    return t.replace(old, new)


r6 = rep(r5b, '''in place of t1_prog35.
No other change.
Exit codes:''', '''in place of t1_prog35.
No other change.
Version r6 (ndp_t1/r5/host241c; SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md 43ab8a21..., sections 1 and 2): the entry
is r6 (entry36, which enters seal36 first: each seed's early seal before its policy training); seal36 joins the module
place check and the watch list; result.json carries seal_log; FORMAL_BYTES is 34,359,738,368 (32 GiB, SUPP03 section 1
item 1).  No other change.
Exit codes:''')
r6 = rep(r6, '''FORMAL_BYTES = None                 # set from the measured peaks before any formal session (SUPP02 section 1)''',
         '''FORMAL_BYTES = 34359738368          # 32 GiB, SUPP03 section 1 item 1 (from the measured peaks, SUPP02 section 1)''')
r6 = rep(r6, '''WATCH = ('tables29', 'tables21', 'executed29', 'gain20', 'main', 'fde33', 'flags31', 'win35')''',
         '''WATCH = ('tables29', 'tables21', 'executed29', 'gain20', 'main', 'fde33', 'flags31', 'win35', 'seal36')''')
r6 = rep(r6, '''    import entry35 as t
''', '''    import entry36 as t
''')
r6 = rep(r6, '''flags31, fde33, win35, accept30, t1_judge_r2
    import site_custody, t1_prog36''', '''flags31, fde33, win35, accept30, t1_judge_r2, seal36
    import site_custody, t1_prog36''')
r6 = rep(r6, '''    for mod in (t, site, bind_pc, training30, env_link_pc, flags31, fde33, win35, accept30, t1_judge_r2, t1_prog36):''',
         '''    for mod in (t, site, bind_pc, training30, env_link_pc, flags31, fde33, win35, seal36, accept30, t1_judge_r2,
                t1_prog36):''')
r6 = rep(r6, '''    result['win_log'] = [list(map(str, x)) for x in win35.LOG]
''', '''    result['win_log'] = [list(map(str, x)) for x in win35.LOG]
    result['seal_log'] = [list(map(str, x)) for x in seal36.LOG]
''')
assert 'import entry35' not in r6 and r6.count('seal36') == 6
(R5 / 'host241c').mkdir()
with open(R5 / 'host241c' / 't1_run.py', 'xb') as f:
    f.write(r6.encode('utf-8'))
print('t1_run.py', sha(r6.encode('utf-8')))
