"""Read-only, in memory: the tar streams that the two fetches of 10:33 actually received (ssh_log 1408 refused, 1409).

Nothing is extracted or fetched.  Reports each member's tar type, the first member fetch.py's rule refuses, what it
points to, its digest, and what the second fetch asked for differently.
"""
import base64
import collections
import hashlib
import io
import pathlib
import re
import tarfile

T5 = pathlib.Path(__file__).resolve().parents[3]
LOG = T5 / 'cl131_post_seed2_tools' / 'phase_b' / 'ssh_log'
TYPES = {tarfile.REGTYPE: 'regular', tarfile.AREGTYPE: 'regular', tarfile.LNKTYPE: 'hard-link entry',
         tarfile.SYMTYPE: 'symlink', tarfile.DIRTYPE: 'directory'}
names = {}
for n in (1408, 1409):
    d = LOG / ('%04d_10.4.42.241' % n)
    raw = (d / 'stdout.txt').read_bytes()
    print('## ssh_log', n, 'stdout sha256', hashlib.sha256(raw).hexdigest())
    text = raw.decode('utf-8', 'replace')
    head, _, rest = text.partition('=== B64 BEGIN')
    b64, _, _ = rest.partition('=== B64 END')
    fl = [x.strip() for x in head.partition('=== fetch list')[2].split('\n') if x.strip()]
    print('fetch list entries', len(fl), 'distinct', len(set(fl)))
    print('named more than once', sorted((k, v) for k, v in collections.Counter(fl).items() if v > 1))
    names[n] = set(fl)
    listed = dict((b, a) for a, b in re.findall(r'^([0-9a-f]{64})  (gates/\S+)$', head, re.M))
    tb = base64.b64decode(b64.strip())
    print('tar bytes', len(tb), 'sha256', hashlib.sha256(tb).hexdigest())
    with tarfile.open(fileobj=io.BytesIO(tb), mode='r') as tf:
        ms = tf.getmembers()
        print('members', len(ms), 'by type', dict(collections.Counter(TYPES.get(m.type, repr(m.type)) for m in ms)))
        refused = [(i, m) for i, m in enumerate(ms) if m.name.startswith('/') or '..' in m.name or not m.isfile()]
        print('refused by the rule of fetch.py', len(refused))
        for i, m in refused:
            print('  #%d %s type=%s linkname=%r size=%d' % (i, m.name, TYPES.get(m.type, repr(m.type)), m.linkname, m.size))
        if refused:
            print('first refused', refused[0][1].name)
        for i, m in enumerate(ms):
            if m.name.startswith('gates/ACCEPT_'):
                line = '  entry #%d %s type=%s mtime=%d size=%d' % (i, m.name, TYPES.get(m.type, repr(m.type)), m.mtime, m.size)
                if m.isfile():
                    h = hashlib.sha256(tf.extractfile(m).read()).hexdigest()
                    line += ' sha256=%s remote_sha256sum=%s' % (h, 'same' if listed.get(m.name) == h else 'DIFFERENT_OR_ABSENT')
                print(line)
    for x in head.split('\n'):
        if 'ACCEPT_' in x and x.startswith('-'):
            print('ls -la at that time:', x.rstrip())
    req = (d / 'request.txt').read_text(encoding='utf-8')
    print('FILES line:', [x.strip() for x in req.split('\n') if x.startswith('FILES=')])
print('## in the first list, not in the second', sorted(names[1408] - names[1409]))
print('## in the second list, not in the first', sorted(names[1409] - names[1408]))
