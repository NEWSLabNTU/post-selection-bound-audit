"""Original 30M custody after independent debit. Assemble only, never issue."""
from pathlib import Path
import json,types,sys,time,traceback,os
from hashlib import sha256
X=Path(__file__).resolve().parent
W=X.parents[5]
F=X/'e'
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=A/'records'
EPOCH='P12_ND_29Q11_E30M'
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
    need(d['attempt']=='P12_ND_29Q11' and type(d['once']) is int and d['once']==1)
    need(q.same(d['registration'],t['quote']))
    for k in ('valid_from_ns','valid_until_ns'):need(type(t[k]) is int and d[k]==t[k])
    need(t['valid_from_ns']<=time.time_ns()<t['valid_until_ns']<=t['quote']['row'][4])
    need(type(t['floor_bytes']) is int and type(t['floor_nodes']) is int and
         t['floor_bytes']>=192<<20 and t['floor_nodes']>=384)
    q.check_terms(t['quote'],t['terms'])
def run():
    p=types.ModuleType('trusted')
    p.__file__=str(F/'pack11.py')
    exec(compile(get(Path(p.__file__),'fb243e70d5f41e6d7000ad85411201e3ba1b70656de3b2f1b4e17f04722dd4f4'),
                 p.__file__,'exec',dont_inherit=True),vars(p))
    j=p.bridge()
    q=j.module(j.inventory(),'issue')
    regpath=R/'P12_ND_29Q11_30M_register.json'
    regpin='2ac373141a056b1067638ba4fd0150a3562f5c78189535a49fd4c1a53f0027f0'
    regargs=(regpath,regpin,12873)
    j.bind11(*regargs)
    def document(n,pin,kind):
        import re
        need(re.fullmatch('P12_ND_29Q11_[a-zA-Z0-9_]+_'+kind+'[.]json',n) and re.fullmatch('[a-f0-9]{64}',pin))
        return get(R/n,pin)
    tr=document(sys.argv[2],sys.argv[3],'terms')
    dr=document(sys.argv[4],sys.argv[5],'debit')
    t=j.decode(json.loads(tr))
    d=j.decode(json.loads(dr))
    pair_input(q,t,d)
    registered=j.compare30(t['quote'])
    j.fresh(registered,time.time_ns())
    pins=d['pins']
    auth=get(A/'ND_AUTHORITY_30M.md','6dc10de562f9ce848e5c4a64f2e17c304e90b46510e6a47c692f0e3342431b0f')
    ack=get(A/'CLAIMS_ND_AUTHORITY_30M.txt','4e0e752106bec9f9ac7bf1374c902a84ffce1afa9364177a4a785f4a3804f2d6')
    p.pair(auth,ack)
    need(pins['ND_AUTHORITY_30M']==h(auth) and pins['cND_AUTHORITY_30M']==h(ack))
    need(pins['nr11file']==regpin and h(tr)=='bba524d95f86db4ac5e134483f7026f7f716a1079c34a88cb3c50cf03e064d97'
         and h(dr)=='8b5f32fb5223da55b6c8744525cac56ac0df0041c70515b3a810803a878548ed')
    need(t['floor_bytes']==486539264 and t['floor_nodes']==1216)
    need(d['confirmed_charge']==dict(other_control=[10063872,0,139,0],other_private=[65536,0,5,0]))
    need(pins['nr11file']==h(get(regpath,regpin)) and q.same(d['registration'],registered))
    need(pins['n11co2']==h(get(X/'records/hold11.txt')) and pins['n11p']==h(get(X/'records/projection11.txt')))
    b=dict(auth=auth)
    p.pair(get(W/'c30/r2/HANDOFF_ND_COST_30C.md',pins['ndco']),get(W/'c30/r2/CLAIMS_HANDOFF_ND_COST_30C.txt',pins['ndcc']))
    p.pair(get(T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/l10/CONFIRM_M.md',pins['k11m0']),get(T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/l10/CLAIMS_CONFIRM_M.txt',pins['k11m1']))
    labels=get(F/'manifest.txt',pins['n11mf']).decode().splitlines()
    files=['dispatch11.ps1','pack11.py','foreground11.py','image11.json','join11.py']
    need(labels==[k+' '+h(get(F/k,pins[n])) for k,n in zip(files,('nn11','np11','ng11','ni11','nj11'))])
    need(pins['nj11']==p.JOIN and pins['ni11']==p.MAP and pins['ng11']==p.MAIN)
    get(F/'local11.json','f4972cf4c513382dc7bf9cdb8e9975579f97d1a5bb39ef55868ab396bdabdf9e')
    get(F/'ordinary11.json',pins['nord11'])
    get(F/'local11.json',pins['loc11'])
    for leaf,n in [('records/hold11.txt','n11co2'),('records/projection11.txt','n11p'),('custody11.py','n11c'),
                   ('hold11.ps1','n11h'),('e/side4.py','side11'),('e/phase.py','phase11'),('e/issue_m.py','n11iss')]:
        get(X/leaf,pins[n])
    get(T/j.inventory()['A'][0],pins['assemble11'])
    if sys.argv[1]=='test':
        try:pair_input(q,t,dict(d,once=2))
        except ValueError:print('six fields and debit observed match, changed once observed deny')
        else:raise AssertionError
        return
    need(sys.argv[1]=='stage')
    top=Path(json.load(sys.stdin))
    stage=get(top/'keeper_30m.stage')
    review=get(top/'review_30m.stage')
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
    need(b'ND11_PRIVATE' not in draft and b'pending_install' in draft and b'Action: none' in draft)
    need(time.time_ns()<t['valid_until_ns'])
    for k,path in targets.items():save(path,blobs[k])
    need(h(cmd)==p.parse(get(targets['registry']))['command'])
    print('11 desk, retained independent review, command assembly and registry readback PASS')
if __name__=='__main__':
    try:run()
    except BaseException as e:
        print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
