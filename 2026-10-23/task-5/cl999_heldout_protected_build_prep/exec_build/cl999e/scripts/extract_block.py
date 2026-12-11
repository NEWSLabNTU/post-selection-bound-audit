"""CL999E on the PC: copy the lines between two marker lines of a saved console into a file.
usage: python -I -B extract_block.py CONSOLE BEGIN_MARKER END_MARKER OUT [hex]
With 'hex' the block is hexadecimal text and OUT gets the decoded bytes. OUT must not exist. Prints bytes and sha256.
"""
import hashlib, sys

src, begin, end, out = sys.argv[1:5]
hexmode = len(sys.argv) > 5 and sys.argv[5] == 'hex'
lines = open(src, encoding='utf-8', newline='').read().splitlines()
i, j = lines.index(begin), lines.index(end)
if j <= i or lines.count(begin) != 1 or lines.count(end) != 1:
    print('STOP: markers not found once in order'); sys.exit(2)
block = lines[i + 1:j]
data = bytes.fromhex(''.join(block)) if hexmode else ('\n'.join(block) + '\n').encode('ascii')
with open(out, 'xb') as f:
    f.write(data)
print('%s %d bytes sha256 %s' % (out, len(data), hashlib.sha256(data).hexdigest()))
