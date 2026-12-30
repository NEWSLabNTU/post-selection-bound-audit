"""Original holder's single checks. No search, site transport, scientific-file reads or polling."""
from .holder_j import (H,s3,host,roots,code,unused,ROLES,need,pin,sha,checked,request_h)
import os,stat,re,json,time

def first(route,role):
    """In the same authorized admission only. Filesystem readiness cannot attest authority."""
    try:
        host()
        snapshot=roots()
        code(route)
        unused(role)
        need(roots()==snapshot)
        return 'INSTALL_AND_NAMESPACE_OK'
    except BaseException:return 'HOLD'

def s3_stage(role,*,keeper_bytes,order_bytes,approved_sha256):
    """One identical original checker for 06. The remaining roles have independent orders and locks."""
    try:
        host()
        if role=='06':
            return s3.stage06(keeper_bytes=keeper_bytes,order_bytes=order_bytes,approved_sha256=approved_sha256)
        need(role in ('07','08'))
        snapshot=roots()
        unused(role)
        blobs=code('S3')
        request_h.request_candidate(role,order_bytes=order_bytes,approved_sha256=approved_sha256,
                                    launcher_bytes=blobs['launch_h.sh'])
        order=json.loads(order_bytes)
        v=json.loads(checked(keeper_bytes,order['custody']))
        expected,_=s3.order_h.keeper_candidate(role,program_bytes=blobs['w06.pyz'],checks=v['checks'],
                            gates=v['gates'],sources=v['sources'],seals=v['seals'],mode=v['mode'],first=v['first'])
        need(expected==keeper_bytes and snapshot==roots() and order['start']<=time.time_ns()<order['until'])
        s3._put(H/'keeper',role+'.json',keeper_bytes)
        s3._put(H/'orders',role+'.json',order_bytes)
        need(snapshot==roots() and order['start']<=time.time_ns()<order['until'])
        s3._put(H/'orders',role+'.approved',approved_sha256.encode('ascii')+b'\n')
        need(snapshot==roots())
        return 'CONTROL_READY'
    except BaseException:return 'HOLD'

def disposition(role,h,outer,claim,before,hold,done):
    """No inference of an unused issue from absence. EXIT binds the worker to its verified commit."""
    need(role in ROLES and pin(h) and not hold)
    if outer is None:
        need(claim is done is None and not before)
        return 'UNCONFIRMED'
    m=re.fullmatch(rb'START '+role.encode()+rb' ([1-9][0-9]*)\n(?:OUTER '+role.encode()+rb' (0)\n)?',outer)
    need(m is not None)
    closed=m[2] is not None
    if claim is None:
        need(not closed and not before and done is None)
        return 'START_ONLY'
    need(claim['role']==role and claim['order']==h and claim['downstream_release'] is False)
    need(type(claim['pid']) is int and claim['pid']>0 and type(claim['born']) is str and claim['born'].isdigit())
    if done is None:
        need(not closed)
        return 'PRETARGET_RECORDED' if before else 'CLAIM_RECORDED'
    need(before and done['role']==role and done['order']==h and done['downstream_release'] is False)
    need(type(done['rc']) is type(done['wait']) is int and done['rc']==done['wait']==0)
    need(type(done['child']) is int and done['child']>0 and done['child']!=claim['pid'] and pin(done['commit']))
    need(type(claim['start_ns']) is type(done['time_ns']) is int and 0<claim['start_ns']<=done['time_ns'])
    return 'EXIT_CHAIN_OK' if closed else 'WAITED_ONLY'

def _tag(s):
    return s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns

def _marker(p,read=False):
    try:s=p.lstat()
    except FileNotFoundError:return None if read else False
    need(stat.S_ISREG(s.st_mode) and s.st_uid==s3.UID and s.st_nlink==1 and not s.st_mode&0o077)
    if not read:return True
    need(0<s.st_size<=4096 and p.resolve(strict=True)==p)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_CLOEXEC|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        need(_tag(os.fstat(f.fileno()))==_tag(s))
        b=f.read(4097)
        need(len(b)==s.st_size and _tag(os.fstat(f.fileno()))==_tag(s)==_tag(p.lstat()))
    return b

def _admin(p):
    b=_marker(p,True)
    if b is None:return None
    d=json.loads(b)
    need(type(d) is dict and (json.dumps(d,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n').encode()==b)
    return d

def once_after_submission(role,approved_sha256):
    """Caller holds sole administrative check authority. Never opens commit, gates, targets or grids."""
    try:
        host()
        need(role in ROLES and pin(approved_sha256))
        r=roots()
        need(_marker(H/'orders'/(role+'.approved'),True)==approved_sha256.encode('ascii')+b'\n')
        job=H/'once'/('W06-'+role)
        outer=_marker(H/'once'/('W06-'+role+'.outer'),True)
        try:job.lstat()
        except FileNotFoundError:
            need(r==roots())
            return disposition(role,approved_sha256,outer,None,False,False,None)
        tag=s3._dir(job)
        claim=_admin(job/'claim.json')
        before=_marker(job/'before_target.json')
        done=_admin(job/'EXIT.json')
        hold=_marker(job/'HOLD.json')
        need(r==roots() and tag==s3._dir(job))
        return disposition(role,approved_sha256,outer,claim,before,hold,done)
    except BaseException:return 'HOLD'
