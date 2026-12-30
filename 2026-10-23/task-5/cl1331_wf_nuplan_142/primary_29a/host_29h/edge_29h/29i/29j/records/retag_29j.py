"""Document-only adjustment authorised for P09 29J. Do not open any service."""
from pathlib import Path
from hashlib import sha256
import difflib, re, traceback
R = Path(__file__).resolve().parent
D = R.parent
a = D / 'HANDOFF_P09_ENDPOINTS_29J.md'
b = D / 'HANDOFF_P09_ENDPOINTS_29J_r2.md'
c = D / 'CLAIMS_HANDOFF_P09_ENDPOINTS_29J.txt'
points = {54:1317,64:1340,67:1347,72:1353,76:1406,77:1407,78:1408,81:1414,82:1415}

def check(label, actual, expected):
    print(label, 'observed', actual, 'expected', expected, file=out, flush=True)
    if actual != expected:
        raise ValueError(label)

def main():
    original = a.read_bytes()
    receipt = c.read_bytes()
    check('original', sha256(original).hexdigest(), 'b1d7bdabfed165aa5a663ccce3ee44453110084b3b85338fa931544504a7ab2f')
    check('first refusal', sha256(receipt).hexdigest(), '089bbc38ebfd368e31ecf8e63150985d4a17646711c44c619c412f4563c81ee7')
    first = receipt.decode('utf-8-sig').splitlines()
    check('first status', first[-1], 'RESULT: REFUSE')
    check('nine lines',[int(t.split(':')[0].split()[1]) for t in first if t.startswith('line ')],list(points))
    # Compare the two drafts at the same pre-fill step. Only v6 supplies the clock.
    initial = original.decode('utf-8')
    text = re.sub(r'(?m)^台北 [0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}。','台北 {{NOW}}。',initial)
    check('original before v6 fill',sha256(text.encode()).hexdigest(),'f0fd6e7ddd310a8735436096b9f92a11bc464948e2067a07854cb1f26120028a')
    old = text.splitlines(keepends=True)
    new = old.copy()
    for n,cid in points.items():
        key = ' [C%d]' % cid
        line = old[n-1]
        check('prefix '+str(n),line.startswith('SUPERSEDED-OK '), True)
        check('position '+str(n),line.count('。'+key),1)
        new[n-1] = line.replace('。'+key,key+'。')
    check('only these changes',[i for i,(x,y) in enumerate(zip(old,new),1) if x!=y],list(points))
    check('claims unchanged',text.partition('```claims')[2]==''.join(new).partition('```claims')[2],True)
    delta = ''.join(difflib.unified_diff(old,new,'a/'+a.name,'b/'+b.name,n=1))
    with (D/'citations_29j_r2.diff').open('xb') as h:
        h.write(delta.encode())
    with b.open('xb') as h:
        h.write(''.join(new).encode())
    print('RESULT: PASS', file=out)

with (R/'retag_29j.txt').open('x',encoding='utf-8') as out:
    try:
        main()
    except BaseException:
        traceback.print_exc(file=out)
        raise
