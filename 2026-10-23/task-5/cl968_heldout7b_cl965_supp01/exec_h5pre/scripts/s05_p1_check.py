"""CL968 supplement 05 acceptance check P1: only the planned dev members are present under <dbroot>.
usage: python -I -B s05_p1_check.py <dbroot> <members file>
Walks <dbroot> (a directory this task created) and compares the set of regular files ending in .db, as paths relative
to <dbroot>, with the planned member paths. PASS iff the two sets are equal (so: extracted count = planned count,
no extra .db, none missing). Also counts non-.db files and leftover .part files (reported, not part of the verdict
except .part, which means an unfinished extraction and fails). Prints counts only, never a path.
Last line: 'P1 VERDICT: PASS' or 'P1 VERDICT: FAIL'.
"""
import os, sys

dbroot, members_file = sys.argv[1:3]
plan = set()
for line in open(members_file, encoding='utf-8').read().splitlines():
    if line.strip():
        plan.add(line.split(' ', 1)[1])
found_db, other, parts = set(), 0, 0
for d, _, fs in os.walk(dbroot):
    for f in fs:
        rel = os.path.relpath(os.path.join(d, f), dbroot).replace(os.sep, '/')
        if not os.path.isfile(os.path.join(d, f)) or os.path.islink(os.path.join(d, f)):
            other += 1
        elif f.endswith('.db'):
            found_db.add(rel)
        elif f.endswith('.part'):
            parts += 1
        else:
            other += 1
extra = found_db - plan
missing = plan - found_db
print('planned members: %d' % len(plan))
print('.db files found under dbroot: %d; in plan: %d; extra (not in plan): %d; planned but missing: %d'
      % (len(found_db), len(found_db & plan), len(extra), len(missing)))
print('other files (not .db, not .part, or not regular): %d; leftover .part files: %d' % (other, parts))
ok = found_db == plan and parts == 0 and len(plan) > 0
print('P1 VERDICT: %s' % ('PASS' if ok else 'FAIL'))
