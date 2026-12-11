#!/usr/bin/env python3
"""CL447 watch v8: two derived scripts (their sources are kept).

check_start_v4.py from v3.  Why changed (critic-02): C5 passed on a round in which SSH failed and nothing was judged; it
now also needs rc 0 and the state's markers.  Nothing is compared less.
d243_write_to_expect_v2.sh from v1.  Why changed: v1 hashed the config at code/ and printed "No such file"; the driver's
own command line in that output shows inputs/.  Only that path changes.  Not sent to 243: proposed for a ruling.
argv: <code/watch_v8 dir>
"""
import os
import sys

sys.dont_write_bytecode = True
D = sys.argv[1]
CHANGES = {
    ('check_start_v3.py', 'check_start_v4.py'): [
        ('v3, from check_start_v2.py by',
         'v4, from v3 by code/watch_v8/make_derived_v2.py: C5 also needs rc 0 and the state markers.\n'
         'v3, from check_start_v2.py by'),
        ("    check('C5 first poll = logged stderr', meta['host']",
         "    check('C5 first poll was judged (rc 0, markers)', meta.get('rc') == 0\n"
         "          and '=== progress' in open(POLL + '.txt', encoding='utf-8', errors='replace').read())\n"
         "    check('C5 first poll = logged stderr', meta['host']"),
    ],
    ('d243_write_to_expect_v1.sh', 'd243_write_to_expect_v2.sh'): [
        ('$S/code/wf_config_v5g.json', '$S/inputs/wf_config_v5g.json'),
    ],
}
for (src, dst), changes in CHANGES.items():
    s = open(os.path.join(D, src), encoding='utf-8', newline='').read()
    for old, new in changes:
        if s.count(old) != 1:
            sys.exit('not exactly once in %s: %s' % (src, old[:60]))
        s = s.replace(old, new)
    with open(os.path.join(D, dst), 'x', encoding='utf-8', newline='') as f:
        f.write(s)
    print('WRITTEN', dst)
