"""CL999B protected build, first step (read-only): check the recording list before anything is extracted.
usage: python -I -B pb_listcheck.py LIST EXPECTED_SHA_FILE REFERENCE_HEADER_CSV EXPECTED_ROWS
  LIST                  the recording list (production: the confirmation-side list; rehearsal: a 3-row dev list)
  EXPECTED_SHA_FILE     a file whose first 64 hex characters are the expected SHA-256 of LIST (read, never typed)
  REFERENCE_HEADER_CSV  the development list; only its first line (the header) is read
  EXPECTED_ROWS         data rows required (production 243)
Checks (supplement 01 item 3): the SHA-256 of LIST equals the expected value; the first line of LIST equals the
reference header byte for byte (line ending excluded); the number of data rows (lines after the header, no empty
line allowed) equals EXPECTED_ROWS. Prints only: whether the digest is equal, whether the header is equal, total
lines, data rows, and the verdict. No line of LIST other than the comparison is used; nothing is printed or written
from it. Exit 0 = PASS, 2 = FAIL (any check), 3 = usage or unreadable input.
"""
import hashlib, re, sys

if len(sys.argv) != 5:
    print('usage error'); sys.exit(3)
lst, shaf, ref, want = sys.argv[1:5]
try:
    want = int(want)
    raw = open(lst, 'rb').read()
    exp = re.match(rb'\s*([0-9a-f]{64})', open(shaf, 'rb').read())
    with open(ref, 'rb') as f:
        ref_header = f.readline().rstrip(b'\r\n')
except Exception as e:
    print('LISTCHECK: input error %s' % type(e).__name__); sys.exit(3)
if not exp:
    print('LISTCHECK: expected-sha file holds no 64-hex digest'); sys.exit(3)
sha_equal = hashlib.sha256(raw).hexdigest() == exp.group(1).decode()
lines = raw.split(b'\n')
if lines and lines[-1] == b'':
    lines = lines[:-1]
header_equal = bool(lines) and lines[0].rstrip(b'\r') == ref_header
data = lines[1:]
empty = sum(1 for l in data if not l.strip())
rows = len(data) - empty
ok = sha_equal and header_equal and empty == 0 and rows == want
print('LISTCHECK digest equal: %s' % ('yes' if sha_equal else 'no'))
print('LISTCHECK header equal to reference: %s' % ('yes' if header_equal else 'no'))
print('LISTCHECK lines %d; data rows %d (expected %d); empty data lines %d' % (len(lines), rows, want, empty))
print('LISTCHECK VERDICT: %s' % ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 2)
