"""Local, read-only scan of the seed-07 merge/S5 and GPU chain launchers before sending them through ssh142.py.
For each script: the wrapper's own DENY and RM patterns (imported from ssh142.py, not copied), ASCII only, and every
embedded python heredoc (<<'NAME' ... NAME) parses with ast. Prints one line per check and SCAN CLEAN / SCAN FAIL.
usage: python -I -B scan_s07_launchers_local.py SCRIPT [SCRIPT ...]
"""
import ast
import hashlib
import importlib.util
from pathlib import Path
import re
import sys

T5 = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('ssh142', T5 / 'cl471_wayformer_training/remote/ssh142.py')
wrapper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wrapper)
bad = 0
for name in sys.argv[1:]:
    path = Path(name)
    raw = path.read_bytes()
    text = raw.decode('utf-8')
    print('FILE', path.name, hashlib.sha256(raw).hexdigest(), len(raw))
    deny = wrapper.DENY.search(text)
    rms = wrapper.RM.findall(text)
    ascii_ok = all(b < 128 for b in raw)
    print('  DENY', 'none' if deny is None else repr(deny.group(0)))
    print('  RM', rms if rms else 'none')
    print('  ASCII', ascii_ok)
    bad += (deny is not None) + bool(rms) + (not ascii_ok)
    for m in re.finditer(r"<<'([A-Z0-9_]+)'\n(.*?)\n\1\n", text, re.S):
        try:
            ast.parse(m.group(2))
            print('  HEREDOC', m.group(1), 'parses')
        except SyntaxError as error:
            print('  HEREDOC', m.group(1), 'SYNTAX', error)
            bad += 1
print('SCAN', 'CLEAN' if bad == 0 else 'FAIL', bad)
sys.exit(0 if bad == 0 else 1)
