"""CL539 R2 condition 1: why did the five probe items of s15_rehearse_counts_v1.py differ?  Raw values only; judges nothing.
Prints the whole probe reading in the world that the failing items used (v3.1 waiting), and the command lines it classified."""
import json
import sys

import s14_world_lib_v3 as w

sys.path.insert(0, '/pkg/remote')
import watch_v5_1  # noqa: E402

watch_v5_1.COMMAND = ['/usr/bin/python3', '-I', '-S', '-']
w.fresh(prods=w.products(15))
row = watch_v5_1.reading((w.PKG / 'remote/watch_probe_v5_1.py').read_bytes())
print('PROBE_RAW %s' % json.dumps(row, sort_keys=True))
for version in (1, 2):
    for pid in w.daemons(version):
        print('PROC v3.%d pid=%d argv=%r' % (version, pid, w.argv(pid)))
print('PROBE_EXPECTS argv=%r' % [w.PY, '-B', 'tools/formal_daemon_v3_2.py'])
w.end_all()
print('COUNTS_DIAG_PRINTED')
