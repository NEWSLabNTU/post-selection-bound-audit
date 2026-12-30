"""Original custodian only. Caller holds the authenticated paths, ACL and dedicated guards."""
import json,sys,types,traceback
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[18]
def need(b):
    if not b:raise ValueError('custody')
def h(b):return sha256(b).hexdigest()
def get(p,pin=None):
    need(p.is_absolute() and p.resolve(strict=True)==p and p.is_file() and p.stat().st_nlink==1)
    b=p.read_bytes()
    need(pin is None or h(b)==pin)
    return b
def ref(doc,n):
    line,=[s for s in doc.decode('utf-8-sig').splitlines() if s.startswith('C%d | sha | T5'%n)]
    _,_,name,pin=line.split(' | ')
    p=T/name[3:]
    return p,get(p,pin)
def module(doc,n):
    p,b=ref(doc,n)
    v=types.ModuleType('verified_'+p.stem)
    v.__file__=str(p)
    exec(compile(b,str(p),'exec',dont_inherit=True),vars(v))
    return v
def sources():
    doc=get(T/'cl_mainline_coord_resume_20261226/takeover/ND_CUSTODY_JOIN_29Q8.md',
        '3d1b6a56b245371c0f6c8dec236070952357d4544e5208a12b2360a87d87d46a')
    side=ref(doc,7788)[1]
    support=ref(side,7660)[1]
    return doc,side,support,module(doc,7946),module(support,7907),module(side,8103),ref(ref(doc,7890)[1],5237)[1]
def load_one(home,V,script,proof,expected,label):
    need(proof.decode('utf-8-sig').splitlines().count(label)==1)
    request=get(home/script,V.REQUEST)
    root=home/'ssh_log'
    call=root/('0001_'+V.HOST)
    parts={n:get(call/n) for n in ('request.txt','meta.json','stdout.txt','stderr.txt')}
    parts['index.jsonl']=get(root/'index.jsonl')
    return dict(request=request,parts=parts,expected=expected,code=V.parse(parts['meta.json'])['rc'])
def current(domain,home3,home5):
    doc,side,support,L,U,Y,ordinary=sources()
    need(len({domain,home3,home5})==3 and domain.parent==home3.parent==home5.parent)
    a=load_one(home3,U,'support_only.sh',ref(support,7906)[1],ref(support,7912)[1],'SUPPORT_READ_BACK')
    b=load_one(home5,Y,'side_only.sh',ref(side,8122)[1],ref(side,7715)[1],'SIDE_READ_BACK')
    sm,ym=L.mapping(U,Y,support=a,side=b,ordinary=ordinary)
    need(len(sm)==9 and len(ym)==3 and set(sm).isdisjoint(ym))
    book=module(doc,7947)
    reg=book.verify_public(ref(ref(doc,7923)[1],7919)[1])
    proof=get(domain/'two_original_29q06.json')
    record=Y.parse(proof)
    need(record['attempt']=='P12_ND_29Q06' and record['authority']=='ND_TWO_BYTES_29Q7'
         and record['generation']==reg['generation'] and len(record['originals'])==2)
    lengths=L.original_sizes(module(side,1575),ref(ref(doc,7928)[1],7925)[1],
        {item['role']:(item['pin'],item['bytes']) for item in record['originals']})
    need(lengths=={'reference_n.py':1078,'landing_pin.py':74})
    result=dict(attempt=record['attempt'],generation=record['generation'],source_receipt=h(proof),
        support_receipt=sm,side_receipt=ym)
    out=domain/'mapped_29q06.json'
    payload=json.dumps(result,sort_keys=True,separators=(',',':')).encode()
    with out.open('xb') as f:need(f.write(payload)==len(payload))
    need(get(out)==payload)
    print('original support9 side3 both post and stdout matched, original_sizes and generation matched')
if __name__=='__main__':
    try:current(*map(Path,json.load(sys.stdin)))
    except BaseException as e:
        print('STOP',type(e).__name__,[x.lineno for x in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
