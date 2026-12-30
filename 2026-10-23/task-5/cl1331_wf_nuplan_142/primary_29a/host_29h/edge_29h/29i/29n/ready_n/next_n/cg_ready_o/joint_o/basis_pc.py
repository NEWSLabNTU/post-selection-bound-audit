"""Ordinary software declarations and adjacent receipts only. No registry/real input paths followed."""
import hashlib,json,sys
from pathlib import Path
D=Path(__file__).resolve().parent
def H(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise SystemExit(1)
def require_pin(data,pin):
    if H(data)!=pin:raise ValueError('admin pin')
    return data
def main(self_pin,plan_pin,list_pin):
    script=Path(__file__)
    plan=D/'BASIS_PLAN.tsv'
    idx=D/'INDEX_PC.json'
    check('script',H(script.read_bytes()),self_pin)
    check('plan',H(plan.read_bytes()),plan_pin)
    raw=idx.read_bytes()
    check('list',H(raw),list_pin)
    rows=json.loads(raw)
    docs={}
    for i,p,h in rows:
        b=(Path.cwd()/p).read_bytes()
        check('C'+str(i),H(b),h)
        docs[i]=require_pin(b,h)
    check('unique',len(docs),len(rows))
    for rec,doc in ((6500,6501),(6504,6503),(6518,6517),(6390,6389),(6401,6400)):
        a=docs[rec].decode('utf8').splitlines()
        check('C%d receipt'%rec,[a[1],a[-1]],['draft sha256 after fill: '+H(docs[doc]),'RESULT: PASS'])
    sig=docs[6508]
    check('C10 origin',H(sig).encode() in docs[6410].splitlines()[9],True)
    bad=False
    try:require_pin(sig+b'!',H(sig))
    except ValueError as e:bad=str(e)=='admin pin'
    check('one byte change refused',bad,True)
    ref=json.loads(sig)
    p,v,h=ref['python']
    pkgs=ref['packages']
    check('packages',len(pkgs),166)
    check('tuple arity',all(len(x)==3 for x in pkgs),True)
    check('exe path in candidate',p.encode() in docs[6428],True)
    check('exe hash',h,'181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')
    data=json.dumps(pkgs,sort_keys=True,separators=(',',':')).encode('ascii')
    line=data+b'\n'
    check('candidate uses LF',b"separators=(',',':'))+'\\n'" in docs[6428],True)
    check('no LF is different',H(line)==H(data),False)
    print('catalog_sha256      observed',H(line),'expected inspect_241.sh compact ASCII JSON + one LF')
    print('no_lf_sha256        observed',H(data),'expected compact ASCII JSON separate convention only')
    print('version_sha256      observed',H(v.encode('utf8')),'expected sha256 UTF8 of original sys.version')
    print('original recordset  observed encoding candidates present in S05',H(line).encode() in docs[6506],H(data).encode() in docs[6506],'expected diagnostic only, do not assume interchangeability')
    check('script.after',H(script.read_bytes()),self_pin)
    check('plan.after',H(plan.read_bytes()),plan_pin)
    check('list.after',H(idx.read_bytes()),list_pin)
    print('PASS local administrative comparison targets only. No current deployment claim.')
if __name__=='__main__':main(*sys.argv[1:])
