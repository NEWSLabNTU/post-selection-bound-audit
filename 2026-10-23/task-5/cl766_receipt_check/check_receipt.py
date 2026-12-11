"""Before handing a file over: the receipt with the canonical name CLAIMS_<stem>.txt beside it must exist,
end in RESULT: PASS, and record the file's current SHA-256 (full 64 hex). Exit 1 on any failure."""
import hashlib, os, re, sys
bad = 0
for p in sys.argv[1:]:
    d, n = os.path.split(p)
    stem = os.path.splitext(n)[0]
    r = os.path.join(d, 'CLAIMS_%s.txt' % stem)
    sha = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    if not os.path.exists(r):
        print('MISSING', r); bad = 1; continue
    t = open(r, encoding='utf-8', errors='replace').read()
    res = re.findall(r'RESULT: ([A-Z]+)', t)
    ok = bool(res) and res[-1] == 'PASS' and sha in t
    print(('OK  ' if ok else 'FAIL'), n, sha[:12], 'receipt', res[-1] if res else None, 'digest-in-receipt', sha in t)
    bad |= not ok
sys.exit(bad)
