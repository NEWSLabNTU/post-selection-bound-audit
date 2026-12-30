"""Original 30L custody after independent debit. Assemble only, never issue."""
from pathlib import Path
import json,types,sys,time,traceback,os
from hashlib import sha256
X=Path(__file__).resolve().parent
W=X.parents[5]
F=X/'c'
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=A/'records'
EPOCH='P12_ND_29Q10_E30L'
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
    need(d['attempt']=='P12_ND_29Q10' and type(d['once']) is int and d['once']==1)
    need(q.same(d['registration'],t['quote']))
    for k in ('valid_from_ns','valid_until_ns'):need(type(t[k]) is int and d[k]==t[k])
    need(t['valid_from_ns']<=time.time_ns()<t['valid_until_ns']<=t['quote']['row'][4])
    need(type(t['floor_bytes']) is int and type(t['floor_nodes']) is int and
         t['floor_bytes']>=192<<20 and t['floor_nodes']>=384)
    q.check_terms(t['quote'],t['terms'])
def run():
    p=types.ModuleType('trusted')
    p.__file__=str(F/'pack10.py')
    exec(compile(get(Path(p.__file__),'cb623539b5979f37cc33b3a8758a34e8d0e7cbd99f43e1f5cb4e1706e49318a9'),
                 p.__file__,'exec',dont_inherit=True),vars(p))
    j=p.bridge()
    q=j.module(j.inventory(),'issue')
    regpath=R/'P12_ND_29Q10_30L_register.json'
    regpin='b2883a1e94d025dc3d544cf9dbda4c531372c15c35909f1aa5c49002ec773af1'
    regargs=(regpath,regpin,12873)
    j.bind10(*regargs)
    def document(n,pin,kind):
        import re
        need(re.fullmatch('P12_ND_29Q10_[a-zA-Z0-9_]+_'+kind+'[.]json',n) and re.fullmatch('[a-f0-9]{64}',pin))
        return get(R/n,pin)
    tr=document(sys.argv[2],sys.argv[3],'terms')
    dr=document(sys.argv[4],sys.argv[5],'debit')
    t=j.decode(json.loads(tr))
    d=j.decode(json.loads(dr))
    pair_input(q,t,d)
    registered=j.compare30(t['quote'])
    j.fresh(registered,time.time_ns())
    pins=d['pins']
    auth=get(A/'ND_AUTHORITY_30L.md','ba134d1f07f98330bf3d739b09aa883acff8ee6dd24e4024a9b919fa662cf941')
    ack=get(A/'CLAIMS_ND_AUTHORITY_30L.txt','d1f21a2821f7b436e7b95da2a41f84de5004483acbf9abde4d8c064723182107')
    p.pair(auth,ack)
    need(pins['ND_AUTHORITY_30L']==h(auth) and pins['cND_AUTHORITY_30L']==h(ack))
    need(pins['nr10file']==regpin and h(tr)=='6d9a28585d7bb89899e0ebaab7c1edd71be4dd807c677b5a822448e95423d563'
         and h(dr)=='8df3e272ff763cbd1869c1b85b1dd0ac11f74ee67cf02994a8eec6582ab12a34')
    need(t['floor_bytes']==486539264 and t['floor_nodes']==1216)
    need(d['confirmed_charge']==dict(other_control=[10063872,0,139,0],other_private=[65536,0,5,0]))
    get(R/'nd_debit_30l.py','4cd3194f756c80200db0b0d69f3d72a805e7615aad69d1603ee547112f8d6e7b')
    original=get(R/'nd_debit_30l.txt','8a7b4ec3955e94809b4db5d30b2cbf9305ed1eb85e449d2308e9dfef20755c6e')
    need(b'rc=0' in original.splitlines())
    b=dict(auth=auth)
    p.pair(get(W/'c30/r2/HANDOFF_ND_COST_30C.md',pins['ndco']),get(W/'c30/r2/CLAIMS_HANDOFF_ND_COST_30C.txt',pins['ndcc']))
    p.pair(get(X/'HANDOFF_30L.md','5f33e7dd88cc1afa75f0fa2fb232f2ead11e23c33b15afe178fcff7a74cbc507'),
           get(X/'CLAIMS_HANDOFF_30L.txt','5e9819184c6ea55b2dcddd9c7be5807ad1cb82c4575d621b9f5bbac526f6b2b5'))
    labels=get(F/'manifest.txt',pins['n10mf']).decode().splitlines()
    files=['dispatch10.ps1','pack10.py','foreground10.py','image10.json','join10.py']
    need(labels==[k+' '+h(get(F/k,pins[n])) for k,n in zip(files,('nn10','np10','ng10','ni10','nj10'))])
    need(pins['nj10']==p.JOIN and pins['ni10']==p.MAP and pins['ng10']==p.MAIN)
    get(F/'local10.json','b7736124bcee6fb063475eeed6bc9c623b141f47c6edf6c428cb66ba7cb17abc')
    get(F/'ordinary10.json',pins['nord10'])
    for leaf,n in [('records/build.txt','ev10b'),('records/hold10.txt','n10co2'),('records/projection10.txt','pu10'),
                   ('c/revision.diff','rev10'),('custody10.py','c10')]:
        get(X/leaf,pins[n])
    get(F/'issue_l.py',pins['u10'])
    p.pair(get(X/'COST_30L.md',pins['n10co0']),get(X/'CLAIMS_COST_30L.txt',pins['n10coc']))
    if sys.argv[1]=='test':
        try:pair_input(q,t,dict(d,once=2))
        except ValueError:print('six fields and debit observed match, changed once observed deny')
        else:raise AssertionError
        return
    need(sys.argv[1]=='stage')
    top=Path(json.load(sys.stdin))
    stage=get(top/'keeper_30l.stage')
    review=get(top/'review_30l.stage')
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
    need(b'ND10_PRIVATE' not in draft and b'pending_install' in draft and b'Action: none' in draft)
    need(time.time_ns()<t['valid_until_ns'])
    for k,path in targets.items():save(path,blobs[k])
    need(h(cmd)==p.parse(get(targets['registry']))['command'])
    print('10 desk, retained independent review, command assembly and registry readback PASS')
if __name__=='__main__':
    try:run()
    except BaseException as e:
        print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
