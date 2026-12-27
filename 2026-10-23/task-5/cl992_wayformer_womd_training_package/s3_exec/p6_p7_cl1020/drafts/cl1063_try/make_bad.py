"""One-field violation for compare_packed: the example step 2 with one byte changed inside the carried handover.py."""
import io, re, tarfile
from pathlib import Path
X=Path(__file__).resolve().parent; s=(X/'s2_bad.sh').read_bytes(); h=re.search(rb"fromhex\('([0-9a-f]+)'\)",s).group(1)
src=tarfile.open(fileobj=io.BytesIO(bytes.fromhex(h.decode()))); out=io.BytesIO(); dst=tarfile.open(fileobj=out,mode='w')
for m in src.getmembers():
    b=src.extractfile(m).read()
    if m.name=='handover.py': b=b[:-1]+b' '
    m.size=len(b); dst.addfile(m,io.BytesIO(b))
dst.close(); (X/'s2_bad.sh').write_bytes(s.replace(h,out.getvalue().hex().encode()))
