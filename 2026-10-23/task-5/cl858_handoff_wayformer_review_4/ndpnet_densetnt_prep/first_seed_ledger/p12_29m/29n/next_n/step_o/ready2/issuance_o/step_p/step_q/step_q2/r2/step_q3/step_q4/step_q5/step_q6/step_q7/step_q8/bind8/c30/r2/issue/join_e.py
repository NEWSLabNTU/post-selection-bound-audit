"""Original 30C custody after independent 30E debit. Assemble only, never issue."""
from pathlib import Path
import json,types,sys,time,traceback,os
from hashlib import sha256
X=Path(__file__).resolve().parent
W=X.parents[2]
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=A/'records'
EPOCH='P12_ND_29Q06_E30C'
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
    need(d['attempt']=='P12_ND_29Q06' and type(d['once']) is int and d['once']==1)
    need(q.same(d['registration'],t['quote']))
    for k in ('valid_from_ns','valid_until_ns'):need(type(t[k]) is int and d[k]==t[k])
    need(t['valid_from_ns']<=time.time_ns()<t['valid_until_ns']<=t['quote']['row'][4])
    need(type(t['floor_bytes']) is int and type(t['floor_nodes']) is int and
         t['floor_bytes']>=192<<20 and t['floor_nodes']>=384)
    q.check_terms(t['quote'],t['terms'])
def run():
    p=types.ModuleType('trusted')
    p.__file__=str(W/'pack_live.py')
    exec(compile(get(Path(p.__file__),'32710db2035612145ca5d454de78d5db93ea9e6de729521ac778833cf3d7f9f8'),
                 p.__file__,'exec',dont_inherit=True),vars(p))
    j=p.bridge()
    q=j.module(j.inventory(),'issue')
    tr=get(R/'P12_ND_29Q06_30E_terms.json','b3a9d0e5b5c90cba25a2aa03042e92c827f8b625ef344843d2c0e735dab77ce9')
    dr=get(R/'P12_ND_29Q06_30E_debit.json','a4b86581c3bddd555aca099a6e6b332e3106c51169498806c376be45b8da8243')
    t=j.decode(json.loads(tr))
    d=j.decode(json.loads(dr))
    pair_input(q,t,d)
    registered=j.compare30(t['quote'])
    j.fresh(registered,time.time_ns())
    pins=d['pins']
    files={'ND_AUTHORITY_30C':A/'ND_AUTHORITY_30C.md','cND_AUTHORITY_30C':A/'CLAIMS_ND_AUTHORITY_30C.txt',
        'njoin':W/'join_live.py','nps':W/'dispatch_live.ps1','nfg':W.parents[2]/'foreground6_r3.py',
        'nlink':W/'records/link.txt','nmap':W/'ordinary30a.json',
        'ndco':X.parent/'HANDOFF_ND_COST_30C.md','ndcc':X.parent/'CLAIMS_HANDOFF_ND_COST_30C.txt'}
    b={k:get(v,pins[k]) for k,v in files.items()}
    p.pair(b['ndco'],b['ndcc'])
    p.pair(b['ND_AUTHORITY_30C'],b['cND_AUTHORITY_30C'])
    need(b['nlink'].decode('utf-8-sig').strip().split(' | ')[-5:]==
         [pins['nps'],h(get(W/'pack_live.py')),pins['nfg'],pins['nmap'],pins['njoin']])
    if sys.argv[1]=='test':
        try:pair_input(q,t,dict(d,once=2))
        except ValueError:print('six fields and debit observed match, changed once observed deny')
        else:raise AssertionError
        return
    need(sys.argv[1]=='stage')
    top=Path(json.load(sys.stdin))
    stage=get(top/'keeper_30c.stage')
    review=get(top/'review_30c.stage')
    s=j.decode(p.parse(stage))
    a=j.decode(p.parse(review))
    need(s['order']==a['order']==pins['ND_AUTHORITY_30C'] and s['program']==a['program']==p.JOIN)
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
    cmd=p.render(blobs,mapped,proof,registered)
    need(cmd.startswith(p.HEAD.encode('ascii')) and cmd.endswith(b'ND_FOREGROUND_06\n'))
    reg=dict(index=f['index'],epoch=f['epoch'],generation=registered['generation'],command=h(cmd),
             reservation=j.box(registered))
    blobs['registry']=json.dumps(reg,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
    need(q.same(j.decode(p.parse(blobs['registry'])['reservation']),registered))
    targets={k:top/(k+'.json') for k in blobs}
    need(not any(x.exists() for x in targets.values()))
    need(not any((top/n).exists() for n in ('request.sh','ACCESS_ISSUE.md','CLAIMS_ACCESS_ISSUE.txt')))
    need(b'ND06_PRIVATE' not in get(top/'ACCESS_ISSUE.static'))
    need(time.time_ns()<t['valid_until_ns'])
    for k,path in targets.items():save(path,blobs[k])
    need(h(cmd)==p.parse(get(targets['registry']))['command'])
    print('30E desk, retained independent review, command assembly and registry readback PASS')
if __name__=='__main__':
    try:run()
    except BaseException as e:
        print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
