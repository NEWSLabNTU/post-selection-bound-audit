from pathlib import Path
from hashlib import sha256
p=Path(__file__).resolve().parent
for name in ('replay','replay.py','records/replay.txt'):
    x=p/name
    print(str(x),x.is_file(),sha256(x.read_bytes()).hexdigest() if x.is_file() else None)