"""Original 30H custody after independent debit. Assemble only, never issue."""
from pathlib import Path
import json,types,sys,time,traceback,os
from hashlib import sha256
X=Path(__file__).resolve().parent
W=X.parents[3]
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=A/'records'
EPOCH='P12_ND_29Q07_E30H'
def need(ok):
    if not ok:raise ValueError('stop')
def h(raw):return sha256(raw).hexdigest()
def get(path,pin=None):
    need(path.resolve(strict=True)==path and path.stat().st_nlink==1 and path.is_file())
    raw=path.read_bytes()
    need(pin is None or h(raw)==pin)
    return raw
def save(path,b):
    with path.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    need(get(path)==b)
def pair_input(q,t,d):
    need(set(t)=={'floor_bytes','floor_nodes','quote','terms','valid_from_ns','valid_until_ns'})
    need(d['attempt']=='P12_ND_29Q07' and type(d['once']) is int and d['once']==1)
    need(q.same(d['registration'],t['quote']))
    for k in ('valid_from_ns','valid_until_ns'):need(type(t[k]) is int and d[k]==t[k])
    need(t['valid_from_ns']<=time.time_ns()<t['valid_until_ns']<=t['quote']['row'][4])
    need(type(t['floor_bytes']) is int and type(t['floor_nodes']) is int and
         t['floor_bytes']>=192<<20 and t['floor_nodes']>=384)
    q.check_terms(t['quote'],t['terms'])
def run():
    p=types.ModuleType('trusted')
    p.__file__=str(W/'pack07h.py')
    exec(compile(get(Path(p.__file__),'f0dfc0b6eac12da7b24c1780ef3435e27c438cf51f31532c5201599bfc0d1474'),
                 p.__file__,'exec',dont_inherit=True),vars(p))
    j=p.bridge()
    q=j.module(j.inventory(),'issue')
    regpath=R/'P12_ND_29Q07_30H_register.json'
    regpin='3b453a63b62bbda9f775022e67d6987249c17e01dea7246b9ae9b71196ab3344'
    regargs=(regpath,regpin,12873)
    j.bind07(*regargs)
    def document(n,pin,kind):
        import re
        need(re.fullmatch('P12_ND_29Q07_[a-zA-Z0-9_]+_'+kind+'[.]json',n) and re.fullmatch('[a-f0-9]{64}',pin))
        return get(R/n,pin)
    tr=document(sys.argv[2],sys.argv[3],'terms')
    dr=document(sys.argv[4],sys.argv[5],'debit')
    t=j.decode(json.loads(tr))
    d=j.decode(json.loads(dr))
    pair_input(q,t,d)
    registered=j.compare30(t['quote'])
    j.fresh(registered,time.time_ns())
    pins=d['pins']
    files=dict(auth=A/'ND_AUTHORITY_30H.md',ack=A/'CLAIMS_ND_AUTHORITY_30H.txt',
        njoin=W/'join07h.py',nps=W/'dispatch07h.ps1',nfg=W/'foreground07h.py',nlink=X/'public07h.txt',
        nmap=W/'ordinary30a.json',ndco=X/'HANDOFF_ND_30H.md',ndcc=X/'CLAIMS_HANDOFF_ND_30H.txt')
    b={k:get(v) for k,v in files.items()}
    mapping=dict(auth='ND_AUTHORITY_30H',ack='cND_AUTHORITY_30H',njoin='ndj7h',nps='nn7h',nfg='ng7h',nlink='publich',ndco='nhh',ndcc='nch')
    need(set(b)==set(mapping)|{'nmap'} and all(h(b[k])==pins[tag] for k,tag in mapping.items()))
    need(h(b['nmap'])==p.MAP=='33ae51c3342e463395cd58f09188e155e08026135a3f29a9c1c7f3fe0a163672')
    need(pins['np7h']==h(get(W/'pack07h.py')) and pins['ndregfile']==regpin)
    p.pair(b['ndco'],b['ndcc'])
    p.pair(b['auth'],b['ack'])
    need(h(b['auth'])=='9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce')
    need(h(b['nlink'])=='ce15e23765912fa77279f018b6828b4eedb49450c3d52afab5d009fcd54765d6')
    need(b['nlink'].decode().split(' [',1)[0].split(' | ')==
        [h(b['nps']),h(get(W/'pack07h.py')),h(b['nfg']),h(b['nmap']),h(b['njoin'])])
    if sys.argv[1]=='test':
        try:pair_input(q,t,dict(d,once=2))
        except ValueError:print('six fields and debit observed match, changed once observed deny')
        else:raise AssertionError
        return
    need(sys.argv[1]=='stage')
    top=Path(json.load(sys.stdin))
    stage=get(top/'keeper_30h.stage')
    review=get(top/'review_30h.stage')
    s=j.decode(p.parse(stage))
    a=j.decode(p.parse(review))
    need(s['order']==a['order']==h(b['auth']) and s['program']==a['program']==p.JOIN)
    need(s['approval']==h(review) and s['holder']['epoch']==a['epoch']==EPOCH and a['generation']==registered['generation'])
    need(q.same(s['review']['trust'],a['trust']) and q.same(s['desk']['quote'],registered))
    proof=get(top/'two_original_29q06.json',a['source'])
    mapped=p.parse(get(top/'mapped_29q06.json',a['receipt']))
    need(q.same({k:list(v) for k,v in s['review']['rows'].items()},d['confirmed_charge']))
    need(set(s['desk'])&set(t)=={'quote'})
    desk={**s['desk'],**t}
    need(set(desk)==p.SECTIONS['desk'])
    blobs=j.assemble30(holder=s['holder'],desk=desk,review=s['review'],authenticated_review=a['reviewed'],
                       authenticated_epoch=a['epoch'],registered=registered)
    f=p.header(p.decode(blobs))
    need(q.same(j.decode(f),{**s['holder'],**desk,**s['review']}))
    cmd=p.render(blobs,mapped,proof,registered,resource=regargs)
    need(cmd.startswith(p.HEAD.encode('ascii')) and cmd.endswith(b'\nchild=$!\nif wait "$child"; then exit 0; else exit "$?"; fi\n'))
    reg=dict(index=f['index'],epoch=f['epoch'],generation=registered['generation'],command=h(cmd),
             reservation=j.box(registered),resource=[str(regpath.relative_to(T)),regpin,12873])
    blobs['registry']=json.dumps(reg,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
    need(q.same(j.decode(p.parse(blobs['registry'])['reservation']),registered))
    targets={k:top/(k+'.json') for k in blobs}
    need(not any(x.exists() for x in targets.values()))
    need(not any((top/n).exists() for n in ('request.sh','ACCESS_ISSUE.md','CLAIMS_ACCESS_ISSUE.txt')))
    need(b'ND07_PRIVATE' not in get(top/'ACCESS_ISSUE.static'))
    need(time.time_ns()<t['valid_until_ns'])
    for k,path in targets.items():save(path,blobs[k])
    need(h(cmd)==p.parse(get(targets['registry']))['command'])
    print('07 desk, retained independent review, command assembly and registry readback PASS')
if __name__=='__main__':
    try:run()
    except BaseException as e:
        print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
