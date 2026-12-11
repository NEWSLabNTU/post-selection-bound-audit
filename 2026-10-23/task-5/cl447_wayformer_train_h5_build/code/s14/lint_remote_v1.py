#!/usr/bin/env python3
"""CL447 supplement 14: scan a remote script with the SSH wrapper's own patterns before it is sent.
Reads only; exit 1 if the wrapper would refuse it, or if it holds any removing, moving or signalling command.
argv: <script>..."""
import importlib.util
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(HERE, '..', '..', '..', 'cl131_post_seed2_tools', 'phase_b', 'ssh_log.py')
spec = importlib.util.spec_from_file_location('ssh_log_wrapper', W)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
MORE = re.compile(r'(^|[\s;&|(])(rm|rmdir|mv|unlink|shred|truncate|kill|pkill)\s', re.M)
bad = 0
for p in sys.argv[1:]:
    t = open(p, 'rb').read().decode('utf-8')
    hits = [x.group(0) for x in m.DENY.finditer(t)] + m.RM.findall(t) + [x.group(0) for x in MORE.finditer(t)]
    bad += bool(hits)
    print('LINT', os.path.basename(p), 'CLEAN' if not hits else 'HITS %r' % hits)
sys.exit(1 if bad else 0)
