"""Line differences of the formal files between the second version (s01/stage_r2) and the third (s05/stage), with both digests."""
import difflib, hashlib
out = []
for n in ('call_formal.sh', 'wmo_start_common.sh', 'wmo_evidence.py', 'shared_log.py', 'make_release.py', 'fill_ruling_sha.py', 'verify_release.py'):
    a, b = (open(d + n, 'rb').read() for d in ('../s01/stage_r2/', 'stage/'))
    h = [hashlib.sha256(x).hexdigest() for x in (a, b)]
    out.append('==== %s\nr2 %s\nr3 %s%s\n' % (n, h[0], h[1], '   (same bytes)' if a == b else ''))
    out += list(difflib.unified_diff(a.decode().splitlines(True), b.decode().splitlines(True), 'r2/' + n, 'r3/' + n, n=2))
open('records/DIFF_r2_r3.txt', 'x', encoding='utf-8', newline='\n').write(''.join(out))
