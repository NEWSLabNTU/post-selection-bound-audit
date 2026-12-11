"""Build r11_243_launch.sh from r11_243_launch.sh.in: one base64 block per input file (written straight to
$R/inputs/<name> with base64 -d) and a list '<sha256> <name>' checked on 243 before launch.
usage: python -I -B make_r11_script.py <template> <out script (new)> <file>...
Each <file> goes to inputs/<basename>. Prints name, bytes and sha256 of every input and the digest of the output.
Stops (exit 2) if the output exists, a placeholder is not found exactly once, or two inputs share a basename.
"""
import base64, hashlib, os, sys

tpl, out = sys.argv[1:3]
files = sys.argv[3:]
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
names = [os.path.basename(f) for f in files]
if len(set(names)) != len(names):
    print('STOP: duplicate basename'); sys.exit(2)
text = open(tpl, encoding='utf-8', newline='').read()
for ph in ('__PAYLOAD__\n', '__SUMS__\n'):
    if text.count(ph) != 1:
        print('STOP: placeholder %r not found once' % ph); sys.exit(2)
blocks, sums = [], []
for f, n in zip(files, names):
    data = open(f, 'rb').read()
    h = hashlib.sha256(data).hexdigest()
    b = base64.encodebytes(data).decode('ascii')
    tag = 'B64_' + n.replace('.', '_').upper()
    blocks.append('base64 -d > "$R/inputs/%s" <<\'%s\'\n%s%s\n' % (n, tag, b, tag))
    sums.append('%s %s' % (h, n))
    print('%-22s %8d bytes  %s' % (n, len(data), h))
text = text.replace('__PAYLOAD__\n', ''.join(blocks)).replace('__SUMS__\n', '\n'.join(sums) + '\n')
open(out, 'w', encoding='utf-8', newline='\n').write(text)
print('%s  %s' % (hashlib.sha256(open(out, 'rb').read()).hexdigest(), os.path.basename(out)))
