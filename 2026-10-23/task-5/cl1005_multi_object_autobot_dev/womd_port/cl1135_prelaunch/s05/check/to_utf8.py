"""The first local runs printed in the console's GBK.  The raw files are kept as *_raw_gbk.txt; the same text in UTF-8 takes the name the check reads."""
import hashlib, os
for n in ('P123_CASES', 'P123_REHEARSE'):
    raw = 'records/%s_raw_gbk.txt' % n
    os.rename('records/%s.txt' % n, raw)
    b = open(raw, 'rb').read()
    u = b.decode('gbk').replace('\r\n', '\n').encode('utf-8')
    open('records/%s.txt' % n, 'xb').write(u)
    print(n, 'raw', hashlib.sha256(b).hexdigest(), 'utf-8', hashlib.sha256(u).hexdigest(), 'lines', b.count(b'\n'), u.count(b'\n'))
