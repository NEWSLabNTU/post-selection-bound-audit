"""List the 12-11 S7 bundle (from my own deploy script) and write its text files under ref_s7/ for reading. Usage: python -B unpack_s7.py"""
import base64, io, re, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; s = (H.parent / 'ndp_hours118/deploy/deploy_s7_01.sh').read_text(encoding='utf-8')
t = tarfile.open(fileobj=io.BytesIO(base64.b64decode(re.search(r"<<'B64'\n(.*?)\nB64\n", s, re.S)[1])))
for m in t.getmembers():
    print(m.size, m.name); p = H / 'ref_s7' / m.name; assert '..' not in m.name; p.parent.mkdir(parents=True, exist_ok=True); p.open('xb').write(t.extractfile(m).read())
