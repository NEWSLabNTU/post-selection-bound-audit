from pathlib import Path
from hashlib import sha256
folder=Path(__file__).resolve().parent
for f in ['figure.py','records/figure.txt','records/plateau.txt','records/replay.txt']:
    b=(folder/f).read_bytes()
    print(f,len(b),sha256(b).hexdigest())
    if f=='figure.py':print(b.decode('utf8').splitlines()[16])
    if f=='records/figure.txt':print(b.decode('utf-8-sig'))
    if f=='records/plateau.txt':print(b.decode('utf-8-sig').splitlines()[2])
