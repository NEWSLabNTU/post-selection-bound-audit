"""CL667 diagnostic (discipline v4 E.2), raw values only: why records/s90 item '#116 request.txt == s01 script bytes' differs.
Prints byte counts, line-ending counts, and the first differing offset of ssh_log #116 request.txt against the s01 script.
usage: python -I -B s91_diag_request_bytes.py <new output file>
"""
import hashlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
req = (HERE.parent/'phase_b'/'ssh_log'/'0116_10.4.42.241'/'request.txt').read_bytes()
src = (HERE/'s01_read_three_files_241.sh').read_bytes()
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
first = next((i for i, (a, b) in enumerate(zip(req, src)) if a != b), None)
rows = [
    'request.txt bytes %d, CRLF %d, bare LF %d, sha256 %s' % (len(req), req.count(b'\r\n'), req.count(b'\n') - req.count(b'\r\n'), hashlib.sha256(req).hexdigest()),
    's01 script bytes %d, CRLF %d, bare LF %d, sha256 %s' % (len(src), src.count(b'\r\n'), src.count(b'\n') - src.count(b'\r\n'), hashlib.sha256(src).hexdigest()),
    'first differing offset %s; request bytes there %r; script bytes there %r' % (first, req[first:first + 12] if first is not None else b'', src[first:first + 12] if first is not None else b''),
    'request.txt with CRLF -> LF equals script bytes: %s' % (req.replace(b'\r\n', b'\n') == src),
    'ssh_log.py writes request.txt with: %s' % [s.strip() for s in (HERE.parent/'phase_b'/'ssh_log.py').read_text(encoding='utf-8').splitlines() if "request.txt" in s],
]
for row in rows:
    print(row)
out.write_text('\n'.join(rows) + '\n', encoding='utf-8')
