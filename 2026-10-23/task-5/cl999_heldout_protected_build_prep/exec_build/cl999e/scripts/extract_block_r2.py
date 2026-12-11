"""CL999E on the PC, r2 of extract_block.py: the END marker may also stand at the end of the last block line (the
243 hex files come from fold, which leaves no final newline, so the console has "<hex>=====END ...=====").
usage: python -I -B extract_block_r2.py CONSOLE BEGIN_MARKER END_MARKER OUT HEXTEXT_SHA256
The block is hexadecimal text; its lines joined by newline (no final newline) must have HEXTEXT_SHA256, the digest of
the hex file printed on the server. OUT gets the decoded bytes and must not exist. Prints bytes and sha256.
"""
import hashlib, sys

src, begin, end, out, want = sys.argv[1:6]
lines = open(src, encoding='utf-8', newline='').read().splitlines()
if lines.count(begin) != 1:
    print('STOP: begin marker not found once'); sys.exit(2)
i = lines.index(begin)
ends = [k for k, l in enumerate(lines) if l.endswith(end)]
if len(ends) != 1 or ends[0] <= i:
    print('STOP: end marker not found once after begin'); sys.exit(2)
j = ends[0]
block = lines[i + 1:j]
last = lines[j][:-len(end)]
if last:
    block.append(last)
text = '\n'.join(block)
got = hashlib.sha256(text.encode('ascii')).hexdigest()
print('hex text sha256 %s; equals the server hex file digest: %s' % (got, 'yes' if got == want else 'no'))
if got != want:
    print('STOP: hex text digest differs'); sys.exit(2)
data = bytes.fromhex(''.join(block))
with open(out, 'xb') as f:
    f.write(data)
print('%s %d bytes sha256 %s' % (out, len(data), hashlib.sha256(data).hexdigest()))
