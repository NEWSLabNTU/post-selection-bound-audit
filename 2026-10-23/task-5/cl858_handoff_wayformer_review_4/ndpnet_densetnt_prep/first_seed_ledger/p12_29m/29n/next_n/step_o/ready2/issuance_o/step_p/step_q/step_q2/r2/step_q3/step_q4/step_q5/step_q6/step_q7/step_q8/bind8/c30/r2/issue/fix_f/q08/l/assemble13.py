"""Original 31F custody after independent debit. Assemble only, never issue."""
from pathlib import Path
import json,types,sys,time,traceback,os
from hashlib import sha256
X=Path(__file__).resolve().parent
W=X.parents[5]
F=X/'q13r'
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=A/'records'
EPOCH='P12_ND_29Q13_E31F'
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
    need(d['attempt']=='P12_ND_29Q13' and type(d['once']) is int and d['once']==1)
    need(q.same(d['registration'],t['quote']))
    for k in ('valid_from_ns','valid_until_ns'):need(type(t[k]) is int and d[k]==t[k])
    need(t['valid_from_ns']<=time.time_ns()<t['valid_until_ns']<=t['quote']['row'][4])
    need(type(t['floor_bytes']) is int and type(t['floor_nodes']) is int and
         t['floor_bytes']>=192<<20 and t['floor_nodes']>=384)
    q.check_terms(t['quote'],t['terms'])
def run():
    p=types.ModuleType('trusted')
    p.__file__=str(F/'pack13.py')
    exec(compile(get(Path(p.__file__),'3678faaf84fd70b24b7bb2ec1d3eafe8ba3d914acd1e5ff4cf38c12a127a31c1'),
                 p.__file__,'exec',dont_inherit=True),vars(p))
    j=p.bridge()
    q=j.module(j.inventory(),'issue')
    regpath=R/'P12_ND_29Q13_31F_register.json'
    regpin='b709c5c5ef54beeeaf8a1e6279408b1550464041df09bef4439249fd15c32336'
    regargs=(regpath,regpin,12873)
    j.bind13(*regargs)
    def document(n,pin,kind):
        import re
        need(re.fullmatch('P12_ND_29Q13_[a-zA-Z0-9_]+_'+kind+'[.]json',n) and re.fullmatch('[a-f0-9]{64}',pin))
        return get(R/n,pin)
    tr=document(sys.argv[2],sys.argv[3],'terms')
    dr=document(sys.argv[4],sys.argv[5],'debit')
    t=j.decode(json.loads(tr))
    d=j.decode(json.loads(dr))
    pair_input(q,t,d)
    registered=j.compare30(t['quote'])
    j.fresh(registered,time.time_ns())
    pins=d['pins']
    auth=get(A/'ND_AUTHORITY_31F.md','d0d36ed95b6676eda591a7f7bf90e319c2c882fa14a28881d7966b4d2725d590')
    ack=get(A/'CLAIMS_ND_AUTHORITY_31F.txt','6e5275668888e3f925997dde47714a6b9814cf31844f1e7cec95385b10aa090b')
    p.pair(auth,ack)
    final=get(A/'ND_RUN_31F_r2.md','856985be966f2141d7c0900124c80c66aa2814b4e9d04df1bafc00c70bd7c032')
    p.pair(final,get(A/'CLAIMS_ND_RUN_31F_r2.txt','054c3f9c018da8d879ca9f88c44368c831e79872e48d71a6185e788c4cd5cb3a'))
    claims={k:(T/n[3:],v) for k,m,n,v in (line.split(' | ') for line in final.decode('utf-8-sig').splitlines() if line.startswith('C') and (' | sha | ' in line or ' | exec | ' in line))}
    def bound(n):return get(*claims['C'+str(n)])
    need(auth==bound(9750) and ack==bound(9751) and dr==bound(9756) and tr==bound(9757))
    need(claims['C9708']==(regpath,regpin) and q.same(d['registration'],registered))
    need(t['floor_bytes']==486539264 and t['floor_nodes']==1216)
    need(d['confirmed_charge']==dict(other_control=[10203136,0,156,0],other_private=[69632,0,5,0]))
    need(pins=={claims['C'+str(i)][0].name:claims['C'+str(i)][1] for i in (9752,9759,9708,9758,9703,9766,9706,8159,9707,9700,9765)})
    b=dict(auth=auth)
    p.pair(bound(9752),bound(9753))
    labels=bound(9703).decode().splitlines()
    files=['dispatch13.ps1','pack13.py','foreground13.py','image13.json','join13.py']
    need(labels==[k+' '+h(bound(n)) for k,n in zip(files,(8236,8235,8237,8238,8234))])
    need(h(bound(8234))==p.JOIN and h(bound(8238))==p.MAP and h(bound(8237))==p.MAIN)
    get(X/'records/projection13.txt','31f16f933a02d6b29c561f8f91e9b8bd70c5d9a0989132caacecd9dee2602d14')
    for n,file in [(9758,X/'records/hold13.txt'),(9760,F/'local13.json'),(9761,F/'ordinary13.json'),(9762,X/'custody13.py'),(9763,X/'hold13.ps1'),(8245,F/'side4.py'),(9785,F/'phase.py'),(9155,F/'issue_13.py'),(9781,T/j.inventory()['A'][0])]:
        need(file==claims['C'+str(n)][0] and h(bound(n))==claims['C'+str(n)][1])
    if sys.argv[1]=='test':
        try:pair_input(q,t,dict(d,once=2))
        except ValueError:print('six fields and debit observed match, changed once observed deny')
        else:raise AssertionError
        return
    need(sys.argv[1]=='stage')
    top=Path(json.load(sys.stdin))
    stage=get(top/'keeper_31f.stage')
    review=get(top/'review_31f.stage')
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
    need(b'ND13_PRIVATE' not in draft and b'pending_install' in draft and b'Action: none' in draft)
    need(time.time_ns()<t['valid_until_ns'])
    for k,path in targets.items():save(path,blobs[k])
    need(h(cmd)==p.parse(get(targets['registry']))['command'])
    print('13 desk, retained independent review, command assembly and registry readback PASS')
if __name__=='__main__':
    try:run()
    except BaseException as e:
        print('STOP',type(e).__name__)
        sys.exit(1)
