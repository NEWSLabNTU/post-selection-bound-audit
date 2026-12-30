from pathlib import Path
import sys,hashlib
d=Path(__file__).resolve().parent
print(sys.version)
for p in (d/'records/audit28c.txt',d/'audit28c.py'):
    b=p.read_bytes()
    print(p.name,len(b),hashlib.sha256(b).hexdigest())
    if p.suffix=='.txt':
        print(ascii(b))
        continue
    for n,row in enumerate(b.splitlines(keepends=True),1):
        if n in (1,2,22,23) or len(row)>=500:
            print('line bytes',n,len(row),ascii(row[:34]),ascii(row[-34:]))
            print('decoded start end',ascii(row.decode('utf8','backslashreplace')[:55]),ascii(row.decode('utf8','backslashreplace')[-55:]))
            for i in range(512,len(row),512):
                print('offset [i-8,i+8)',i,ascii(row[i-8:i+8]),'hex',row[i-8:i+8].hex())
            print('nonascii sequences',[(i,row[i:i+3].hex()) for i,v in enumerate(row) if v>=192])
            print('utf8 replacements',row.decode('utf8','replace').count(chr(65533)))
