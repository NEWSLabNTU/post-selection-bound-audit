"""Offline only. Fake POSIX files, local synthetic receiver, in-process original audit wrapper with SSH fully replaced."""
from pathlib import Path
import collections,contextlib,copy,hashlib,io,json,os,stat,sys,types
from unittest.mock import Mock
D=Path(__file__).resolve().parent
R=D/'records'
SIM=R/'fixture_print_only'
T=D.parents[1]
req=D/'print_pair.sh'
rec=D/'receive_pair.py'
src=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
pins=[(req,'346957f2738e13696f113991ba58f53bd2a8fd967df65986a4085541f71efc40'),(rec,'9f1bebde8f573d33bff6a5434ded6ab257379f9336254efcab00f1d600da110f'),(src,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')]
def ck(tag,x,y):
    print(tag,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def bind():
    for p,h in pins:ck(p.name,hashlib.sha256(p.read_bytes()).hexdigest(),h)
bind()
raw=req.read_bytes()
body=raw.split(b"<<'END_PRINT_PC'\n",1)[1].split(b'\nEND_PRINT_PC\n',1)[0]
ck('shell head',raw.splitlines()[:2],[b'set -eu',b'nvidia-smi --help >/dev/null'])
ck('request shared validation',rec.read_bytes().startswith(body.split(b'import os,stat,sys')[0]),True)
def load(buf,p):
    scope=dict(__name__='isolated_test',__file__=str(p))
    exec(compile(buf,p.name,'exec'),scope)
    return scope
srv=load(body,req)
cli=load(rec.read_bytes(),rec)
def dump(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
models=('AutoBot','NDPNet','Wayformer')
controls=('S-CG(F0)','S-N6')
arms=('S','CG(F0)','N6')
base=('E','H','rm1','rm3','rm7','rm15')
axes=['le14','15-31','gt31','32-44','45-64','65+']
def obs(n=2.5):return {'point':n,'A95':[n-1,n+1],'invalid_draws':0}
def metric():return dict(mm=obs(),fraction_E=obs())
def metrics():return {x:metric() for x in base}
def panel(n):
    pairs={a+'-'+b:dict(left_short_equal_long=[0,n,0],delta=metrics(),equal_budget={s:metric() for s in ('left','right','delta')}) for a in models for b in models if a!=b}
    return dict(n=n,models={m:metrics() for m in models},pairs=pairs)
def col(n):return {m:{k:obs(n) for k in arms} for m in models}
def ctrl():return {k:obs() for k in controls}
secret=8756432.53125
spec={'ten':[(5,5),(4,5),(6,4),(3,2),(6,5)],'physical':[(4,5),(5,5),(7,3)]}
def fixture(sections):
    def scale(s):
        rows={}
        gaps=[]
        weights=[0]*(10 if s=='ten' else 3)
        for k,(lo,hi) in enumerate(sections[s]):
            weights[k]=lo+hi+1
            n=secret if min(lo,hi)<5 else 2.5
            row=dict(low_n=lo,high_n=hi,high_minus_low=col(n))
            if s=='ten':row.update(low=col(n),high=col(n))
            if min(lo,hi)==0:
                gaps.append([k,lo,hi])
                for key in ('high_minus_low','low','high'):
                    if key in row and (key=='high_minus_low' or (key=='low' and not lo) or (key=='high' and not hi)):
                        row[key]={m:{a:dict(point=None,A95=None,invalid_draws=20000) for a in arms} for m in models}
            rows[str(k)]=row
        if gaps:
            return dict(by_layer=rows,missing='positive-weight-strata'),dict(missing='positive-weight-strata',weight_counts=weights,index_low_high=gaps)
        return dict(by_layer=rows,standardized_high_minus_low=col(8.75)),dict(weight_counts=weights,by_model={m:ctrl() for m in models},equal=ctrl())
    a,b={},{}
    for s in ('ten','physical'):a[s],b[s]=scale(s)
    b['descriptive_only']={k:None if any('missing' in x for x in b.values()) else True for k in controls}
    def cube():return [[[0]*4 for _ in range(4)] for _ in range(6)]
    t=dict(objects=axes,speed_mps=['[0,0.5)','[0.5,5)','[5,inf)','missing'],status=['all','eligible','no','unknown'],
           models={m:cube() for m in models},common=cube(),common_eligible_by_ndp_outer_layer_0_to_9=[[0]*10 for _ in range(6)])
    return dict(table1=t,table2_children={k:panel(7) for k in axes[3:]},table3_arms=a,table3_4=b)
o=panel(25)
a=fixture(spec)
a['table3_arms']['ten']['by_layer']['0']['low']['AutoBot']['S'].update(A95=None,invalid_draws=1)
a['table3_4']['ten']['equal']['S-N6'].update(A95=None,invalid_draws=2)
a['table3_4']['descriptive_only']['S-N6']=None
ob,ab=dump(o),dump(a)
class Files:
    def __init__(self,first,second,fault=''):
        self.data={'overall.json':first,'additional.json':second}
        self.fault=fault
        self.calls=[]
        self.reads=[]
        self.stats=collections.Counter()
        self.path=types.SimpleNamespace(realpath=lambda p:p+'/wrong' if fault=='alias' else p)
        for i,key in enumerate(('O_DIRECTORY','O_NOFOLLOW','O_CLOEXEC','O_NONBLOCK')):setattr(self,key,1<<i)
        self.O_RDONLY=0
    def getuid(self):return 10
    def geteuid(self):return 10
    def open(self,name,flags,dir_fd=None):
        if dir_fd is None:
            if name!='/home/thsxw/cl1329_b2_01/item28g01' or flags!=7:raise AssertionError()
            return 0
        if dir_fd!=0 or flags!=14:raise AssertionError()
        self.calls.append(name)
        return 1+list(self.data).index(name)
    def fdopen(self,fd,mode):
        if mode!='rb':raise AssertionError()
        name=list(self.data)[fd-1]
        blob=self.data[name]
        owner=self
        class Reader(io.BytesIO):
            def read(self):owner.reads.append(name);return super().read()
        return Reader(blob)
    def close(self,fd):pass
    def lstat(self,p):return self.fstat(0)
    def stat(self,name,dir_fd,follow_symlinks):
        if dir_fd!=0 or follow_symlinks:raise AssertionError()
        return self.fstat(1+list(self.data).index(name))
    def fstat(self,k):
        self.stats[k]+=1
        err=self.fault if k==2 else ''
        mode=(stat.S_IFDIR|0o700) if k==0 else (stat.S_IFREG|0o600)
        if self.fault=='dir-mode' and not k:mode|=0o040
        if err=='link':mode=stat.S_IFLNK|0o600
        if err=='mode':mode|=0o040
        return types.SimpleNamespace(st_mode=mode,st_uid=90 if err=='owner' else 10,st_nlink=2 if err=='hard' else 1,
            st_dev=1,st_ino=k,st_size=0 if not k else len(list(self.data.values())[k-1]),
            st_mtime_ns=int(err=='changed' and self.stats[k]>2),st_ctime_ns=2)
def station(first=ob,second=ab,fault=''):
    stream=io.BytesIO()
    f=Files(first,second,fault)
    srv['os']=f
    srv['sys']=types.SimpleNamespace(stdout=types.SimpleNamespace(buffer=stream))
    code=srv['main']()
    return code,stream.getvalue(),f
def inspect(label,data,expected):
    status,wire,f=station(ob,dump(data))
    ck(label+' exit',status,0)
    ck(label+' opens',f.calls,['overall.json','additional.json'])
    ck(label+' reads',f.reads,f.calls)
    note,same,safe,last=wire.split(b'\n')
    msg=json.loads(note)
    ck(label+' first report',list(sorted(msg)),['missing','not_defined','suppressed','suppressed_count'])
    ck(label+' total bytes',same==ob,True)
    ck(label+' hidden locations',msg['suppressed'],expected)
    ck(label+' hidden count',msg['suppressed_count'],len(expected))
    oracle=copy.deepcopy(data)
    for tag,k in expected:
        row=oracle['table3_arms'][tag]['by_layer'][str(k)]
        for name in set(row)-{'low_n','high_n'}:del row[name]
    ck(label+' all retained fields',safe==dump(oracle) and last==b'',True)
    ck(label+' no small cell value',str(secret).encode() in wire,False)
    return wire,msg
wire,report=inspect('edge',a,[['ten',1],['ten',2],['ten',3],['physical',0],['physical',2]])
ck('source null band', ['table3_arms.ten.by_layer.0.low.AutoBot.S.A95','invalid-draws'] in report['missing'],True)
ck('contrast null band',['table3_4.ten.equal.S-N6.A95','invalid-draws'] in report['missing'],True)
ck('descriptive null',['table3_4.descriptive_only.S-N6','descriptive-null'] in report['missing'],True)
ck('unset physical columns',report['not_defined'],['table3_arms.physical.by_layer.*.low','table3_arms.physical.by_layer.*.high','table3_4.ten.by_layer','table3_4.physical.by_layer'])
g=fixture({'ten':[(0,5),(6,0),(0,0)],'physical':[(6,6),(0,0)]})
gw,gm=inspect('zero',g,[['ten',0],['ten',1],['ten',2],['physical',1]])
ck('positive weight gap',['table3_arms.ten.standardized_high_minus_low','positive-weight-strata'] in gm['missing'],True)
for why in ('empty-target','missing-speed','no-certified-layers'):
    v=copy.deepcopy(a)
    subs=dict(missing=why)
    if why=='missing-speed':subs['windows']=1
    for key in ['table3_4','table3_arms']:v[key]['ten']=subs
    rc,sw,_=station(ob,dump(v))
    ck('stored missing '+why,rc==0 and ['table3_4.ten.missing',why] in json.loads(sw.splitlines()[0])['missing'],True)
def closed(label,p=ob,q=ab,fault=''):
    rc,b,_=station(p,q,fault)
    ck('no emission '+label,(rc,len(b)),(1,0))
for fault in ['link','hard','alias','owner','mode','dir-mode','changed']:closed(fault,fault=fault)
closed('overall unknown',p=dump(dict(o,ids=['bad'])))
closed('additional unknown',q=dump(dict(a,source_hash='bad')))
closed('truncated',q=ab[:-1])
closed('duplicate',p=b'{"n":25,'+ob[1:])
closed('nan',p=ob.replace(b'2.5',b'NaN',1))
closed('inf',q=ab.replace(b'2.5',b'1e999',1))
closed('type',p=dump(dict(o,n=True)))
for name,bad in [('low_n',True),('high_n',-1),('outside',1),('high_minus_low',None)]:
    v=copy.deepcopy(a)
    v['table3_arms']['ten']['by_layer']['1'][name]=bad
    closed('hidden '+name,q=dump(v))
# Replace transport before entering the production wrapper. No child process can run.
SIM.mkdir()
wrapfile=SIM/'ssh_log.py'
wbytes=src.read_bytes()
with wrapfile.open('xb') as file:file.write(wbytes)
trace=[]
acls=[]
def run(argv,**kw):
    if argv[0]!=sys.executable or argv[1:]!=['-IB','-X','utf8',str(wrapfile),'10.4.42.241','--script',str(req),'--timeout','120']:raise AssertionError()
    if kw['cwd']!=SIM or kw['stdout']!=-1 or kw['stderr']!=-1 or kw['stdin']!=-3:raise AssertionError()
    w=load(wbytes,wrapfile)
    def fake_ssh(args,**opts):
        if args[0]!='ssh' or args[-2:]!=['thsxw@10.4.42.241','bash --noprofile --norc -s'] or opts['input']!=raw:raise AssertionError()
        trace.append('synthetic')
        rc,output,f=station()
        return types.SimpleNamespace(returncode=rc,stdout=output,stderr=b'')
    w['subprocess']=types.SimpleNamespace(run=fake_ssh,DEVNULL=-3)
    buf,err=io.StringIO(),io.StringIO()
    old=sys.argv
    try:
        sys.argv=argv[4:]
        with contextlib.redirect_stdout(buf),contextlib.redirect_stderr(err):rc=w['main']()
    finally:sys.argv=old
    return types.SimpleNamespace(returncode=rc,stdout=buf.getvalue().encode(),stderr=err.getvalue().encode())
def protect(p):
    if p!=SIM and SIM not in p.parents:raise AssertionError()
    cli['ordinary'](p,True)
    acls.append(p.name)
cli.update(BOX=SIM,private=protect,sys=types.SimpleNamespace(argv=['receiver','PRINT28G',sha(raw)],executable=sys.executable),
           subprocess=types.SimpleNamespace(run=run,DEVNULL=-3,PIPE=-1))
def run_receiver(label,exitcode,expected):
    one,two=io.StringIO(),io.StringIO()
    with contextlib.redirect_stdout(one),contextlib.redirect_stderr(two):rc=cli['main']()
    ck(label+' exact status and no data',(rc,one.getvalue()==expected+'\n',two.getvalue()==''),(exitcode,True,True))
cli['private']=Mock(side_effect=ValueError('synthetic ACL refusal'))
run_receiver('blocked ACL',1,'PRINT28G HOLD')
ck('no transport when ACL denied',len(trace),0)
cli['private']=protect
run_receiver('isolated full pass',0,'PRINT28G OK')
ck('one synthetic SSH',trace,['synthetic'])
ck('folders guarded',set(acls)=={SIM.name,'delivery','ssh_log','0001_10.4.42.241'},True)
dest=SIM/'delivery'
names=['missing_first.json','overall.json','additional.json']
ck('delivery set',sorted(p.name for p in dest.iterdir()),sorted(names))
for name,expected in zip(names,wire.splitlines()):ck('saved '+name,(dest/name).read_bytes()==expected,True)
run_receiver('repeated',1,'PRINT28G HOLD')
ck('no second SSH',len(trace),1)
try:cli['write_new'](dest/'overall.json',b'bad')
except FileExistsError:dup=True
else:dup=False
ck('no overwrite',dup and (dest/'overall.json').read_bytes()==ob,True)
folder=SIM/'ssh_log'/'0001_10.4.42.241'
saved={n:(folder/n).read_bytes() for n in ['request.txt','stdout.txt','stderr.txt','meta.json']}
ck('audit receives only filtered stream',saved['stdout.txt']==wire and saved['stderr.txt']==b'',True)
def invoke(case,expect):
    rawcopy=saved.copy()
    info=json.loads(rawcopy['meta.json'])
    body=wire
    fail=False
    if case=='unfiltered':body=wire.split(b'\n')[0]+b'\n'+ob+b'\n'+ab+b'\n'
    if case=='notice':body=dump(dict(report,suppressed_count=0))+b'\n'+b'\n'.join(wire.split(b'\n')[1:])
    if case=='overflow':body=wire+b'extra\n'
    if case=='swap':body=ob+b'\n'+wire.splitlines()[0]+b'\n'+wire.splitlines()[2]+b'\n'
    rawcopy['stdout.txt']=body
    info['stdout_sha256']=sha(body)
    if case=='req':rawcopy['request.txt']=b'wrong'
    if case=='err':rawcopy['stderr.txt']=b'wrong'
    if case=='mismatch':rawcopy['stdout.txt']=b'wrong'
    for key,bad in [('n',2),('host','example.invalid'),('rc',255),('end','2001-01-01T00:00:00+08:00'),('stdout_sha256','wrong')]:
        if case==key:info[key]=bad
    rawcopy['meta.json']=dump(info)
    stdout=body+b'\n[ssh_log] #1 host=10.4.42.241 rc=0\n'
    if case=='trailer':stdout=stdout.replace(b'#1 host',b'#2 host')
    if case=='crlf':stdout=stdout.replace(b'\n',b'\r\n')
    proc=types.SimpleNamespace(returncode=int(case=='outer'),stdout=stdout,stderr=b'wrong' if case=='outererr' else b'')
    try:result=cli['receive'](proc,raw,rawcopy.__getitem__)
    except ValueError:fail=True
    ck('packet '+case,not fail,expect)
    if expect:ck('readback '+case,list(result)==body.splitlines(),True)
for tag in ('ok','crlf','unfiltered','notice','overflow','swap','req','err','mismatch','n','host','rc','end','stdout_sha256','trailer','outer','outererr'):
    invoke(tag,tag in ('ok','crlf'))
bind()
print('RESULT: PASS')
