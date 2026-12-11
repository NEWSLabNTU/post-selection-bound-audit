#!/usr/bin/env python3
"""CL447, ruling CL556 (3): would the original ssh_log.py accept this script, with and without --allow-term-own?  Sends nothing.

Applies the wrapper's own DENY and RM patterns (imported from the file, not copied) exactly as its main() does:
with --allow-term-own the one form `kill -TERM "$p"` is removed before DENY is searched.  Also prints every line that
holds a signal word, so the reader sees the whole signalling surface.
Expected for remote/s_d13_memwatch_stop.sh (written before the run): without the flag REFUSED (denied word); with the flag
ACCEPTED; exactly one line holds a signal word, and it is `kill -TERM "$p"`.
argv: <wrapper ssh_log.py> <expected wrapper SHA-256> <script>
exit 0 as expected, 1 not
"""
import hashlib
import importlib.util
import re
import sys

sys.dont_write_bytecode = True
W, WSHA, S = sys.argv[1:4]
wsha = hashlib.sha256(open(W, 'rb').read()).hexdigest()
print('WRAPPER %s observed=%s expected=%s' % (W, wsha, WSHA))
spec = importlib.util.spec_from_file_location('ssh_log_wrapper', W)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
raw = open(S, 'rb').read()
text = raw.decode('utf-8', 'replace')
print('SCRIPT %s sha256=%s' % (S, hashlib.sha256(raw).hexdigest()))


def verdict(allow):
    checked = re.sub(r'kill -TERM "\$p"', '', text) if allow else text
    if m.DENY.search(checked):
        return 'REFUSED denied word %r' % m.DENY.search(checked).group(0)
    for r in m.RM.findall(text):
        if not all(any(t.startswith(p) for p in m.ALLOWED_RM) for t in r.split()[1:] if not t.startswith('-')):
            return 'REFUSED rm %r' % r
    return 'ACCEPTED'


plain, allowed = verdict(False), verdict(True)
print('without --allow-term-own: %s' % plain)
print('with    --allow-term-own: %s' % allowed)
sig = [(i, l) for i, l in enumerate(text.split('\n'), 1) if re.search(r'\b(kill|pkill|killall|TERM|HUP|INT|SIGKILL)\b', l)]
for i, l in sig:
    print('SIGNAL_LINE %d: %s' % (i, l.strip()))
ok = (wsha == WSHA and plain.startswith('REFUSED denied word') and allowed == 'ACCEPTED'
      and [l.strip() for _, l in sig if re.search(r'\bkill\b', l)] == ['kill -TERM "$p"'])
print('GUARD_CHECK', 'AS_EXPECTED' if ok else 'NOT_AS_EXPECTED')
sys.exit(0 if ok else 1)
