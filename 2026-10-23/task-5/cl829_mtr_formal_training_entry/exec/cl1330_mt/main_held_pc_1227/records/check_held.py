from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import io, types, datetime, stat, contextlib, traceback, subprocess
from pathlib import PurePosixPath
def pin(file,expected):
    b=file.read_bytes()
    ck(file.name,sha(b),expected)
    return b
def wire(x):
    return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('ascii')
def trial():
    raw=pin(home/'receive_held.py','e4e1a98da89344d11b856a47155c4bf70b3dca33bede2f06d379f0f0c3df91b6')
    request=pin(home/'request_held.sh','72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3')
    log_source=pin(root/r'cl131_post_seed2_tools\phase_b\ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    origin=pin(rec/'source_held.txt','c85376e7af068c45d85ea3ac91d8f8eaed99e519150958fdb5739ed2c17e7068').decode('utf8')
    rel=json.loads(pin(root/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\RELEASE.json','c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'))
    rx=types.ModuleType('receiver_candidate')
    rx.__file__=str(home/'receive_held.py')
    exec(compile(raw,rx.__file__,'exec'),rx.__dict__)
    s,port=rx.components()
    ck('pinned wrapper',rx.WP,sha(log_source))
    ck('wrapper explicit public path',str(port.LOG),str(root/'cl131_post_seed2_tools/phase_b/ssh_log'))
    ck('first statement',request.splitlines()[0],b'nvidia-smi --help >/dev/null 2>&1 || exit 70')
    line=re.search(r'C301 9 step joint_01 ended (\S+) rc (\d+) after (\S+) s, peak (\d+) MB',origin)
    ck('parent hook in prior receipt',bool(line),True)
    code=re.search(r'C301 25 joint step: JOINT_step_01.json, acceptance (\d+)',origin)
    ck('joint hook in prior receipt',bool(code),True)
    names=['B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3']
    head=['line','member','unit']+[x+t for x in names for t in ['_mm','_lower_mm','_upper_mm']]+[
        'state_W4','state_W2','state_W1','state_W3','Delta_mm','m_mm']
    rows=[head]
    for k in ['20261006','20261007','20261008','joint']:
        tail=['A','B','','E','0.125','9.25'] if k=='joint' else ['']*6
        rows.append(['MTR-F',k,'mm']+['1234567.125','-0.0','1e+24']*8+tail)
    def tsv(rows):
        return ''.join('\t'.join(r)+'\n' for r in rows).encode('ascii')
    data=tsv(rows)
    # Only fixed output syntax. The fields and values below are invented examples.
    text=('HELD MTR_F_SUPPLEMENT_PRIVATE.tsv: 20261007, 2 blank cells, no record\n'
          'HELD MTR_F_SUPPLEMENT_PRIVATE.tsv: mean, 2 blank cells, no record\n'
          'HELD reading of the three seeds: values covered by the small-cell rule are suppressed\n'
          'HELD projection, three seeds: point/primary/Kp\n'
          'HELD projection, three seeds: companion/top1/delete/sign/0/stay/window/donor\n'
          'HELD joint interval L, defined in 18 of 1000 draws\n'
          'HELD item 12b, arm F, 20261006: 1 cells with four or fewer windows\n'
          'HELD item 12b, arm F, 20261008: 2 cells with four or fewer windows\n'
          'HELD item 12b, arm C, 20261008: 3 cells with four or fewer windows\n'
          'COMPLETE, some values held back\n')
    pairs=[['profile/12b/C','small_cell'],['profile/12b/F','small_cell'],
           ['projection/companion/top1/delete/sign/0/stay/window/donor','small_cell'],
           ['projection/point/primary/Kp','small_cell'],['projection_interval/L','undefined'],
           ['projection_reading','small_cell'],['supplement','executed_share_unavailable']]
    listing=('field\tcategory\n'+''.join('\t'.join(p)+'\n' for p in pairs)).encode('ascii')
    want=wire(dict(main=data.decode('ascii'),held=pairs))
    e=dict(at=line[1],rc=int(line[2]),seconds=float(line[3]),peak_mb=int(line[4]),out=sha(b'child'),err=sha(b''))
    stamp=int(datetime.datetime.strptime(line[1],'%Y-%m-%dT%H:%M:%S%z').timestamp())*10**9-10000000000
    extra=['statistics','certificate','endpoint','projection','profile']
    pins={k:sha(k.encode()) for k in extra+['supplement']}
    pins['primary']=sha(data)
    note='main and supplement received'
    x=dict(pins,line='MTR-F',passers=[20261006,20261007,20261008],status=0,note=note,
           offered=['primary','supplement'],second_read_requested=False,at_ns=stamp)
    x.update({k+'_note':'recorded' for k in extra})
    base='/home/thsxw/mtr_womd_first_read_run1/root'
    a=base+'/joint/a01'
    q=dict(folder=a,pins=dict(pins,exit=sha(wire(x))),status=0,note=note,acceptance=int(code[1]),out=text,
           err='',seconds=44,peak_mb=512,disclosures=rel['disclosures'],order_control=rel['order_control'],release='c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9')
    keys=[base+'/admin/EXIT_joint_01.json',base+'/admin/JOINT_step_01.json',a+'/MTR_F_EXIT.json',a+'/MTR_F_MAIN_PRIVATE.tsv']
    fs=dict(zip(keys,[wire(e),wire(q),wire(x),data]))
    ck('four exact files',list(s.ORDER),keys)
    # The real request runs against in-memory descriptors, never a path on a machine.
    opened=[]
    class P(PurePosixPath):
        def resolve(self,strict=False):
            return self
        def lstat(self):
            where=str(self)
            file=where in fs
            return types.SimpleNamespace(st_dev=1,st_ino=where,st_uid=1000090,
                st_mode=(stat.S_IFREG|0o600) if file else (stat.S_IFDIR|0o700),
                st_nlink=1,st_size=len(fs.get(where,b'')),st_mtime_ns=stamp,st_ctime_ns=stamp)
    class F(io.BytesIO):
        def __init__(self,name):
            self.name=name
            super().__init__(fs[name])
        def fileno(self):
            return self.name
    def opening(p,flags):
        ck('request flags '+str(len(opened)),flags,131072|2048)
        opened.append(p)
        return p
    s.Path=P
    s.os=types.SimpleNamespace(uname=lambda:types.SimpleNamespace(nodename='newslab-server-241'),
        getuid=lambda:1000090,geteuid=lambda:1000090,getenv=lambda k:'',open=opening,
        O_RDONLY=0,O_NOFOLLOW=131072,O_NONBLOCK=2048,fdopen=lambda p,m:F(p),fstat=lambda p:P(p).lstat())
    old=sys.modules.get('pwd')
    sys.modules['pwd']=types.SimpleNamespace(getpwuid=lambda uid:types.SimpleNamespace(pw_name='thsxw'))
    try:
        result=s.read_once()
    finally:
        if old is None:sys.modules.pop('pwd')
        else:sys.modules['pwd']=old
    ck('single ordered requests',opened,keys)
    ck('only two fields and exact precision',sha(result),sha(want))
    main,h=rx.decode(s,result)
    ck('main byte equality',main==data,True)
    ck('header',main.decode().splitlines()[0].split('\t'),head)
    ck('HELD only named pairs',h,listing)
    ck('main widths',[len(r.split(b'\t')) for r in main.splitlines()],[33]*5)
    ck('member labels',[r.split(b'\t')[1] for r in main.splitlines()[1:]],[b'20261006',b'20261007',b'20261008',b'joint'])
    def no(tag,expected,fn):
        try:fn()
        except (s.Stop,rx.Reject) as exc:
            ck('intentional negative '+tag,str(exc),expected)
        else:ck(tag,'accepted',expected)
    def change(k,val,why,limit):
        def get(p):
            requests.append(p)
            return val if p==keys[k] else fs[p]
        requests=[]
        no(why,why,lambda:s.packet(get))
        ck(why+' stop before subsequent access',requests,keys[:limit])
    change(0,wire(dict(e,rc=1)),'exit',1)
    change(1,wire(dict(q,folder=a[:-1]+'2')),'batch',2)
    change(1,wire(dict(q,release='a'*64)),'batch',2)
    change(1,wire(dict(q,acceptance=0)),'acceptance',2)
    change(1,wire(dict(q,pins=dict(q['pins'],exit='0'*64))),'record-pin',3)
    change(1,wire(dict(q,pins=dict(q['pins'],primary='0'*64))),'members',3)
    change(3,data.replace(b'1234567.125',b'1234567.126',1),'primary-pin',4)
    for tag,old,new,why in [('field','point/primary/Kp','point/primary/Kextra','projection'),
                            ('free','no record','no record plus original text','reason'),
                            ('unknown','item 12b, arm F','unknown, arm F','unknown'),
                            ('end','COMPLETE, some values held back','COMPLETE','verdict')]:
        say('single field',tag)
        change(1,wire(dict(q,out=text.replace(old,new,1))),why,2)
    no('column','header',lambda:s.table(data.replace(b'W4_mm',b'W1_mm',1)))
    no('omitted row','header',lambda:s.table(tsv(rows[:-1])))
    no('wrong seed','member',lambda:s.table(data.replace(b'20261008',b'20261006',1)))
    no('filled original blank','blank',lambda:s.table(data.replace(b'\t\t\n',b'\tA\t\n',1)))
    no('unknown grade','grade',lambda:s.table(data.replace(b'\tA\tB',b'\tZ\tB',1)))
    no('extra raw field','envelope',lambda:rx.decode(s,wire(dict(json.loads(result),extra='anything'))))
    no('raw item','fields',lambda:rx.decode(s,wire(dict(json.loads(result),held=[['profile/12b/C',text]]))))
    entry=dict(me=rx.SID,owner=rx.SID,aces=[dict(who=rx.SID,type=0,right=2032127,inherit=3,prop=0)])
    no('other reader','acl',lambda:rx.verify_acl(dict(entry,aces=[dict(entry['aces'][0],who='S-1-1-0')]),True))
    no('different path','destination',lambda:rx.local_private(home))
    # Sole authorised custody parent. No retrieval subdirectory and no common wrapper log used.
    ck('owner perimeter',rx.inspect(rx.PRIVATE),1)
    rx.TARGET.mkdir()
    place=rx.prepared(rx.TARGET/'synthetic')
    target=root/'cl_mainline_private_20261226/mtr_womd_main_held_1227/synthetic'
    ck('actual synthetic private destination',place,target)
    public=rec/'synthetic_log'
    public.mkdir()
    called=[]
    def dummy(cmd,**kwargs):
        ck('original SSH arguments',cmd,['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes',
                '-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4',
                'thsxw@10.4.42.241','bash --noprofile --norc -s'])
        ck('exact request bytes',kwargs['input']==request,True)
        ck('wrapper capture',kwargs['capture_output'],True)
        ck('timeout',kwargs['timeout'],600)
        called.append(True)
        return types.SimpleNamespace(returncode=0,stdout=result,stderr=b'')
    port.subprocess=types.SimpleNamespace(run=dummy,TimeoutExpired=subprocess.TimeoutExpired)
    so,se=io.StringIO(),io.StringIO()
    with contextlib.redirect_stdout(so),contextlib.redirect_stderr(se):
        n=rx.bridge(s,port,public,place)
    ck('mock-only numbered ticket and single call',(n,len(called)),(1,1))
    ck('no console', (so.getvalue(),se.getvalue()),('',''))
    pub=public/'0001_10.4.42.241'
    ck('only public log names',sorted(p.name for p in pub.iterdir()),['meta.json','request.txt'])
    meta=json.loads((pub/'meta.json').read_bytes())
    ck('same audit row',json.loads((public/'index.jsonl').read_bytes()),meta)
    ck('true hashes and mock rc',[meta[k] for k in ('rc','stdout_sha256','stderr_sha256','request_sha256')],[0,sha(want),sha(b''),sha(request)])
    ck('no dummy content in ordinary log',any(b'1234567.125' in p.read_bytes()
       for p in [pub/'meta.json',pub/'request.txt',public/'index.jsonl']),False)
    files=['stdout.txt','stderr.txt','MTR_F_MAIN_PRIVATE.tsv','HELD.tsv','proof.json']
    ck('ACL owner only, parent + two directories + five files',rx.inspect(rx.PRIVATE,rx.TARGET,place,*[place/f for f in files]),8)
    for key,b in zip(files,[want,b'',data,listing]):
        ck('private '+key,sha((place/key).read_bytes()),sha(b))
    ck('private proof',json.loads((place/files[-1]).read_bytes())['port'],meta)
    ck('post delivery code',sha((home/'receive_held.py').read_bytes()),sha(raw))
    ck('post request',sha((home/'request_held.sh').read_bytes()),sha(request))
    ck('post wrapper',sha(rx.WRAPPER.read_bytes()),sha(log_source))
try:
    trial()
except BaseException:
    traceback.print_exc(file=out)
    ck('after',sha(src.read_bytes()),sys.argv[1])
    say('RESULT: STOP')
    raise SystemExit(2)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
