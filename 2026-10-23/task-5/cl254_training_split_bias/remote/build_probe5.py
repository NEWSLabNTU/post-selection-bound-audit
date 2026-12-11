import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(os.path.dirname(HERE))
t = open(os.path.join(HERE, 's_probe4.template.sh'), 'rb').read().replace(b'\r\n', b'\n').decode('utf-8')
b = base64.b64encode(open(os.path.join(T5, 'cl133_dev_to_241_and_783', 'evidence', 'step2', 'a3_783.csv'), 'rb').read()).decode()
i = t.index('echo "--- dev ego rule')
t = 'date -Iseconds\n' + t[i:]
t = t.replace("A3B64='__B64__' ", '')
old = "raw = base64.b64decode(os.environ['A3B64'])"
assert old in t
t = t.replace(old, "raw = base64.b64decode('" + b + "')")
assert '__B64__' not in t
open(os.path.join(HERE, 's_probe5.sh'), 'wb').write(t.encode('utf-8'))
print('written', len(t))
