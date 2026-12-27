from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent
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

import ast
wrapper=root/'cl131_post_seed2_tools/phase_b/ssh_log.py'
ck('original wrapper',sha(wrapper.read_bytes()),'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
wsource=wrapper.read_text('utf8')
rules={n.targets[0].id:re.compile(ast.literal_eval(n.value.args[0])) for n in ast.parse(wsource).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('DENY','RM')}
ck('two wrapper rules',sorted(rules),['DENY','RM'])
def static(f,pin):
    raw=f.read_bytes()
    ck(f.name+' input',sha(raw),pin)
    s=raw.decode()
    ck('site first',s.startswith('nvidia-smi --help >/dev/null || exit 70\n'),True)
    ck('LF',b'\r' not in raw and raw.endswith(b'\n'),True)
    for name,r in rules.items():ck(f.name+' '+name,r.findall(s),[])
    return s


from unittest.mock import patch
import os,contextlib,io,copy,types,shlex
D=mt/'first_read_two_kept'
def module(f,pin):
    data=f.read_bytes()
    ck(str(f),sha(data),pin)
    env={'__name__':'fixture','__file__':str(f)}
    exec(compile(data,str(f),'exec'),env)
    return env
def reject(tag,f,why):
    try:f()
    except ValueError as e:ck(tag,str(e),why)
    else:ck(tag,'accepted','denied')
kit=module(home/'carrier26_r2.py','f74b2efbf96230118428301fca1eaf446010cded0e5dfe3259ddeef95587f228')
comp=module(home/'compare_shards.py','8ae97d0377c3302071df9125674d1591d954711ce07b378c046d5114280cb3a6')
rel=json.loads((home/'RELEASE.json').read_bytes())
pin=comp['PIN']
ck('release',sha((home/'RELEASE.json').read_bytes()),pin)
cases={}
for name,h in kit['pins'].items():
    s=static(home/name,h)
    body=s.split("<<'MTR_PY'\n",1)[1].rsplit('\nMTR_PY\n',1)[0]
    env={'__name__':'fixture'}
    exec(compile(body,name,'exec'),env)
    cases[name]=env
    ck('release '+name,env['PIN'],pin)
    ck('argv '+name,kit['argv'](name,h),[sys.executable,'-IB',str(wrapper),'10.4.42.241','--script',str(home/name),'--timeout','660' if '540' in name else '600'])
    reject('wrong pin '+name,lambda:kit['argv'](name,'0'*64),'request pin')
base=rec/'dry26'
base.mkdir()
def put(p,data):
    with p.open('xb') as h:h.write(data)
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def parallel(extra=None):
    return dict(seed=20261006,release=pin,label_source='asked, not opened',windows=5858,apart_windows=5858,unequal=0,stage_on_the_stand_in='through',stand_in_reached_C=True,context_difference_within_tolerance=True,apart_feature=1e-12,apart_mm={x:1e-9 for x in ('threshold_S','threshold_N6','C','W1','W2','W4')})
a=cases['receipt_prelabel.sh']['assess']
good=parallel()
ck('equal cutoff',a(good,20261006),[1e-9,1e-12,True])
for k in good['apart_mm']:
    bad=parallel()
    bad['apart_mm'][k]=1.001e-9
    ck(k,a(bad,20261006)[2],False)
ck('feature',a(dict(good,apart_feature=1.001e-12),20261006)[2],False)
for k,v,msg in [('seed',20261007,'prelabel identity'),('release','x','prelabel identity'),('label_source','opened','prelabel identity'),('windows',5857,'support'),('unequal',1,'support'),('stand_in_reached_C',False,'completion')]:
    reject(k,lambda:a(dict(good,**{k:v}),20261006),msg)
doc=copy.deepcopy(rel)
doc['counts']=[1]
rows={}
for s in doc['seeds']:
    for arm in ('F','C','O','O_CERT'):
        key=str(s)+'_'+arm
        w=base/key/'w'
        w.mkdir(parents=True)
        put(w/('a'*24+'.npz'),b'synthetic')
        doc['ledgers'][str(s)][arm]['root']=str(w.parent)
        rows[key]=[1,9]
ck('stat only',cases['shards.sh']['census'](doc),rows)
def snap(t,delta=0):
    rr={k:[5858,9000] for k in rows}
    rr['20261006_F'][1]+=delta
    b=b'241 1\n'+wire(dict(kind='stat_only_v1',release=pin,at_ns=t,by_arm=rr))
    return b,sha(b)
with contextlib.redirect_stdout(out):
    ck('3 snapshots',comp['compare']([snap(1),snap(2),snap(3)]),3)
    reject('byte diff',lambda:comp['compare']([snap(1),snap(2,1)]),'snapshot rejected')
    reject('same sample',lambda:comp['compare']([snap(1),snap(1)]),'snapshot rejected')

cores={9,10,12,13,14,19,20,23}
check=wire(dict(step='check',state='accepted',release=pin,mode='real'))+b'check rc 0\n'
pre=check+wire(dict(step='prelabel',state='complete'))+b'prelabel rc 0\n'
single=pre+wire(dict(step='20261006',state='complete'))+b'20261006 rc 0\n'
cases['receipt_check.sh']['check_trace'](check.decode().splitlines())
reject('prior rc',lambda:cases['receipt_check.sh']['check_trace'](check.decode().replace('rc 0','rc 1').splitlines()),'prior check rc')
raw=(home/'RELEASE.json').read_bytes()
def make_admin(folder,change=''):
    admin=folder/'root/admin'
    admin.mkdir(parents=True)
    put(folder/'root.USED',raw)
    put(admin/'RELEASE.json',raw)
    for s in rel['seeds']:
        put(admin/('EXIT_prelabel_%d_01.json'%s),wire(dict(rc=0)))
        put(admin/('PRELABEL_%d.json'%s),wire(dict(good,seed=s)))
    return admin

def done06(admin,change):
    put(admin/'START_20261006_01.json',wire({}))
    put(admin/'EXIT_20261006_01.json',wire(dict(rc=int(change=='exit'),at='now')))
    put(admin/'CHECK_20261006_01.json',wire(dict(out=('fail' if change=='gate' else 'gate passed')+'\n'+('F ACCEPTED, C refused' if change=='C' else 'F ACCEPTED, C accepted')+'\n')))
    h=dict(release=pin,seed=20261006,acceptance=int(change=='acceptance'),judged='owner' if change=='judged' else 'none',open=['gap'] if change=='open' else [])
    put(admin/'HANDED_20261006.json',wire(h))
def prepare(name,stage,pretext,folder,change='none'):
    env=cases[name]
    folder.mkdir()
    env.update(RUN=folder,KIT=base/'kit')
    if pretext:put(folder/'parent.txt',pretext)
    if stage in ('20261006','all'):
        adm=make_admin(folder)
        if stage=='all':done06(adm,change)
        if change=='used':put(adm/('ACCESS_'+('20261006' if stage!='all' else '20261007')+'.jsonl'),wire({}))
    return env
fake=base/'interpreter'
put(fake,b'never executed')
cfg=copy.deepcopy(rel)
cfg['interpreter'].update(path=str(fake),sha256=sha(fake.read_bytes()))
def job(env,stage,now,allowed):
    with patch.object(os,'sched_getaffinity',create=True,return_value=allowed),patch.object(env['time'],'time_ns',return_value=now):
        return env['build'](cfg,stage)
now=rel['valid_from_ns']+100
for i,(name,stage,trace) in enumerate([('check.sh','check',b''),('prelabel.sh','prelabel',check),('single06.sh','20261006',pre),('after06.sh','all',single)]):
    env=prepare(name,stage,trace,base/('step'+str(i)))
    ck('step',env['STEP'],stage)
    result=job(env,stage,now,cores)
    ck('single step',[x for x in result.splitlines() if x.startswith('P ')],['P '+stage])
    ck('parent args',shlex.split(next(x.strip().split(' 2>&1')[0] for x in result.splitlines() if 'parent41.py' in x)),[str(fake),'-B','-s',str(env['KIT']/'code/parent41.py'),str(env['RUN']/'RELEASE.json'),pin,'$1'])
    ck('propagate exit','local statuses=("\x24{PIPESTATUS[@]}")' in result and 'return "\x24{statuses[0]}"' in result,True)
    ck('cores','taskset -pc 9,10,12,13,14,19,20,23 $$' in result,True)
    reject('missing core',lambda:job(env,stage,now,cores-{9}),'cpuset')
    if i<3:reject('expired',lambda:job(env,stage,cfg['expires_ns'],cores),'time')
    else:ck('post06 not TTL',job(env,stage,cfg['expires_ns'],cores),result)
    say('synthetic template only',result)
for k,msg in [('exit','06 exit'),('gate','06 gate'),('C','06 acceptance'),('acceptance','06 handed'),('judged','06 handed'),('open','06 handed'),('used','used')]:
    e=prepare('after06.sh','all',single,base/('fail_'+k),k)
    reject(k,lambda:job(e,'all',now,cores),msg)
e=prepare('single06.sh','20261006',pre,base/'used06','used')
reject('used06',lambda:job(e,'20261006',now,cores),'used')
e=prepare('prelabel.sh','prelabel',check,base/'usedpre')
put(e['RUN']/'root.USED',raw)
reject('usedpre',lambda:job(e,'prelabel',now,cores),'attempt')
for name,w in [('look0.sh',['0']),('look540.sh',['540']),('look_all0.sh',['0','all']),('look_all540.sh',['540','all'])]:
    env=cases[name]
    env['RUN']=D
    ck(name+' argv',env['command'](rel),[rel['interpreter']['path'],'-B','-s',str(D/'watch/look41.py'),rel['root']]+w)
    env['secure']=lambda p:b'modified'
    reject('watch digest',lambda:env['command'](rel),'watch')
for n in ('06','07','08'):
    s='202610'+n
    env=cases['active'+n+'.sh']
    top=base/('active'+n)
    env.update(RUN=top,KIT=base/'kit')
    adm=make_admin(top)
    put(top/'parent.txt',check+wire(dict(step=s,state='started',pid=44,at='clock',attempt=1)))
    def spec(step,arg):return [cfg['interpreter']['path'],'-B','-s',str(env['KIT']/('code/'+step+'41.py')),str(top/'RELEASE.json'),pin,arg]
    put(adm/('START_'+s+'_01.json'),wire(dict(argv=spec('seed',s),parent=23)))
    seen=[]
    env['live']=lambda pid,argv:seen.append((pid,argv))
    with contextlib.redirect_stdout(out):env['observe'](cfg,s)
    ck('activation '+s,seen,[(23,spec('parent',s if n=='06' else 'all')),(44,spec('seed',s))])
    close=cases['close'+n+'.sh']
    ck('same seed',[env['SEED'],close['SEED']],[s,s])
    put(adm/('EXIT_'+s+'_01.json'),wire(dict(rc=0,at='clock')))
    put(adm/('CHECK_'+s+'_01.json'),wire(dict(out='gate passed\nF ACCEPTED, C accepted\n')))
    acc=wire(dict(seed=int(s),attempt=1,release=pin))+wire(dict(seed=int(s),read_again=2))
    put(adm/('ACCESS_'+s+'.jsonl'),acc)
    h=wire(dict(seed=int(s),release=pin,acceptance=0,judged='none',open=[]))
    put(adm/('HANDED_'+s+'.json'),h)
    ck('close '+s,close['summary'](adm,s),dict(seed=s,at='clock',exit_rc=0,release=pin,opened=True,access=sha(acc),handed=sha(h),read_again=2,points=[True]*4))

env=cases['started.sh']
top=base/'pre_live'
adm=make_admin(top)
env.update(RUN=top,KIT=base/'kit')
events=b''
cmds={100:spec('parent','prelabel')}
for i,s in enumerate(cfg['seeds']):
    step='prelabel_'+str(s)
    cmds[101+i]=spec('prelabel',str(s))
    events+=wire(dict(step=step,attempt=1,at='clock',pid=101+i,state='started'))
    put(adm/('START_'+step+'_01.json'),wire(dict(parent=100,argv=cmds[101+i])))
put(top/'parent.txt',check+events)
class MockProc:
    def __init__(self,pid=None):self.pid=pid
    def __truediv__(self,k):return MockProc(int(k) if self.pid is None else self.pid)
    def read_bytes(self):return b''.join(os.fsencode(x)+b'\0' for x in cmds[self.pid])
    def stat(self):return types.SimpleNamespace(st_uid=1000090)
env['Path']=lambda name:MockProc()
with patch.object(os,'getuid',create=True,return_value=1000090),patch.object(os,'sched_getaffinity',create=True,return_value=cores) as m:
    with contextlib.redirect_stdout(out):env['startup'](cfg)
    ck('three parent+child cores',m.call_count,6)
    m.return_value=cores-{23}
    reject('wrong cpuset',lambda:env['startup'](cfg),'affinity')
# Mock the only transport call. Fixture writes below dry26, never uses an actual SSH log.
dest=base/'carrier'
(dest/'records').mkdir(parents=True)
kit['home']=dest
kit['wrapper']=dest/'mock_wrapper'
put(kit['wrapper'],wrapper.read_bytes())
toolpin=sha(Path(kit['__file__']).read_bytes())
def transport(argv,cwd,capture_output):
    request=Path(argv[5]).read_bytes()
    no=100+len(calls)
    calls.append(argv)
    d=dest/'ssh_log'/(str(no)+'_10.4.42.241')
    d.mkdir(parents=True)
    rc=3 if argv[5].endswith('look0.sh') else 0
    reply=b'mocked'
    put(d/'request.txt',request.replace(b'\n',b'\r\n'))
    put(d/'stdout.txt',reply)
    put(d/'stderr.txt',b'')
    put(d/'meta.json',wire(dict(n=no,host='10.4.42.241',request_sha256=sha(request),stdout_sha256=sha(reply),stderr_sha256=sha(b''),rc=rc)))
    return types.SimpleNamespace(returncode=0,stdout=('[ssh_log] #%d host=10.4.42.241 rc=%d'%(no,rc)).encode(),stderr=b'')
calls=[]
with patch.object(kit['subprocess'],'run',side_effect=transport):
    for name,pin1 in kit['pins'].items():
        put(dest/name,(home/name).read_bytes())
        tag='once' if name in ('check.sh','prelabel.sh','single06.sh','after06.sh') else '0001'
        with contextlib.redirect_stdout(out):got=kit['deliver'](name,pin1,tag,toolpin)
        ck(name+' transport',got,3 if name=='look0.sh' else 0)
        if tag=='once':reject('no rollover',lambda:kit['deliver'](name,pin1,'0002',toolpin),'sole request')
    ck('no repeat',len(calls),18)
ck('carrier post',sha(Path(kit['__file__']).read_bytes()),toolpin)
for name,pin1 in kit['pins'].items():ck('post '+name,sha((home/name).read_bytes()),pin1)
ck('post release',sha((home/'RELEASE.json').read_bytes()),pin)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('PC synthetic only. No real subprocess, network, tmux, job, ledger or label. PASS')
