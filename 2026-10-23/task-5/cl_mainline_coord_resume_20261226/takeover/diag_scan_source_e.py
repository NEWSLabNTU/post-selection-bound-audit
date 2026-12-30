from pathlib import Path
from hashlib import sha256
import sys,tokenize
p=Path(sys.argv[1])
b=p.read_bytes()
print('sha',sha256(b).hexdigest(),'bytes',len(b),'python',sys.version)
with p.open('rb') as f: print('encoding',tokenize.detect_encoding(f.readline))
for i,line in enumerate(b.splitlines(),1):
    if len(line)>450 or i==31:
        print('line',i,'length',len(line),repr(line))
        print('unicode',line.decode('utf-8'))
        print('boundary',repr(line[500:525]))
print('reader',repr(Path(sys.argv[2]).read_bytes()))
