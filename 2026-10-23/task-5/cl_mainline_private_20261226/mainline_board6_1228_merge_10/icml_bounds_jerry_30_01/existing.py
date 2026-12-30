import hashlib,re,sys
from pathlib import Path
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def test(x,actual,expected):
    print(x, 'observed',actual,'expected',expected)
    if actual!=expected: raise SystemExit(1)
import json
assets={"cl290_own_swap_override\\part0\\REPORT_CL290_PART0.md":"ab280feb7b33d7e7ea4dc9cd8fcf64e3814ab03b997899ff6f6372746a20cefa","cl290_own_swap_override\\part0\\part0.py":"f60d227d917727a476a162242de2120f913048eadb7e5411aa0c526d44f017f0","cl290_own_swap_override\\part0\\PART0_SUMMARY.json":"f24a1bfdc7b74146d27700b61cdb9e84b74ff947539396e9e3db071768a53831"}
for n,h in assets.items(): test(n,sha(n),h)
a=json.loads(Path(n).read_text('utf8'))
for k,t in a.items():
    print(k, type(t).__name__, list(t.keys())[:20] if isinstance(t,dict) else len(t) if isinstance(t,list) else '')
