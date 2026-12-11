import base64
import hashlib
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
dst = root/'fetch_final2'
dst.mkdir(exist_ok=False)
raw = Path(sys.argv[1]).read_bytes().splitlines()
count=0
for i,line in enumerate(raw):
    if line.startswith(b'BEGIN logs/'):
        _,path,sha=line.decode().split()
        name=Path(path).name
        assert 'logs/'+name==path and raw[i+2]==b'END'
        data=base64.b64decode(raw[i+1],validate=True)
        actual=hashlib.sha256(data).hexdigest()
        print(name,'observed',actual,'expected',sha)
        assert actual==sha
        with (dst/name).open('xb') as f:
            f.write(data)
        count+=1
print('raw files', count)
