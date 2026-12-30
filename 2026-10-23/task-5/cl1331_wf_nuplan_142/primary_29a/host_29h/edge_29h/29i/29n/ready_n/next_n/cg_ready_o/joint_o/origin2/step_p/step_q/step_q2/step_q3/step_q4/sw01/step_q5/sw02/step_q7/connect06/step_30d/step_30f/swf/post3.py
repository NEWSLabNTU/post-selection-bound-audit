"""Original PC evidence only. Never calls the sender."""
from pathlib import Path
import hashlib, json, datetime, sys, ast
D=Path(__file__).resolve().parent
T=Path.cwd()
LOG=T/'cl131_post_seed2_tools/phase_b/ssh_log/12885_10.4.42.241'
def sha(b):
    return hashlib.sha256(b).hexdigest()
def check(key,got,want):
    print(key,'observed',got,'expected',want,flush=True)
    if type(got)!=type(want) or got!=want:
        raise ValueError(key)
def read(p,h):
    b=p.read_bytes()
    check(p.name,sha(b),h)
    return b
def wire(x):
    return (json.dumps(x,separators=(',',':'),sort_keys=True,allow_nan=False)+'\n').encode()
def stamp(t):
    return datetime.datetime.fromisoformat(t.split('.')[0]+t[-6:] if '.' in t else t)
def main():
    here=Path(__file__).resolve()
    check('actual helper name',here.name,'post3.py')
    files=[here.name,'records/outer.txt','records/command.txt','POST.tsv']
    check('pins',len(sys.argv)-1,len(files))
    _,outer,command,_=[read(D/n,h) for n,h in zip(files,sys.argv[1:])]
    order=read(T/'cl_mainline_coord_resume_20261226/takeover/P09_HOST06_30F_r3.md',
               'b2fc160cb4394100362bda59666978829ec181b0c6b5f8ba46c15d1a76f68252')
    req=read(D.parent/'host06.sh','5074e5db5c37f6b5f37d7bc3a13bdef34fae69796692fc15212774717fb97a14')
    guide=read(D.parent/'REQUEST_30F.txt','fcd86b66c8bb67fbd16e824602364059cd1ef7843295a2463cd94abbffc1d903')
    check('exact invocation',command.decode().splitlines(),[order.decode().splitlines()[6]])
    check('request guide line',command.decode().splitlines()[0],guide.decode().splitlines()[3])
    check('request size',len(req),37825)
    meta,so,se,copy=[read(LOG/n,h) for n,h in [["meta.json","3befcfcbf0002ff361a7458787e57a6e0c1bfa9b038c6d70582b0fbf9bee3bc0"],["stdout.txt","42ab40ad5a00d88eac49f682297251324b98e747d2dfb8b60c4160af82879e66"],["stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],["request.txt","479966201d03370549fd0c49491c70fedc244ce523c9bea4f5ed6b7c0f54e753"]]]
    m=json.loads(meta)
    check('raw return is integer',type(m['rc']) is int,True)
    check('exit',m['rc'],0)
    check('changed exit would reject',dict(m,rc=1)['rc']==0,False)
    check('empty stderr',len(se),0)
    check('request storage CRLF only',copy==b'\r\n'.join(req.split(b'\n')),True)
    check('fixed metadata',m,dict(n=12885,host='10.4.42.241',request_sha256=sha(req),
            start=m['start'],end=m['end'],stdout_sha256=sha(so),stderr_sha256=sha(se),rc=0))
    lines=outer.decode().splitlines()
    check('console separator',lines[2:3],[''])
    lines=lines[:2]+lines[3:]
    check('outer five lines',len(lines),5)
    check('outer receipt',lines[1].encode()+b'\n'==so,True)
    check('outer and wrapper',lines[2:4],['[ssh_log] #12885 host=10.4.42.241 rc=0','outer=0'])
    check('observed time order, second precision',
          stamp('2026-12-30T11:45:00+08:00')<=stamp(lines[0])<=stamp(m['start'])
          <=stamp(m['end'])<=stamp(lines[4])<stamp('2026-12-30T12:45:00+08:00'),True)
    body=req.split(b'\n',4)[4].rsplit(b'\nCG_SOFTWARE_Q2',1)[0]
    table=next(ast.literal_eval(n.value) for n in ast.parse(body).body if
               isinstance(n,ast.Assign) and n.targets[0].id=='ROWS')
    check('ordered entries',sha(wire(table)),'5a25a35c6607887f056b9f1c73b9e4f37c4ae32e3ddd415937b136c877075099')
    check('first file',table[0][0],'release06.py')
    r=json.loads(so)
    check('new directory',type(r['identity'][1]) is int and r['identity'][1]>0 and
          r['identity'][1] not in (36447877,36447878,36447904),True)
    check('allocation',type(r['allocated_bytes']) is int and type(r['fragment_bytes']) is int
          and r['allocated_bytes']>0 and r['allocated_bytes']%512==0 and r['fragment_bytes']>0,True)
    expected=dict(status='P09_HOST06_SOFTWARE_ONLY',host='newslab-server-241',uid=1000090,
            root=[2065,36447877],code=[2065,36447878],name='host06_30f',
            identity=[2065,r['identity'][1]],count=9,logical_bytes=57279,inodes=10,
            allocated_bytes=r['allocated_bytes'],fragment_bytes=r['fragment_bytes'],
            base='47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542',
            delta='1f4d09bb613dd71af6647f69a0a7c2d802ef7f98d272661ad8fecf1e843886fa',
            entries=sha(wire(table)),entry=table[0][2])
    for k,v in expected.items():
        check(k,r[k],v)
    check('single canonical frame',so==wire(expected),True)
    check('bad entry rejected',so==wire(dict(expected,entry='0'*64)),False)
    check('program after',sha(Path(__file__).read_bytes()),sys.argv[1])
    print('PASS original 12885 software only')
if __name__=='__main__':
    main()
