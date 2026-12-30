import hashlib,difflib
from pathlib import Path
r=Path(__file__).resolve().parent
src=r/'intake_n.py'
b=src.read_bytes()
got=hashlib.sha256(b).hexdigest()
want='0a82d15923326aaf696d2ae9b455c9f52ee431eb18057e522a8359747bb6d7d7'
print('input observed',got,'expected',want)
assert got==want
token=b"path.startswith('cl_')"
print('locations observed',b.count(token),'expected',1)
assert b.count(token)==1
new=b.replace(token,b"path.startswith('cl_') or path=='cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md'")
with (r/'bound_n.py').open('xb') as f:f.write(new)
diff=b''.join(difflib.diff_bytes(difflib.unified_diff,b.splitlines(True),new.splitlines(True),b'intake_n.py',b'bound_n.py'))
with (r/'records/repaired/locator.diff').open('xb') as f:f.write(diff)
print(diff.decode('utf8'),hashlib.sha256(new).hexdigest())
