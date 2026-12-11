from pathlib import Path
import hashlib
import re
root=Path(__file__).resolve().parents[2]
d=root/'cl786_cl739_gate_cl785_review/PROMPT_CL739_r2_SUPPLEMENT_12_FINAL2.md'
receipt=d.with_name('CLAIMS_'+d.stem+'.txt').read_text(encoding='utf8').splitlines()
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
expected='bfbf490f18c78158aa44e635e7be6bd69292dfcf6c9d73130195827ec87077eb'
print('dispatch',sha(d),'expected',expected,'receipt',receipt[-1])
assert sha(d)==expected and receipt[-1]=='RESULT: PASS' and 'draft sha256 after fill: '+expected in receipt
for l in d.read_text(encoding='utf8').splitlines():
    if not re.match(r'^C\d\d \|',l): continue
    k,op,path,*args=l.split(' | ')
    p=root/path[3:]
    if op=='line':
        actual=p.read_text(encoding='utf8').splitlines()[int(args[0])-1].strip()
        expected=args[1][10:-1]
        ok=expected in actual
    else:
        actual=sha(p)
        expected=args[0]
        ok=actual==expected
    print(k,'observed',actual,'expected',expected)
    assert ok
