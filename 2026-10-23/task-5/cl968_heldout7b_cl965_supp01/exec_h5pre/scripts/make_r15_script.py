"""Build r15_243_launch.sh from r15_243_launch.sh.in: one base64 block per new input file (written to
$R/inputs06/<name> with base64 -d) and a list '<sha256> <path under $R>' checked on 243 before launch, made of the
new inputs (inputs06/<name>) followed by the reused supplement 05 inputs read from FIXED (lines '<sha256> inputs/<name>').
usage: python -I -B make_r15_script.py <template> <out script (new)> <fixed sums file> <file>...
Prints name, bytes and sha256 of every new input, the fixed lines, and the digest of the output.
Stops (exit 2) if the output exists, a placeholder is not found exactly once, two inputs share a basename, or a fixed
line is not '<64 hex> inputs/<name>'.
"""
import base64, hashlib, os, re, sys

tpl, out, fixed = sys.argv[1:4]
files = sys.argv[4:]
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
names = [os.path.basename(f) for f in files]
if len(set(names)) != len(names):
    print('STOP: duplicate basename'); sys.exit(2)
fixed_lines = [l.strip() for l in open(fixed, encoding='utf-8') if l.strip()]
for l in fixed_lines:
    if not re.fullmatch(r'[0-9a-f]{64} inputs/[A-Za-z0-9_.]+', l):
        print('STOP: bad fixed line %r' % l); sys.exit(2)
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
    blocks.append('base64 -d > "$R/inputs06/%s" <<\'%s\'\n%s%s\n' % (n, tag, b, tag))
    sums.append('%s inputs06/%s' % (h, n))
    print('new    %-22s %8d bytes  %s' % (n, len(data), h))
for l in fixed_lines:
    print('reused %s' % l)
text = text.replace('__PAYLOAD__\n', ''.join(blocks)).replace('__SUMS__\n', '\n'.join(sums + fixed_lines) + '\n')
open(out, 'w', encoding='utf-8', newline='\n').write(text)
print('%s  %s' % (hashlib.sha256(open(out, 'rb').read()).hexdigest(), os.path.basename(out)))
