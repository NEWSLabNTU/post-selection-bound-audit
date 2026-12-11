"""Would remote/ssh142.py send these files?  Uses that wrapper's own two regexes, imported from it.
usage: python s13_guard_check_v1.py FILE[:allow-term-own] ..."""
import importlib.util
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('ssh142', H / 'remote/ssh142.py')
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
bad = 0
for arg in sys.argv[1:]:
    rel, _, flag = arg.partition(':')
    text = (H / rel).read_bytes().decode('utf-8')
    checked = re.sub(r'kill -TERM "\$p"', '', text) if flag == 'allow-term-own' else text
    deny = g.DENY.search(checked)
    rm = [m for m in g.RM.findall(text)]
    ok = not deny and not rm and '\r' not in text
    bad += not ok
    print('%s %s deny=%r rm=%r cr=%d flag=%s' % ('OK  ' if ok else 'DIFF', rel, deny and deny.group(0), rm, text.count('\r'), flag or '-'))
print('GUARD_CHECK files=%d differences=%d' % (len(sys.argv) - 1, bad))
raise SystemExit(1 if bad else 0)
