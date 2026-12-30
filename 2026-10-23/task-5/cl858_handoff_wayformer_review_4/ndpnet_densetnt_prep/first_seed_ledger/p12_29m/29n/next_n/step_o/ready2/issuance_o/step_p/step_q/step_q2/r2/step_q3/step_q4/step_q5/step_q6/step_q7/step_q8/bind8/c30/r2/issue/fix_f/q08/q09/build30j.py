from pathlib import Path
from hashlib import sha256
import types
X=Path(__file__).resolve().parent
p=X/'make09.py'
m=types.ModuleType('builder')
m.__file__=str(p)
b=p.read_bytes()
assert sha256(b).hexdigest()=='47c2a5526d018f89303b0c11747dc9cc1601516997fd3a3b3632b822886ef304'
exec(compile(b,str(p),'exec'),vars(m))
root=m.create09(stage='30J',register_pin='dad093104bd8de833fb6ca8fcb8019697b17320be3f9ac7516551f28ae4e7c4d',admitted=1798608376774082700)
assert root==X/'candidate_30J'
print('09 registration generated, actual controller fields pinned')
