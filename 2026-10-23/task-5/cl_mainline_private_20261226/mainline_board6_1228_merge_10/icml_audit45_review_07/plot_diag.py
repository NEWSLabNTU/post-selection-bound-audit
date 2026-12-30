from pathlib import Path
from hashlib import sha256
P=Path(__file__).resolve().parent
t=(P/'plot.py').read_text('utf8').split("assert h=='")[1].split("'")[0]
r=sha256((P/'records'/'worlds.txt').read_bytes()).hexdigest()
print('Plot literal',repr(t),len(t),'bytes-derived',repr(r),len(r),'first-difference',next(i for i,(a,b) in enumerate(zip(t,r)) if a!=b))