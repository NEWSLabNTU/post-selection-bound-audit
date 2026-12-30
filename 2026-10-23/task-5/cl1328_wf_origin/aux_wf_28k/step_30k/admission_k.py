"""No private command-line parameters or grant creation. Use in authenticated original process."""
import os,time,json,stat,zipfile,io,sys
import holder_k as h
from holder_k import wf,ROLES,HOME,ONCE,BATCH,PIPE,need,pin,sha,encode,RELEASE,SCOPE_K,ANSWER_K

def cold(bundle,independent_pin):
    """Only for an authorized first installation. No evidence file opened."""
    try:
        h.host()
        need(type(bundle) is bytes and pin(independent_pin) and sha(bundle)==independent_pin)
        with zipfile.ZipFile(io.BytesIO(bundle)) as z:
            pyz=z.read('cold/w06.pyz')
            shell=z.read('cold/seed_h.sh')
        need(sha(pyz)==wf.PROGRAM and sha(shell)==h.SHELL)
        need(HOME.parent.resolve(strict=True)==HOME.parent and HOME.parent.stat().st_uid==h.UID
             and not HOME.parent.stat().st_mode&0o022)
        os.mkdir(HOME,0o700)
        h._dir(HOME)
        for k in ('keeper','orders','once'):os.mkdir(HOME/k,0o700)
        before=h.roots()
        for k,v in (('w06.pyz',pyz),('seed_h.sh',shell),('batch_k.pyz',bundle)):h._put(HOME,k,v)
        h._binary(HOME/'batch_k.pyz',independent_pin)
        need(h.software()==pyz and h.roots()==before)
        return 'CODE_READY'
    except BaseException:return 'HOLD'

def sources(*,leader,deadline,batch_pin,unavailable_pin,verified_disposition):
    # External independent verification must cover the absence of both lawful alternatives.
    need(verified_disposition=='NO_USABLE_INDEPENDENT_SOURCE')
    v=dict(leader=leader,deadline=deadline,batch=batch_pin,unavailable=unavailable_pin,
           scope=SCOPE_K,answer=ANSWER_K,release=RELEASE)
    from contract_h import binding
    binding(v)
    return v

def candidate(role,*,evidence,checks,gates,seals,mode,first):
    h.host()
    need(role in ROLES and evidence['release']==RELEASE)
    h.roots()
    h.available(role)
    return wf.keeper_candidate(role,program_bytes=h.software(),checks=checks,gates=gates,
                     sources=evidence,seals=seals,mode=mode,first=first)

def verify(role,kb,ob,approved):
    need(role in ROLES and type(kb) is type(ob) is bytes and pin(approved) and sha(ob)==approved)
    a=json.loads(kb)
    o=json.loads(ob)
    need(a['sources']['release']==RELEASE)
    expected,kh=wf.keeper_candidate(role,program_bytes=h.software(),checks=a['checks'],gates=a['gates'],
                 seals=a['seals'],sources=a['sources'],mode=a['mode'],first=a['first'])
    need(expected==kb)
    flags={k:o[k] for k in 'once exclusive original unused unrevoked offline downstream_release'.split()}
    need(wf.order_candidate(role,custody=kh,start=o['start'],until=o['until'],controls=flags)==(ob,approved))
    need(o['start']<=time.time_ns()<o['until']<=a['sources']['deadline'])
    return a['sources'],o['until']

def registered(role):
    need(role in ROLES)
    h.available(role)
    def get(folder,suffix):
        return h._marker(HOME/folder/(role+suffix),True)
    raw=get('orders','.approved')
    need(type(raw) is bytes and len(raw)==65 and raw[-1:]==b'\n')
    order_pin=raw[:-1].decode('ascii')
    src,until=verify(role,get('keeper','.json'),get('orders','.json'),order_pin)
    return order_pin,src,until

def pipe_token(s):
    need(stat.S_ISFIFO(s.st_mode) and s.st_uid==h.UID and s.st_nlink==1 and stat.S_IMODE(s.st_mode)==0o600)
    return s.st_dev,s.st_ino

def stage(role,*,keeper_bytes,order_bytes,approved_sha256,software_pin):
    """Publish one approved role once. A follower sends only its role byte on the owner's private FIFO."""
    fd=None
    try:
        h.host()
        need(role in ROLES)
        before=h.roots()
        h._binary(HOME/'batch_k.pyz',software_pin)
        h.available(role)
        src,until=verify(role,keeper_bytes,order_bytes,approved_sha256)
        leading=role==src['leader']
        if leading:
            h.absent(BATCH)
            h.absent(ONCE/'W06-K.outer')
            h.absent(HOME/'orders'/'leader')
        else:
            h._dir(BATCH)
            ready=h._admin(BATCH/'ready.json')
            need(ready['binding']==sha(encode(src)) and ready['software']==software_pin
                 and ready['downstream_release'] is False)
            fd=os.open(PIPE,os.O_CLOEXEC|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_WRONLY)
            need(pipe_token(os.fstat(fd))==pipe_token(PIPE.lstat())==tuple(ready['pipe']))
        for folder,suffix in (('keeper','.json'),('orders','.json'),('orders','.approved')):
            h.absent(HOME/folder/(role+suffix))
        need(h.roots()==before and time.time_ns()<until)
        h._put(HOME/'keeper',role+'.json',keeper_bytes)
        h._put(HOME/'orders',role+'.json',order_bytes)
        h._put(HOME/'orders',role+'.approved',approved_sha256.encode('ascii')+b'\n')
        need(before==h.roots() and time.time_ns()<until)
        if leading:
            h._put(HOME/'orders','leader',encode(dict(role=role,approval=approved_sha256,software=software_pin)))
            return 'CONTROL_READY'
        need(os.write(fd,role[-1:].encode('ascii'))==1)
        return 'NOTIFIED_ONLY'
    except BaseException:return 'HOLD'
    finally:
        if fd is not None:os.close(fd)
