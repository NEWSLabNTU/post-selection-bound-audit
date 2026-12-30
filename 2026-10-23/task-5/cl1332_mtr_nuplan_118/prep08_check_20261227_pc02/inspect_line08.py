from pathlib import Path
import sys,hashlib
w=Path(__file__).resolve().parent
raw=(w/'basis08.py').read_bytes()
line=raw.splitlines()[121]
with (w/'records/inspect_line08.txt').open('x',encoding='utf8') as out:
    print(sys.executable,sys.version,file=out)
    print('whole sha',hashlib.sha256(raw).hexdigest(),'len',len(raw),'line 122 length',len(line),file=out)
    print('line 122 bytes by offset',list(enumerate(line[1016:1032],1016)),file=out)
    print('offsets of e8',[(i,line[i:i+3].hex()) for i,b in enumerate(line) if b==0xe8],file=out)
    print('decoded',line.decode('utf8'),file=out)
