"""What the script for 241 carries, read in memory."""
import base64, gzip, io, re, sys, tarfile
from hashlib import sha256
from pathlib import Path
R = Path(sys.argv[1])
t = (R / 'site241/u01_place_b01.sh').read_text('utf-8')
b = base64.b64decode(t.split("<<'KIT'\n")[1].split('KIT\n')[0])
with tarfile.open(fileobj=io.BytesIO(gzip.decompress(b))) as f:
    for m in f:
        now = R / m.name
        a, c = sha256(f.extractfile(m).read()).hexdigest(), sha256(now.read_bytes()).hexdigest() if now.exists() else 'absent'
        if a != c:
            print('differs:', m.name, a[:12], 'now', c[:12])
    print(len(f.getnames()), 'files in the kit')
