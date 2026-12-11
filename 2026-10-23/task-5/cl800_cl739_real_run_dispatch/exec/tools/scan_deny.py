"""CL800 tool: applies the SSH wrapper's own DENY and RM patterns (imported from ssh_log.py, not copied) to a script and
prints every match with its line number, so a refusal can be explained and a payload re-encoded before sending.
usage: python -I -B scan_deny.py T5_ROOT SCRIPT"""
import importlib.util
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
T5, script = sys.argv[1:3]
spec = importlib.util.spec_from_file_location('ssh_log_patterns', os.path.join(T5, 'cl131_post_seed2_tools', 'phase_b', 'ssh_log.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)          # defines DENY / RM / main only; main() is not called
text = open(script, 'rb').read().decode('utf-8', 'replace')
n = 0
for i, ln in enumerate(text.split('\n'), 1):
    for mt in m.DENY.finditer(ln):
        n += 1
        print('DENY line %d col %d %r in %r' % (i, mt.start(), mt.group(0), ln[max(0, mt.start() - 12):mt.end() + 12]))
for mt in m.RM.finditer(text):
    n += 1
    print('RM %r' % mt.group(0)[:80])
print('MATCHES %d' % n)
