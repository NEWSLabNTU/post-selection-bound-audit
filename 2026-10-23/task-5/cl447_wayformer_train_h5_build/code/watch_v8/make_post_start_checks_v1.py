#!/usr/bin/env python3
"""CL447 watch v8: the two post-start checks, derived from v7's (kept as they are).

check_start_v3.py from check_start_v2.py: the running watch must be v8, and the saved release output must also end READY.
first_poll_v3.py from first_poll_v2.py: the stages printed are those of the last four batches.
Nothing else changes.  argv: <code/watch_v7 dir> <out dir>
"""
import os
import sys

sys.dont_write_bytecode = True
SRC, DST = sys.argv[1:3]
CHANGES = {
    ('check_start_v2.py', 'check_start_v3.py'): [
        ('"""CL447 watch v7: what was checked after it was started (read-only, local).',
         '"""CL447 watch v8: what was checked after it was started (read-only, local).\n\n'
         'v3, from check_start_v2.py by code/watch_v8/make_post_start_checks_v1.py: v8 for v7, and C3 also needs READY.'),
        ("check('C3 rehearsal', re.search(",
         "check('C3 release READY', t.rstrip('\\n').split('\\n')[-1] == 'RELEASE READY_TO_START')\n"
         "check('C3 rehearsal', re.search("),
        ("check('C4 only v7 is running', running and all(x.endswith(':v7') for x in running), running)",
         "check('C4 only v8 is running', running and all(x.endswith(':v8') for x in running), running)"),
        ("check('C4 v7 ended with a report (EXITED_WITH_REPORT)'",
         "check('C4 v8 ended with a report (EXITED_WITH_REPORT)'"),
    ],
    ('first_poll_v2.py', 'first_poll_v3.py'): [
        ('v2, supersedes first_poll_v1.py',
         'v3, from first_poll_v2.py by code/watch_v8/make_post_start_checks_v1.py: batches 0017..0020 for 0015, 0016.\n'
         'v2, supersedes first_poll_v1.py'),
        ("for batch in ('0015', '0016'):", "for batch in ('0017', '0018', '0019', '0020'):"),
    ],
}
for (src, dst), changes in CHANGES.items():
    s = open(os.path.join(SRC, src), encoding='utf-8').read()
    for old, new in changes:
        if s.count(old) != 1:
            sys.exit('not exactly once in %s: %s' % (src, old[:60]))
        s = s.replace(old, new)
    with open(os.path.join(DST, dst), 'x', encoding='utf-8', newline='\n') as f:
        f.write(s)
    print('WRITTEN', dst)
