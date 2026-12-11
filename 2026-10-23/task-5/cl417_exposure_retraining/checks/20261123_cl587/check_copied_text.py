"""CL587 section 2 item 5: the text of deep_compare, its four helpers and the two constants in mx_replication_241.sh is byte-equal to
compare_runs.py (9b7b89ca...) lines 23, 28, 31-45 and 48-101.  Takes the block between the two marker lines of the script and the same
lines of the PC file, joined the same way (two blank lines between blocks), and compares bytes.  Prints both SHAs.

usage: python -I -B check_copied_text.py SCRIPT"""
import hashlib, sys

CMP = 'D:/Codex/2026-10-23/task-5/cl117_port_entry/rev11/src/compare_runs.py'
with open(CMP, 'rb') as f:
    raw = f.read()
if hashlib.sha256(raw).hexdigest() != '9b7b89cae402987851f33df12a0b2bcf426bba74669db3a2a59cc420a390e5c5':
    sys.exit('STOP: compare_runs.py SHA')
L = raw.decode('utf-8').split('\n')
want = '\n\n\n'.join('\n'.join(L[a - 1:b]) for a, b in ((23, 23), (28, 28), (31, 45), (48, 101))).encode('utf-8')
with open(sys.argv[1], 'rb') as f:
    s = f.read().decode('ascii').split('\n')
start = [i for i, ln in enumerate(s) if ln.startswith('# ---- copied byte for byte from compare_runs.py')]
end = [i for i, ln in enumerate(s) if ln == '# ---- end of the copied lines ----']
if len(start) != 1 or len(end) != 1:
    sys.exit('STOP: markers')
got = '\n'.join(s[start[0] + 1:end[0]]).encode('ascii')
print('pc_lines_sha256 %s bytes %d' % (hashlib.sha256(want).hexdigest(), len(want)))
print('script_block_sha256 %s bytes %d' % (hashlib.sha256(got).hexdigest(), len(got)))
print('COPIED_TEXT %s' % ('BYTE-EQUAL' if got == want else 'DIFFERS'))
sys.exit(0 if got == want else 10)
