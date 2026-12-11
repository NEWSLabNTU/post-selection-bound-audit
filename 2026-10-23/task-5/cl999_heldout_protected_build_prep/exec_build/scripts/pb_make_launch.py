"""CL999B: build a self-contained launch script from a template: one base64 block per payload file (written to
"$I/<name>" with base64 -d) and a '<sha256> <name>' list the script checks before launching anything.
usage: python -I -B pb_make_launch.py TEMPLATE OUT FILE[=NAME]...
Placeholders __PAYLOAD__ and __SUMS__ must each occur once on a line of their own. Refuses an existing OUT and
duplicate names. Prints name, bytes, sha256 per payload and the digest of OUT.
"""
import base64, hashlib, os, sys

tpl, out = sys.argv[1:3]
specs = sys.argv[3:]
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
items = []
for s in specs:
    src, _, name = s.partition('=')
    items.append((src, name or os.path.basename(src)))
names = [n for _, n in items]
if len(set(names)) != len(names):
    print('STOP: duplicate name'); sys.exit(2)
text = open(tpl, encoding='utf-8', newline='').read()
for ph in ('__PAYLOAD__\n', '__SUMS__\n'):
    if text.count(ph) != 1:
        print('STOP: placeholder %r not found once' % ph); sys.exit(2)
blocks, sums = [], []
for src, n in items:
    data = open(src, 'rb').read()
    h = hashlib.sha256(data).hexdigest()
    tag = 'B64_' + ''.join(c if c.isalnum() else '_' for c in n).upper()
    blocks.append('base64 -d > "$I/%s" <<\'%s\'\n%s%s\n' % (n, tag, base64.encodebytes(data).decode('ascii'), tag))
    sums.append('%s %s' % (h, n))
    print('payload %-34s %8d bytes  %s' % (n, len(data), h))
text = text.replace('__PAYLOAD__\n', ''.join(blocks)).replace('__SUMS__\n', '\n'.join(sums) + '\n')
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print('%s  %s' % (hashlib.sha256(open(out, 'rb').read()).hexdigest(), os.path.basename(out)))
