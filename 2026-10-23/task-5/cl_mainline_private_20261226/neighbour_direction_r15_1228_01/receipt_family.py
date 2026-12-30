from pathlib import Path
from hashlib import sha256
p=Path("cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md")
h=sha256(p.read_bytes()).hexdigest()
b=p.read_bytes()
print("observed file",p.name,h,"expected","8048eabd9287861f8028ad00d7c359b7d28b2e70f361cfefaf6a955b8b7098f2")
print("raw LF",b.count(b'\n'),"CRLF",b.count(b'\r\n'))
print("LF-only digest",sha256(b.replace(b'\r\n',b'\n')).hexdigest())
print("directory (direct r15 receipt family only)",p.parent)
for r in sorted(p.parent.glob('CLAIMS_'+p.stem+'*.txt')):
    l=r.read_text(encoding='utf-8-sig').splitlines()
    print('candidate',r.name,sha256(r.read_bytes()).hexdigest(),'observed',l[1],'expected',h,'same',h in l[1],l[-1])
