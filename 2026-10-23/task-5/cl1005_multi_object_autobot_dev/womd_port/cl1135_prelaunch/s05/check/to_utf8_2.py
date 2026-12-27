"""As to_utf8.py, for CALLER_TEXT_2: the raw GBK file is kept under its own name, the same text in UTF-8 gets a new name."""
import hashlib
b = open('records/CALLER_TEXT_2.txt', 'rb').read()
u = b.decode('gbk').replace('\r\n', '\n').encode('utf-8')
open('records/CALLER_TEXT_2_utf8.txt', 'xb').write(u)
print('CALLER_TEXT_2 raw', hashlib.sha256(b).hexdigest(), 'utf-8', hashlib.sha256(u).hexdigest(), 'lines', b.count(b'\n'), u.count(b'\n'))
