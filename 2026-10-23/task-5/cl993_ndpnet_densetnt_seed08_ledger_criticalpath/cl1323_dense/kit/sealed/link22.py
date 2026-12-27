"""Only the two CL1322 local B1 attempts. No retries, archive or transfer."""
import hashlib, json, sys, time, re
import ctypes,errno,json,os,pwd,socket,stat,subprocess
from pathlib import Path
PARENTS={'newslab-118-server':[('/home/thsxw','/dev/nvme0n1p2'),('/mnt/renegade/thsxw','/dev/nvme1n1p1')],
         'newslab-server-241':[('/home/thsxw/womd_recv_v1','/dev/sdb1')]}
def volume(p,device):
    dev,fs,opts=subprocess.check_output(['findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',p],text=True).split()
    path=Path(p)
    a=path.stat()
    mount=(path.resolve(strict=True)==path and stat.S_ISDIR(a.st_mode) and a.st_uid==os.getuid()
           and dev==device and fs=='ext4' and 'quota' not in opts and 'rw' in opts.split(',')
           and os.access(p,os.W_OK|os.X_OK) and a.st_dev==os.stat(dev).st_rdev)
    result=[]
    if mount:
        lib=ctypes.CDLL(None,use_errno=True)
        for kind,who in enumerate((os.getuid(),os.getgid())):
            ctypes.set_errno(0)
            rc=lib.quotactl((0x800007<<8)|kind,dev.encode(),who,ctypes.create_string_buffer(256))
            result.append([rc,errno.errorcode.get(ctypes.get_errno()) if rc else 'active'])
    v=os.statvfs(p)
    expected=[[-1,'ESRCH'],[-1,'ESRCH']]
    return dict(path=p,device=dev,fs=fs,options=opts,mount=mount,observed=result,expected=expected,
                site_criterion=mount and result==expected,available=v.f_bavail*v.f_frsize,
                free_inodes=v.f_favail,block=v.f_frsize)

from plan07 import propose, CARDS, WAVE, PREFIX_SHA, need, sha, WIDTH
from cl1306_keyan10.dense import storage as st, b12 as m
from boot import private, encode, checked, B1, VOL, HOME, PY, put
from pathlib import Path
OWNER='59f44d8f23029c5a1b7e4dc876127e7541fbab480593bdd1fedf51b8371403cf'
REQUEST='62ffa66cb62323a4c1b61ae774c1c41bf997ae8ff26a8852a59a8376979a9deb'
CLAIMS='88f652e52d0393dc0a74cf3aceb6efc727609b7446b69ef1db1e3c4870617a2f'
OLD='0ff830ded961471952a148495457f842ded9479114652290241253afd2f2df03'
FIRST='be8b3c41f5d3afe5e15c58459fd44eb870af7d93223271688ab766a8439f6c40'
RES='499e87257d232886a342b88a1233a7d639c3a1781148d60ee62ae6a28c5f135d'
BIND='02c6306ffc41c221728e22bf7eb81eaabcbe23df3d5135d6d2cca2b3f0866593'
EXITS=['caa96ecd1b2a6a2f8cbd68dc2fea3f3ce84a258712eb9471d12f01d779876e56',
       '101608018d332c77769d3d1fc4727b4a7b4b5592acc007e9e79deda3edfd40c9']
B2BUILD={20261007:'f4b34e5caadeddbb6c8a7d093cc36bca2c13df01e9ab4a09f5cd0b8ad70eb5de',
         20261008:'b25676453264236af4e97c01add368e068bea73404ef29d6f3653271b0d9de9f'}
B2END='5e62cbdbcfe8ee3000b8387c26db15dde692d5056563fa1dfd6b0c2bd394b3a1'
A=B1[0]/'all'
def ident(s):
    need(s in B2BUILD)
    return 'DT-B1-CL1322-%02d-a01'%(s%100)
def pin(v):
    need(type(v)==str and re.fullmatch('[0-9a-f]{64}',v) and len(set(v))>1)
    return v
def raw(p,h=None):
    a=p.lstat()
    need(p.resolve(strict=True)==p and a.st_uid==os.getuid() and stat.S_ISREG(a.st_mode) and a.st_nlink==1)
    b=p.read_bytes()
    need((h is None or sha(b)==pin(h)) and os.path.samestat(a,p.lstat()))
    return b
def doc(p,h=None):return json.loads(raw(p,h))
def cmd(args):return sha(b''.join(os.fsencode(x)+b'\0' for x in args))
def predecessor():
    start=doc(A/'start',FIRST)
    th=pin(start['ticket'])
    t=doc(B1[0]/(th+'.json'),th)
    reg=HOME/'.dot_issue_DT-B1-CL1307-a01'
    x=doc(reg/'reservation.json',RES);y=doc(reg/'binding.json',BIND)
    need(x['id']==y['id']==t['id']=='DT-B1-CL1307-a01' and y['registry']==t['registry']==RES)
    need(t['manifest']==y['manifest']==start['manifest']==OLD and y['ticket']==th)
    need(start['roots']==t['roots']==y['roots']==list(map(private,B1)))
    need(t['wave']==start['seeds']==list(WAVE) and t['released'] is True and t['training_done'] is True)
    argv=['/bin/bash',str(B1[0]/'package/issue.sh'),'B1','initial',OLD,th]
    need(y['argv']==argv and y['cmdsha']==cmd(argv) and y['deadline']==t['deadline'])
    need(raw(B1[0]/'issue-initial/rc')==b'1\n')
    need(not any(os.path.lexists(A/k) for k in ('complete','YIELD','20261007.2','20261008.0','20261008.1','20261008.2')))
    raw(A/'STOP',EXITS[1])
    return t,start

