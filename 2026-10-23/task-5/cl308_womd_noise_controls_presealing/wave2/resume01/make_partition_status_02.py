# -*- coding: utf-8 -*-
"""Supersedes make_partition_status.py, which is kept unchanged.

Why, written before this runs: the first version grouped co-residents by (user, memory), so one process whose memory
moved was listed once per reading and read like several processes (STATUS_W2_PARTITION_N1_1.md).  Changes, each applying
exactly once: (a) group by (user, pid), show the memory range; (b) if the partition already has a status file, write an
_r2 file that names what it supersedes.  No checked or compared value changes.

usage: make_partition_status_02.py METHOD A     as make_partition_status.py
"""
import difflib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent
old = (S / 'make_partition_status.py').read_text(encoding='utf-8')
changes = [
    ("occ.setdefault((user, mib), set()).add(pid)", "occ.setdefault((user, pid), set()).add(int(mib))"),
    ("'，'.join('%s %s MiB ×%d' % (u, m, len(p)) for (u, m), p in sorted(occ.items()))",
     "'，'.join('%s（pid %s）%s MiB' % (u, i, '%d–%d' % (min(m), max(m)) if len(m) > 1 else min(m))\n"
     "                 for (u, i), m in sorted(occ.items()))"),
    ("with open(out, 'xb') as f:",
     "if out.exists():\n"
     "    doc += '\\n本版取代 `%s`（`%s`），' % (out.name, hashlib.sha256(out.read_bytes()).hexdigest())\n"
     "    doc += '只改共卡一行的归并：按进程，不按读数。\\n'\n"
     "    out = out.with_name(out.stem + '_r2.md')\n"
     "with open(out, 'xb') as f:"),
]
new = old
for a, b in changes:
    if new.count(a) != 1:
        sys.exit('STOP: change does not apply exactly once: %s' % a[:50])
    new = new.replace(a, b)
sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True), 'make_partition_status.py',
                                           'make_partition_status.py as amended by _02', n=0))
sys.stdout.flush()
exec(compile(new, 'make_partition_status.py (as amended by _02)', 'exec'),
     {'__name__': '__main__', '__file__': str(S / 'make_partition_status.py')})
