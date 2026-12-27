"""Offline candidate, no CLI. Site supplies an independently approved namespace and lease."""
import fcntl, json, os, socket, subprocess, time
from pathlib import Path
from cpu_origin import create,pack,sha,syncdir
from launch_cpu import ROOT,RUN,HOST,UID,local,digest,hashed,require
from original import original
import descriptor_bridge as bridge

def marker(root,name):
    p=root/(name+'.json')
    local(p,0o600)
    b=p.read_bytes()
    return json.loads(b),sha(b)

def accepted_origin(package,release,pid):
    require(ROOT.name=='mt_cl1308_a02' and RUN=='MT-CL1308-a02')
    require(not any(os.path.lexists(ROOT/n) for n in ('PRECHECK.json','HOLD.json')))
    a,x=marker(ROOT,'START')
    e,y=marker(ROOT,'EXIT')
    c,z=marker(ROOT,'CLOSED')
    p,_=marker(ROOT,'PARENT')
    require(p['pid']==pid and p['exit']==0 and p['phase']=='done')
    require(a['package']==p['package']==c['package']==package and a['release']==p['release']==release)
    require(a['run']==c['run']==RUN and a['host']==HOST and a['role']=='origin')
    require(e['start']==x and e['handoff']=='bound' and e['exit']==c['exit']==0 and c['exit_sha256']==y)
    require(p['begin']<=a['time_ns']<=e['time_ns']<=p['end'])
    require([c[k] for k in ('inputs','roots','converted','members','excluded')]==[407,100,48379,486484,507])
    require(digest(c['roster']) and digest(c['projection']) and 0<c['ego']<=48379)
    require(x==bridge.START and package==bridge.PACKAGE and release==bridge.RELEASE)
    return a,c,z

def spawn(cmd,src=subprocess.DEVNULL,dst=subprocess.DEVNULL):
    require(cmd[0]=='/usr/bin/bwrap')
    return subprocess.Popen(cmd,cwd='/',env={'PATH':'/usr/bin'},stdin=src,stdout=dst,
                            stderr=subprocess.DEVNULL,close_fds=True)

def connected(history,predict):
    # Two fresh namespaces. Parent retains no data reader after model launch.
    r,w=os.pipe()
    broker=model=None
    try:
        model=spawn(predict,src=r)
        os.close(r)
        r=None
        broker=spawn(history,dst=w)
        rc=broker.wait()
        if rc==0:
            try:os.write(w,b'\x01')
            except BrokenPipeError:pass
    finally:
        if r is not None:os.close(r)
        os.close(w)
        if model is not None:model.wait()
        if broker is not None:broker.wait()
    return [broker.returncode,model.returncode]

def run_one(site,seed,role):
    """One connected prediction or a separately released CPU pair. No internal retry."""
    require(socket.gethostname()==HOST and os.geteuid()==os.getuid()==UID)
    require(seed in (20261006,20261007,20261008) and role in ('predict','pair'))
    local(ROOT,0o700,True)
    os.umask(0o077)
    fd=os.open(ROOT,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        start,origin,z=accepted_origin(*site.origin_pins())
        d=ROOT/(str(seed)+'_'+role)
        require(not os.path.lexists(d))
        pin=site.bound_configuration(seed)
        require(int(pin['seed'])==seed and int(pin['epoch'])==40)
        # Existing authorized in-domain metadata only. No acquisition or fallback.
        state=site.existing_metadata_snapshot(bridge.START)
        proofs=bridge.project(start,origin,z,site.bound_table_bytes(),state)
        del state
        req=dict(run=RUN,seed=seed,role=role,origin=z,roster=origin['roster'],ego=origin['ego'],
                 start=bridge.START,metadata=start['metadata'],h5_index=sha(pack(proofs)),
                 pin=sha(pack(pin)),source=sha(pack(original(pin))),cut_atol=0,value_atol=0)
        if role=='pair':
            prev=ROOT/(str(seed)+'_predict')
            require(not os.path.lexists(prev/'HOLD.json'))
            prior,u=marker(prev,'START')
            exits,v=marker(prev,'EXIT')
            receipt,h=marker(prev,'CLOSED')
            require(prior['request']==dict(req,role='predict'))
            require(exits['start']==u and exits['codes']==[0,0] and receipt['exit_sha256']==v)
            require(digest(receipt['artifact']))
            runtime,w=marker(prev,'RUNTIME')
            require(receipt['runtime_sha256']==w and runtime['grant']==prior['grant'])
            live,j=marker(prev/'runtime','live')
            require(j==runtime['live'] and live['grant']==prior['grant'] and live['request']==prior['request'])
            req.update(prediction_close=h,predictions=receipt['artifact'])
        grant=site.reviewed_grant(req)
        require(digest(grant))
        if not site.current():return 'queued'
        if role=='pair' and not site.pair_ready():return 'queued'
        if role=='predict' and not site.gpu0_released():return 'queued'
        require(site.verify_binding_capacity_and_isolation(req,grant) is True)
        reader='history' if role=='predict' else 'pair'
        commands=site.isolated_commands(req,d,grant,reader_only=(reader,proofs))
        require(set(commands)==({'history','predict'} if role=='predict' else {'pair'}))
        # A CPU pair has no card lease. A queued GPU job creates no stage directory.
        with site.resources(req) as resources:
            if role=='predict' and not (resources.gpu0_released() is True
                      and resources.hp07_and_wfo_clear() is True and resources.lease_current() is True):
                return 'queued'
            if not site.grant_current(req,grant):return 'queued'
            d.mkdir(mode=0o700)
            syncdir(ROOT)
            try:
                token=create(d/'START.json',pack(dict(request=req,grant=grant,time_ns=time.time_ns(),admission=site.admission)))
                out=d/'out'
                out.mkdir(mode=0o700)
                syncdir(d)
                site.commit_tickets(req,d,grant,token)
                if role=='predict':
                    codes=connected(commands['history'],commands['predict'])
                else:
                    codes=[spawn(commands['pair']).wait()]
                v=create(d/'EXIT.json',pack(dict(start=token,codes=codes,time_ns=time.time_ns())))
                require(all(c==0 for c in codes))
                runtime_proof={}
                if role=='predict':
                    require(resources.lease_current() is True)
                    runtime_proof['runtime_sha256']=site.verify_runtime(req,d,grant)
                result,_=marker(out,'candidate')
                require(result['request']==req and result['grant']==grant)
                names={'predictions.private'} if role=='predict' else {'residuals.private','fit.private'}
                require(set(result['files'])==names and {p.name for p in out.iterdir()}==names|{'candidate.json'})
                for n in names:
                    local(out/n,0o600)
                    require(hashed(out/n)==result['files'][n])
                artifact=result['files']['predictions.private'] if role=='predict' else sha(pack(result['files']))
                return create(d/'CLOSED.json',pack(dict(exit_sha256=v,artifact=artifact,**runtime_proof)))
            except BaseException:
                create(d/'HOLD.json',pack(dict(seed=seed,role=role,time_ns=time.time_ns())))
                raise
    finally:os.close(fd)
