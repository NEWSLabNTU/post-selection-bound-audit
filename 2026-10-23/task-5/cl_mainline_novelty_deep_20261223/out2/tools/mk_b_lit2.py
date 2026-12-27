# -*- coding: utf-8 -*-
"""Write b_lit2.py = lit2.py + two changes. Reason: the OpenReview page 'Verifying your browser' came back with status 200 and lit2.py took it for a normal page (23:27)."""
import io, sys
s = io.open('lit2.py', encoding='utf-8').read()
def sub(a, b):
    global s; assert s.count(a) == 1, (a[:50], s.count(a)); s = s.replace(a, b)
sub('WALL = re.compile(r"just a moment', 'CLOSED = {"openreview.net", "api2.openreview.net", "api.openreview.net"}     # verification page met on this site: nothing more is requested from it in this run\nWALL = re.compile(r"verifying your browser|complete the (?:check|verification) (?:below|above)|please complete the security check|just a moment')
sub('''    if c in refused():''', '''    if host in CLOSED: print("  NOT REQUESTED (site closed for this run): " + url); return None, "site_closed", "blocked_by_list"
    if c in refused():''')
import os
if os.path.exists('b_lit2.py'): sys.exit('exists')
io.open('b_lit2.py', 'w', encoding='utf-8', newline='\n').write(s)
