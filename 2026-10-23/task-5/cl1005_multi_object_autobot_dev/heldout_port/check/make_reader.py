"""ho_reader.py = the registered ho7b_join_reader.py with the replacements below and nothing else.
usage: make_reader.py OLD OUT SEAL_MANIFEST_SHA256"""
import hashlib, sys
b = open(sys.argv[1], 'rb').read()
assert hashlib.sha256(b).hexdigest() == 'e0839712c4903cbac6d68dc09974bba038a839ebfdcc3b022b518279926f99b5'
s, seal = b.decode('utf-8'), sys.argv[3]
assert len(seal) == 64 and not set(seal) - set('0123456789abcdef')
OLD = '5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf'
R = [("PURPOSE_HELDOUT = '唯一一次接标签'\n", "PURPOSE_HELDOUT = '第二次接标签，只用于多对象分析'\nPURPOSE_FIRST = '唯一一次接标签'                         # entry 1 of the log, 2026-12-11; read, never written\n"),
     ("r'\\| 封存清单 ([0-9a-f]{64}) \\| 目的 %s$' % (TIME, TIME, PURPOSE_HELDOUT))", "r'\\| 封存清单 ([0-9a-f]{64}) \\| 目的 (?:%s|%s)$' % (TIME, TIME, PURPOSE_FIRST, PURPOSE_HELDOUT))"),
     ("a1_manifest_sha256='%s'" % OLD, "a1_manifest_sha256='%s'" % seal)]
for o, n in R:
    assert s.count(o) == 1, (s.count(o), o)
    s = s.replace(o, n)
open(sys.argv[2], 'x', encoding='utf-8', newline='\n').write(s)
print(hashlib.sha256(s.encode()).hexdigest())
