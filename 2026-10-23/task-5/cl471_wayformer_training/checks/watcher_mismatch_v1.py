"""CL471: identify the watcher SHA mismatch (recorded 3257fa75..., on disk 2430fd81...).  Read-only.
Hypothesis to test: only comment line 3 differs (it was reworded after the SHA was taken).  Candidates for the old line 3 are the
texts that line had in the earlier recorded versions; the file is accepted as explained only if one reproduces 3257fa75... exactly."""
import hashlib, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / 'remote' / 'watch_launch.sh'
raw = p.read_bytes()
want = '3257fa7593a4d55b606ae3613b9ef947a96a82d6fd41c4a358cc81c68343b257'
print('on_disk', hashlib.sha256(raw).hexdigest(), 'lines', raw.count(b'\n'), 'CR', raw.count(b'\r'))
L = raw.split(b'\n')
print('line3 now :', L[2].decode('utf-8'))
old = b'# Every 10 minutes: 241:22 check (exit 9 if unreachable); then read 142.'
c = list(L); c[2] = old
got = hashlib.sha256(b'\n'.join(c)).hexdigest()
print('line3 then:', old.decode())
print('reconstructed', got)
print('compared: the whole file as bytes; substituted: line 3 only')
print('RESULT', 'ONLY_COMMENT_LINE_3_DIFFERS' if got == want else 'NOT_EXPLAINED')
