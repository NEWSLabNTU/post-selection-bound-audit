"""One foreground visit. Only this supervisor has the store. No network or file writer."""
import subprocess
def stamp():
    return time.time_ns()
def send(kind,code,value,prior):
    body=wire(dict(version=1,kind=kind,contract=CONTRACT,release=A.RELEASE,previous=prior,
                   process=code,payload=value))
    data=b'SC27 %d %s\n'%(len(body),digest(body).encode())+body+b'\n'
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()
    return digest(data)

CHILD="""import sys,json,os,time
try:
    code,phase,job=json.loads(sys.stdin.buffer.read())
    frame={}
    exec(compile(code,'<checked-stage>','exec'),frame)
    out=frame[phase](job)
    sys.stdout.buffer.write(json.dumps(out,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii'))
    sys.stdout.buffer.flush()
except BaseException as e:
    key=str(e) if type(e) is ValueError else ''
    if key not in ('source-CG','closed','W2-columns','W2-bits','same-route-W2','H-identity','donor-required','gate-order','rolled-back'):key='stage-error'
    sys.stderr.buffer.write(key.encode('ascii'))
    sys.exit(73)
"""
def worker(kind,job):
    code=PROGRAMS[kind]
    b=wire([code,kind,job])
    before=stamp()
    p=subprocess.Popen([sys.executable,'-IB','-c',CHILD],stdin=subprocess.PIPE,
                       stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    out,err=p.communicate(b)
    rc=p.wait()
    proof=dict(pid=p.pid,started=before,ended=stamp(),rc=rc,program=digest(code.encode()),
               input=digest(b),output=digest(out),stderr=digest(err))
    if rc or err:
        return proof,None,None
    result,reuse=js(out)
    require(wire([result,reuse])==out and type(result) is dict,'worker-output')
    return proof,result,reuse

def visit(store,policy):
    previous='0'*64
    phase='front'
    try:
        job,stats=collect(store,policy)
        require(len(store.reads)==25,'first-reads')
        phase='first'
        proof,result,reuse=worker('first',job)
        if result is None:
            send('first-failed',proof,None,previous)
            return 81
        require(result['verified_W2_cells']==12 and result['same_route_W2'] is True
                and result['n']==policy['n'] and reuse['cg']['point']==result['point']
                and reuse['cg']['ordinary95']==result['ordinary95'],'first-verdict')
        store.same()
        previous=send('first',proof,dict(row=result,files=list(store.reads.items()),
                      index=job['index'],order=job['order'],reference=policy['ref'],
                      main=policy['main'],holds=policy['listing'],statistics=stats),previous)
        phase='tail'
        # This is the only extra member, and is inaccessible until first commit.
        last=store.read(STATS)
        require(digest(last)==stats and len(store.reads)==26,'summary')
        job.update(stats=packed(last),reuse=reuse)
        for r in job['items']:del r['F_product']
        proof,result,unused=worker('tail',job)
        if result is None:
            send('tail-failed',proof,None,previous)
            return 82
        require(unused is None,'tail-output')
        store.same()
        send('tail',proof,dict(tables=result,extra=[STATS,stats]),previous)
        return 0
    except BaseException:
        send(phase+'-aborted',None,None,previous)
        return 83

def station():
    import pwd,platform,resource
    require(os.uname().nodename=='newslab-server-241' and os.getuid()==os.geteuid()==1000090
            and pwd.getpwuid(1000090).pw_name=='thsxw' and not os.getenv('CUDA_VISIBLE_DEVICES'),'identity')
    require(sys.flags.isolated and sys.dont_write_bytecode and sys.executable==INTERPRETER
            and platform.python_version()=='3.10.22','runtime')
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    # This code is loaded only under the separate approved resource check.
    import numpy
    require(numpy.__version__=='2.2.6','numpy')
    return visit(Disk(),official())
