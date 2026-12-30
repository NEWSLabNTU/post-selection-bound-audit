"""Original 30I custody after independent debit. Assemble only, never issue."""
from pathlib import Path
import json,types,sys,time,traceback,os
from hashlib import sha256
X=Path(__file__).resolve().parent
W=X.parents[4]
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=A/'records'
EPOCH='P12_ND_29Q08_E30I'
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
    need(d['attempt']=='P12_ND_29Q08' and type(d['once']) is int and d['once']==1)
    need(q.same(d['registration'],t['quote']))
    for k in ('valid_from_ns','valid_until_ns'):need(type(t[k]) is int and d[k]==t[k])
    need(t['valid_from_ns']<=time.time_ns()<t['valid_until_ns']<=t['quote']['row'][4])
    need(type(t['floor_bytes']) is int and type(t['floor_nodes']) is int and
         t['floor_bytes']>=192<<20 and t['floor_nodes']>=384)
    q.check_terms(t['quote'],t['terms'])
def run():
    p=types.ModuleType('trusted')
    p.__file__=str(X/'pack08i.py')
    exec(compile(get(Path(p.__file__),'0dd0026ce2ac8bb4830605956cbf29813d5a835c33887e0b469af7a4173bb295'),
                 p.__file__,'exec',dont_inherit=True),vars(p))
    j=p.bridge()
    q=j.module(j.inventory(),'issue')
    regpath=R/'P12_ND_29Q08_30I_register.json'
    regpin='eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7'
    regargs=(regpath,regpin,12873)
    j.bind08(*regargs)
    def document(n,pin,kind):
        import re
        need(re.fullmatch('P12_ND_29Q08_[a-zA-Z0-9_]+_'+kind+'[.]json',n) and re.fullmatch('[a-f0-9]{64}',pin))
        return get(R/n,pin)
    tr=document(sys.argv[2],sys.argv[3],'terms')
    dr=document(sys.argv[4],sys.argv[5],'debit')
    t=j.decode(json.loads(tr))
    d=j.decode(json.loads(dr))
    pair_input(q,t,d)
    registered=j.compare30(t['quote'])
    j.fresh(registered,time.time_ns())
    pins=d['pins']
    auth=get(A/'ND_AUTHORITY_30I.md','447881f1dd767bb298a995515c642c9f3f3d4e50272307022b53295f9c8f9bdf')
    ack=get(A/'CLAIMS_ND_AUTHORITY_30I.txt','3d2265c2149c08dd3f86b9cc654bb67de869b6a33d451941921986b8f804513e')
    p.pair(auth,ack)
    need(pins['ND_AUTHORITY_30I']==h(auth) and pins['cND_AUTHORITY_30I']==h(ack))
    need(pins['nr8file']==regpin and h(tr)=='4c8940508ce7c9cd6696b13cf17a6599ac9e53e1aac6a0702b0f1fdc6ae5e8bb'
         and h(dr)=='499f02a532ff492daea6bd606a4e1ab50e22812ffab5a2a35d585669a922463c')
    need(t['floor_bytes']==486539264 and t['floor_nodes']==1216)
    need(d['confirmed_charge']==dict(other_control=[10063872,0,139,0],other_private=[65536,0,5,0]))
    get(R/'nd_debit_30i.py','59e52535f4de136f12ebe6349e1037ec951eba3d7b161d1e331a4afbee06fb98')
    original=get(R/'nd_debit_30i.txt','75e2ec9098af0b7c0e769555d0a389d8f0a088b3331305672c068d858cc7a5c1')
    need(b'rc=0' in original.splitlines())
    b=dict(auth=auth)
    p.pair(get(W/'c30/r2/HANDOFF_ND_COST_30C.md',pins['ndco']),get(W/'c30/r2/CLAIMS_HANDOFF_ND_COST_30C.txt',pins['ndcc']))
    p.pair(get(X/'HANDOFF_08I_r2.md','b4194e9d534b6999bf8b976c0d0a2ad890045b9cbab4a98f7226e4b7573d4583'),
           get(X/'CLAIMS_HANDOFF_08I_r2.txt','9f6864f5b085deb659dde9bba178ab3c85e83a714501a9af14138d11377b8ad5'))
    labels=get(X/'public08i.txt',pins['pu8']).decode().splitlines()
    files=['dispatch08i.ps1','pack08i.py','foreground08i.py','image08i.json','join08i.py']
    need(labels==[k+' '+h(get(X/k,pins[n])) for k,n in zip(files,('nn8','np8','ng8','ni8','nj8'))])
    need(pins['nj8']==p.JOIN and pins['ni8']==p.MAP and pins['ng8']==p.MAIN)
    for leaf,n in [('fixed/local08.json','nloc8'),('fixed/ordinary08.json','nord8'),
                   ('records/verify08i.txt','ev8'),('records/hold08i.txt','is8'),('records/release08i.txt','rv8')]:
        get(X/leaf,pins[n])
    if sys.argv[1]=='test':
        try:pair_input(q,t,dict(d,once=2))
        except ValueError:print('six fields and debit observed match, changed once observed deny')
        else:raise AssertionError
        return
    need(sys.argv[1]=='stage')
    top=Path(json.load(sys.stdin))
    stage=get(top/'keeper_30i2.stage')
    review=get(top/'review_30i2.stage')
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
    draft=get(top/'ACCESS_ISSUE.static')
    need(b'ND08_PRIVATE' not in draft and b'pending_install' in draft and b'Action: none' in draft)
    need(time.time_ns()<t['valid_until_ns'])
    for k,path in targets.items():save(path,blobs[k])
    need(h(cmd)==p.parse(get(targets['registry']))['command'])
    print('08 desk, retained independent review, command assembly and registry readback PASS')
if __name__=='__main__':
    try:run()
    except BaseException as e:
        print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
