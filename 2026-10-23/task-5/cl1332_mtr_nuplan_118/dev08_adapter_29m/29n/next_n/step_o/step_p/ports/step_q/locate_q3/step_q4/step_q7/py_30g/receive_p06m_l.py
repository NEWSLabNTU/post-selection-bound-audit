from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    from types import ModuleType
    from datetime import datetime
    msg=pair(H/'P06_MEASURE_30L.md','6ddc18f021f43038a6e8ab5d339c4d15a82189f1743d3fceea4acaa39d889075','5af3a0547ff583021d3b5256dc61a2798c1438c3dd598b6687fccea3ea604ab2')
    lines=msg.splitlines()
    command=lines[6]
    start='2026-12-30T14:30:00+08:00'
    until='2026-12-30T15:30:00+08:00'
    real='/home/thsxw/cl829_mtr_scoring/desk_f3_30k_01/ACCESS_LOG.md'
    realpin='c20ee9a14f96221b27ca12a7f757c89f196bd40ec4ee984d8fd701def8827b3a'
    eq('path string identity only',sha(real.encode()),realpin)
    ds={k:(path[3:].replace(chr(92),'/'),h) for k,role,path,h in (r.split(' | ') for r in lines if ' | sha | ' in r or ' | exec | ' in r)}
    eq('bound count',len(ds),35)
    eq('plan only',[r for r in lines if ' | plan | ' in r],['C7750 | plan | P06_JOIN_30J.P1-P3'])
    p={k:pin(T/path,h) for k,(path,h) in ds.items()}
    def mod(k):
        a=ModuleType(k)
        exec(compile(p[k],k,'exec',dont_inherit=True),vars(a))
        return a
    pack=mod('C9069')
    eq('exact command',command,pack.COMMAND)
    eq('exact original request',ds['C9207'],(pack.DEST,'40449877ecd723aa4df2bd2b4371f9ca44ea80aae9e38dc566dc40dc0d5dbb8c'))
    eq('all source pins independently named',all(tuple(t) in ds.values() for t in pack.SOURCES.values()),True)
    parts={k:p[next(r for r,v in ds.items() if v==tuple(t))] for k,t in pack.SOURCES.items()}
    eq('source count',len(parts),15)
    raw=p['C9207']
    rx=mod('C9208')
    terminal=json.loads(pin(Z/'issued_p06m_l.json','369d0445113a9976e3473d03e26615518d975a2f2a6a532ae7bb222ea8913f52'))
    eq('terminal command',terminal['cmd'],command)
    eq('wrapper return',terminal['exit_code'],0)
    d=T/'cl131_post_seed2_tools/phase_b/ssh_log/12902_10.4.42.241'
    files={}
    for name in ('request.txt','meta.json','stdout.txt','stderr.txt'):
        q=d/name
        eq('our wrapper '+name,q.is_file(),True)
        data=q.read_bytes()
        files[name]=data
        log('ORIGINAL',name,'SHA',sha(data),'lines',len(data.splitlines()),'bytes',len(data))
    m=json.loads(files['meta.json'])
    log('wrapper time',m['start'],m['end'],'expected',start,until)
    eq('SSH exit',m['rc'],0)
    eq('number',m['n'],12902)
    eq('original LF digest',m['request_sha256'],sha(raw))
    eq('request retained',files['request.txt']==raw.replace(b'\n',b'\r\n'),True)
    eq('stdout',sha(files['stdout.txt']),m['stdout_sha256'])
    eq('stderr',sha(files['stderr.txt']),m['stderr_sha256'])
    eq('empty stderr',len(files['stderr.txt']),0)
    eq('single frame',len(files['stdout.txt'].splitlines()),1)
    log('EXPECTED original receive_join_j.receive strict envelope, ordering, frame, runtime, volume and control metadata or reject. No alteration.')
    result=rx.receive(pack,parts,draft_pin=ds['C9042'][1],real=real,real_pin=realpin,
                      request_pin=ds['C9207'][1],command=command,files=files,
                      terminal=terminal,number=12902,start=start,until=until)
    eq('receiver origin',result['origin'],'P06_JOIN_30J/12902/'+m['stdout_sha256'])
    eq('authority',result['authorization'],False)
    eq('packets returned',sorted(result['packets']),['disks','log_meta','runtime_observed'])
    cfg=pack.config(parts)[0]
    eq('approved runtime exact',result['packets']['runtime_observed']['body']==cfg['runtime'],True)
    log('runtime module count',len(cfg['runtime']['modules']),'expected exact 06H set')
    c=result['control']
    for k in ('attempt_absent','writable','searchable'):eq(k,c[k],True)
    log('CONTROL mode',oct(c['mode']),'observed only, protection and exclusivity for independent review')
    lm=result['packets']['log_meta']['body']
    eq('metadata only',lm['real']==real and lm['regular'] and lm['writable'],True)
    a,b=result['interval_ns']
    timezone=datetime.fromisoformat(start).tzinfo
    log('FRAME ns',a,b,'Taipei',datetime.fromtimestamp(a/1e9,timezone).isoformat(),datetime.fromtimestamp(b/1e9,timezone).isoformat(),'expected within grant')
    for j,point in enumerate(result['packets']['disks']['body']['rounds'],1):
        for name,v in point['parents'].items():
            log('ROUND',j,point['at_ns'],name,'available_bytes',v['f_bavail']*v['f_frsize'],'write_sectors',v['write_sectors'],'observed only, no threshold decision')
    rendered=(json.dumps(result,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
    put(Z/'P06_JOIN_12902.json',rendered)
    log('SUMMARY original receiver accepted one authorized measurement only. No assignment, policy, independent approval/receipt, log read, trial or launch.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
