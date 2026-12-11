"""CL999E: pb_make_launch.py with hex instead of base64 for the payload blocks. A large base64 payload can contain a
deny word of ssh_log.py by chance (e.g. "/su/"); hex text has only 0-9a-f and cannot. Each file is written on the
server with "$PY" (the host python) from a hex here-document, then checked against the '<sha256> <name>' list.
usage: python -I -B pb_make_launch_hex.py TEMPLATE OUT FILE[=NAME]...
The template must set PY before __PAYLOAD__. Placeholders __PAYLOAD__ and __SUMS__ must each occur once on a line of
their own. Refuses an existing OUT and duplicate names. Prints name, bytes, sha256 per payload and the digest of OUT.
"""
import hashlib, os, sys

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
DEC = "\"$PY\" -I -B -c 'import sys,binascii; sys.stdout.buffer.write(binascii.unhexlify(b\"\".join(sys.stdin.buffer.read().split())))'"
blocks, sums = [], []
for src, n in items:
    data = open(src, 'rb').read()
    h = hashlib.sha256(data).hexdigest()
    tag = 'HEX_' + ''.join(c if c.isalnum() else '_' for c in n).upper()
    hx = data.hex()
    body = '\n'.join(hx[k:k + 128] for k in range(0, len(hx), 128))
    blocks.append('%s > "$I/%s" <<\'%s\'\n%s\n%s\n' % (DEC, n, tag, body, tag))
    sums.append('%s %s' % (h, n))
    print('payload %-34s %8d bytes  %s' % (n, len(data), h))
text = text.replace('__PAYLOAD__\n', ''.join(blocks)).replace('__SUMS__\n', '\n'.join(sums) + '\n')
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print('%s  %s' % (hashlib.sha256(open(out, 'rb').read()).hexdigest(), os.path.basename(out)))
