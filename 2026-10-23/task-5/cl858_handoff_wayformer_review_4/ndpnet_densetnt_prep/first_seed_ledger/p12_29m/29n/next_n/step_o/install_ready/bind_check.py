import sys,difflib,json
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import issuer_r3 as r
OLD='cf38d2f25eca9c75a3271cf97a419c1714d9ba2e632f411c4a96e01a054d24c0'
NEW='88b2645c114faf286d90576a4c28085c95b3027f38d92653852327d79438b8b8'
OAUTH='a5737f22ad01a88b5e7027003198f306ee52b7ff9d65f7c705bc92263ee79f09'
AUTH='05a23cbfed5dd16011c433c80cf12f1e4fc651351d58e31455aebb3e00ee2efd'
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(k)
def names(s):
    for before,after in [('ACCESS_ND_R2.','ACCESS_ND_R3.'),('dispatch_r2.ps1','dispatch_r3.ps1'),
                         ('issuer_r2.py','issuer_r3.py'),(OLD,NEW),(OAUTH,AUTH)]:
        s=s.replace(before,after)
    return s
def code():
    patch=[]
    for old,new,u,v in [('issuer_r2.py','issuer_r3.py',OAUTH,AUTH),('dispatch_r2.ps1','dispatch_r3.ps1',OLD,NEW)]:
        x=(D/old).read_bytes()
        y=(D/new).read_bytes()
        eq('previous source',r.h(x),u)
        eq('new source',r.h(y),v)
        if v==NEW:
            eq('dispatcher exact delta',names(x.decode()).replace('@($OrderName,$OrderSha,$ReceiptSha)',
               '@($OrderName,$OrderSha,$ReceiptSha,$scriptPath,$annex)').encode()==y,True)
        patch.extend(difflib.unified_diff(x.decode().splitlines(True),y.decode().splitlines(True),old,new))
    with (D/'records/bind.diff').open('xb') as f:f.write(''.join(patch).encode())
def line(cid,kind,p,pin):return ' | '.join([cid,kind,r.rel(p),pin])
def check_new():
    code()
    # Original public software inputs only. Do not read the actual request outside the held callback.
    import compose
    raw=compose.render()
    rec=r.RECORD.read_bytes()
    eq('request line',rec.splitlines()[0]==('request 255497 '+r.REQUEST).encode(),True)
    fake=D/'synthetic'/'install55.sh'
    first=line('C6467','sha',r.RECORD,r.COMPOSE)
    second=line('C6581','exec',r.ENTRY,NEW)
    a=line('C2','exec',fake,r.REQUEST)
    b=line('C4','exec',r.ENTRY,NEW)
    fence=chr(96)*3
    annex='\n'.join([fence+'claims',a,b,first,fence]).encode()
    row='NDP_INSTALL_ONCE | ND29O-SW01 | ND29O-local | 1 | 241 | 180 | 10 | 20 | [C6467] | [C6581]'
    def case(k,expected,request=row,one=first,two=second,receipt=rec,req=raw,attach=annex,program=NEW):
        doc='\n'.join(['Action: run',request,fence+'claims',one,two,fence]).encode()
        ack=('commit_gate v6 on synthetic\ndraft sha256 after fill: '+r.h(doc)+'\nRESULT: PASS').encode()
        try:x=r.binder(doc,ack,r.h(doc),r.h(ack),13,lambda:(program,receipt,req,attach,fake))
        except ValueError as e:x=str(e)
        eq(k,x,expected)
    case('new only',20)
    for tag in ('C6467','C6581'):
        case('missing bracket '+tag,'scope',request=row.replace('['+tag+']',tag))
        case('changed tag '+tag,'scope',request=row.replace(tag,'C1'))
        case('raw '+tag,'scope',request=row.replace('['+tag+']',r.REQUEST if tag=='C6467' else NEW))
    for tag,text,field,kind,path,pin in [('C6467',first,'one','sha','compose.txt',r.COMPOSE),
                                         ('C6581',second,'two','exec','dispatch_r3.ps1',NEW)]:
        for k,x in [('duplicate',text+'\n'+text),('missing',''),('kind',text.replace(' | '+kind+' | ',' | other | ')),
                    ('path',text.replace(path,'other')),('digest',text.replace(pin,'0'*64))]:
            case(k+tag,tag,**{field:x})
    case('old software','C6581',program=OLD)
    case('compose changed','record',receipt=rec.replace(r.REQUEST.encode(),b'0'*64))
    case('actual changed','held',req=b'x'+raw[1:])
    case('annex request','C2',attach=annex.replace(r.REQUEST.encode(),b'0'*64))
    case('annex software','C4',attach=annex.replace(NEW.encode(),OLD.encode()))
    case('annex proof','C6467',attach=annex.replace(r.COMPOSE.encode(),b'0'*64))
    print('RESULT: PASS')
def write_private(path):
    root=path.parent
    old=(root/'ACCESS_ND_R2.md').read_bytes()
    receipt=(root/'CLAIMS_ACCESS_ND_R2.txt').read_text(encoding='utf8').splitlines()
    r.check(receipt[-1]=='RESULT: PASS' and receipt[1]=='draft sha256 after fill: '+r.h(old),'previous')
    before=old.decode()
    text=names(before)
    fence=chr(96)*3
    # Added read/check is only the already approved ordinary administrative source.
    addition='READ | pc | '+r.rel(r.RECORD)+'\nCHECK | pc | '+r.rel(r.RECORD)+'\n'
    text=text.replace(fence+'access\n',fence+'access\n'+addition)
    text=text.replace(fence+'claims\n',fence+'claims\n'+line('C6467','sha',r.RECORD,r.COMPOSE)+'\n')
    text=text.replace('Action: none\n','Action: none\nRevision {{NOW}} Taipei. Two final fields bind the ordinary composition receipt and the measured dispatcher [C4][C5][C6467].\n')
    changed=text.encode()
    r.held(r.RECORD.read_bytes(),r.h(r.ENTRY.read_bytes()),path.read_bytes(),changed,path)
    delta=''.join(difflib.unified_diff(before.splitlines(True),text.splitlines(True),'r2','r3'))
    for n,data in [('private-r3.diff',delta.encode()),('ACCESS_ND_R3.md',changed),('r3.pin',r.h(changed).encode())]:
        with (root/n).open('xb') as f:f.write(data)
def held_after(path):
    annex=path.with_name('ACCESS_ND_R3.md')
    program,rec,raw,body,p=r.material(str(path),str(annex))
    r.held(rec,program,raw,body,p)
    r.check(program==NEW,'program')
if __name__=='__main__':
    if sys.argv[1:]==['compare']:check_new()
    else:
        try:
            wrapper,_=json.load(sys.stdin)
            fn=held_after if sys.argv[1:]==['readback'] else write_private
            fn(Path(wrapper).with_name('install55.sh'))
        except BaseException:sys.exit(1)