def phase(p,sp,s,t,kind,calls):
    v=doc(p/kind)
    need(v['phase']==kind and v['pid']==sp['pid'] and v['uuid']==sp['card'] and v['calls']==calls)
    need(v['precision']==[1,'highest',False,False,False,*t['determinism'],False,'torch.float32'])
    need(sha(encode(v['build']))==B2BUILD[s] and v['build']['weight']==m.WEIGHTS[s])
    need(v['origins']['utils_cython'][0] in v['loaded'])
    return v
def failed(t,start):
    proofs=[]
    for j in range(2):
        p=A/('20261007.%d'%j)
        sp=doc(p/'spawn');x=doc(p/'exit',EXITS[j])
        need(sp==doc(p/'entered')['meta'] and sp['pid']==x['pid'] and sp['parent']==start['pid'])
        need(sp['ticket']==start['ticket'] and sp['manifest']==OLD and sp['card']==CARDS[j])
        need(x['rc']==1 and x['result'] is None and all(not os.path.lexists(p/k) for k in ('end','result')))
        args=[PY,'-I','-B','-X','pycache_prefix='+str(p/'unused'),str(B1[0]/'package/boot.py'),'B1',OLD,start['ticket'],'20261007',str(j)]
        need(sp['cmd']==cmd(args))
        actual=phase(p,sp,20261007,t,'actual',0)
        proofs.append([sha(encode(sp)),sha(encode(actual)),EXITS[j],PREFIX_SHA[j]])
    return proofs
def signature(p,n):
    a=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(a.st_mode) and a.st_uid==os.getuid() and
         stat.S_IMODE(a.st_mode)==0o600 and a.st_nlink==1 and a.st_size==n)
    return [a.st_dev,a.st_ino,a.st_size,a.st_mtime_ns,a.st_ctime_ns]
def historic(plan):
    t,start=predecessor()
    old,used=st.placement(plan,[st.Budget(**v) for v in t['budgets']],WAVE)
    need(list(used)==t['used'] and st.digest((WAVE,old))==t['assignment'])
    todo,route=propose(old,[raw(A/('20261007.%d/windows'%j),PREFIX_SHA[j]) for j in range(2)])
    states=[];seen=set()
    for source,(i,k,n,c,d),h in route:
        if source!='a01':continue
        z=signature(B1[d]/st.name(20261007,i),n*WIDTH)
        need(z[0]==t['roots'][d][0] and tuple(z[:2]) not in seen)
        seen.add(tuple(z[:2]));states.append([i,z])
    orphan=signature(B1[1]/st.name(20261007,3151),7756315)
    need(len(seen)==3049 and tuple(orphan[:2]) not in seen)
    return route,dict(ticket=start['ticket'],registry=RES,binding=BIND,start=FIRST,assignment=t['assignment'],
                      roots=t['roots'],files=st.digest(states),orphan=orphan,lanes=failed(t,start))

def available():
    a=[volume(*pair) for pair in PARENTS['newslab-118-server']]
    need(all(q['site_criterion'] and q['block']==4096 for q in a))
    return a
def checkfree(t,initial):
    for d,q in enumerate(available()):
        need(q['free_inodes']>t['inode_floor'][d]+(5858 if initial else 0))
        if d==0 and not t['split']:
            need(q['available']>0)
            continue
        budget=t['budgets'][d]
        need(d==1 and not t['split'] and t['storage']=='full60')
        minimum=t['floor'][1]+(6100000000+t['limits']['temporary'] if initial else 0)
        need(min(q['available'],t['quota'][d])>=minimum)
def layout(t,plan):
    s=t['seed']
    if s==20261007:
        route,hist=historic(plan)
        need(not t['split'])
    else:
        need(s==20261008)
        hist=t['previous']
        if t['split']:
            entries,_=st.placement(plan,[st.Budget(**v) for v in t['budgets']],(s,))
        else:
            entries=[(i,k,n,c,1) for i,_,k,n,c in plan]
        route=tuple(('new',e,None) for e in entries)
    entries=tuple(v[1] for v in route)
    used=[0,0]
    for role,(i,k,n,c,d),h in route:
        if role=='new':
            need(t['split'] or d==1)
            used[d]+=4096*((n*WIDTH+4095)//4096)
    if s==20261007:need(used==[0,8896417792])
    else:need(sum(used)==19296333824)
    return route,dict(used=used,assignment=st.digest(((s,),entries)),history=hist,route=st.digest(route))
def configure(control,plan):
    import batch08
    boundaries,h=batch08.ranges(plan)
    need([list(r) for r in boundaries]==control.ticket['ranges'] and h==control.ticket['ranges_sha'])
    route,spec=layout(control.ticket,plan)
    need(control.ticket['entries']==[list(e) for _,e,_ in route])
    need(all(control.ticket[k]==v for k,v in spec.items()))
    control.routes=route
    control.keep={e[0] for typ,e,_ in route if typ=='a01'}
    return tuple(e for _,e,_ in route),tuple(spec['used'])
def issued_roots(s,split):
    return (HOME/ident(s) if split else B1[0],VOL/ident(s))
