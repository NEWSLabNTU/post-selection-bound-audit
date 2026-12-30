from pathlib import Path
from hashlib import sha256
import os,sys,json,subprocess,ast
D=Path(__file__).resolve().parent
W=D.parents[4]
T=W.parents[19]
def get(p,h):
    b=p.read_bytes()
    assert sha256(b).hexdigest()==h
    return b
def inputs():
    j=json.loads(get(W.parent/'local8.json','c468de6fa291bf8add492360de8878f6bc8b43fcb5cd522eae02994c5f6cabb8'))
    m=json.loads(get(W/'ordinary30a.json','33ae51c3342e463395cd58f09188e155e08026135a3f29a9c1c7f3fe0a163672'))
    def read(k):
        n,h={**j,**m}[k]
        return get(T/n,h)
    bill=read('bill')
    a={}
    for row in bill.decode('ascii').splitlines():
        lane,kind,n,h=row.split('\t')
        if lane=='software':
            assert Path(n).name not in a
            a[Path(n).name]=(n,h,get(T/n,h))
    assert len(a)==55
    return a,bill,read
if __name__=='__main__':
    a,bill,read=inputs()
    code=a['entry_h.py'][2].decode().splitlines()
    assert code[8].strip()=="os.environ[name]='1'"
    guard=read('W')
    assert sha256(guard).hexdigest()=='dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562'
    source=get(W/'pack07h.py','f0dfc0b6eac12da7b24c1780ef3435e27c438cf51f31532c5201599bfc0d1474')
    head=next(x for x in source.decode().splitlines() if x.startswith('/usr/bin/env -i '))
    settings=dict(v.split('=',1) for v in head.split(' -i ')[1].split(' /usr/bin/taskset')[0].replace("''","").split())
    for v in ast.literal_eval(ast.parse('\n'.join(code[7:9])).body[0].iter):assert settings[v]=='1'
    # Child uses no tree imports. Observe only the closed event class of each startup operation.
    probe="""import os,sys,json
g={'__name__':'check_only'}
exec(compile(%r,'worker_q3.py','exec'),g)
seen=[]
def audit(event,args):
    if event in g['BLOCK'] or event.startswith(('socket.','os.exec','os.fork','os.spawn')):
        kind,val,flags=g['event'](event,args)
        assert kind=='block'
        k=os.fsdecode(args[0]) if event in ('os.putenv','os.unsetenv') else ''
        if k not in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','NUMEXPR_NUM_THREADS','OPENBLAS_MAIN_FREE','GOTOBLAS_MAIN_FREE'):k='other'
        seen.append([event if event in g['BLOCK'] else 'family',k])
        raise PermissionError('blocked')
sys.addaudithook(audit)
for label,src in %r:
    seen.clear()
    try:
        exec(compile(src,label,'exec'),{})
        status='ok'
    except BaseException as e:status=type(e).__name__
    print(json.dumps([label,status,seen[:1]]),flush=True)
"""%(guard,[('original-thread-line','import os\n'+'\n'.join(code[7:9])),('numpy','import numpy'),('psutil','import psutil'),('scipy-optimize','from scipy.optimize import minimize')])
    for host in ('linux','windows'):
        if host=='linux':
            command=['wsl.exe','--distribution','Ubuntu-22.04','--cd','/','--exec','/usr/bin/env','-i',*[k+'='+v for k,v in settings.items()],'/usr/bin/python3','-IB','-X','utf8','-']
            env=None
        else:
            command=[sys.executable,'-IB','-X','utf8','-']
            env=dict(os.environ,**{k:v for k,v in settings.items() if k not in ('HOME','PATH','XDG_CACHE_HOME')})
        r=subprocess.run(command,env=env,input=probe.encode(),capture_output=True,timeout=45)
        print(host,'rc',r.returncode,'diagnostic stream',bool(r.stderr))
        if r.returncode:continue
        out=[json.loads(v) for v in r.stdout.splitlines()]
        assert out[0][1:]==['PermissionError',[['os.putenv','OPENBLAS_NUM_THREADS']]]
        for name,status,events in out:print(host,name,status,events)
    changed={'entry_h.py'}
    while True:
        new={k for k,(_,_,b) in a.items() if any(a[v][1].encode() in b for v in changed)}
        if new<=changed:break
        changed|=new
    print('software pins affected',len(changed),sorted(changed))
    for k in changed:
        print(k,'<-',sorted(v for v in changed if a[v][1].encode() in a[k][2]))
