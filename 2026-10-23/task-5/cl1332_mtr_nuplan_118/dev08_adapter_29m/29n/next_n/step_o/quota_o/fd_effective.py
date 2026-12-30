"""P12 29O. Optional read-only binding for the original collect() volume callback.
Local candidate only. No CLI, account lookup, allocation, process or site call.
An independently verified accountable source must certify every applicable cap,
or one floor already guaranteed across all of them for the specified outputs.
"""
import os
import stat

HOME='/home/thsxw'
HOST='newslab-server-241'
UID=1000090
CAPS=('user','group','project','policy')
CELLS=('NDPNet','DenseTNT')
PARTS=('installation','worker','supervision','retention','temporary')


def need(ok,message):
    if not ok:
        raise ValueError(message)


def natural(x):
    return type(x) is int and x>=0


def pin(t):
    return type(t) is str and len(t)==64 and t!='0'*64 and set(t)<=set('0123456789abcdef')


def same_fd(collect,read,affinity,limits,clock,who,read_bound,*,io=os):
    """Supply the original collect and callbacks in ONE separately approved invocation.
    read_bound is a trusted account-only adapter (fd, phase)->attested reference.
    It may be absent. Do not perform a fallback query when the source is missing.
    The fd stays owned by this function. References are opaque, not authority.
    """
    need(who()[0]==UID and io.geteuid()==io.getuid()==UID,'principal')
    fd=io.open(HOME,io.O_RDONLY|io.O_CLOEXEC|io.O_DIRECTORY|io.O_NOFOLLOW)
    refs=[]
    try:
        def volume():
            need(len(refs)<2,'phase')
            st=io.fstat(fd)
            need(stat.S_ISDIR(st.st_mode) and st.st_uid==UID,'directory')
            def check():
                now=io.stat(HOME,follow_symlinks=False)
                need(io.path.samestat(st,now) and io.path.samestat(st,io.fstat(fd))
                     and stat.S_ISDIR(now.st_mode) and now.st_uid==UID,'identity')
            check()
            fs=io.fstatvfs(fd)
            need(not fs.f_flag & io.ST_RDONLY,'readonly')
            ref=read_bound(fd,len(refs)) if read_bound is not None else None
            need(ref is None or pin(ref),'reference')
            check()
            refs.append(ref)
            return (st.st_dev,st.st_ino,fs.f_frsize,fs.f_bavail,fs.f_favail,fs.f_blocks,fs.f_files)
        d=collect(read,affinity,limits,clock,who,volume)
        need(len(refs)==2,'phase')
        return d,tuple(refs)
    finally:
        io.close(fd)


def charge(cell,parts):
    """Each row is (peak charged bytes, same reflected now, peak nodes, reflected now).
    Inputs are simultaneous, non-overlapping physical upper bounds in the approved domain,
    including blocks, directories, failure retention and temporary overlaps.
    """
    need(cell in CELLS and type(parts) is dict and set(parts)==set(PARTS),'parts')
    size=nodes=0
    for name in PARTS:
        row=parts[name]
        need(type(row) in (list,tuple) and len(row)==4 and all(natural(n) for n in row),'quantity')
        peak,paid,count,present=row
        need(peak>=paid and count>=present,'accounting')
        if name=='worker' and cell=='NDPNet':
            need(peak==paid and count==present,'ndp worker')
        if name=='supervision':
            need(peak>paid and count>present,'supervision')
        size+=peak-paid
        nodes+=count-present
    if cell=='DenseTNT':
        size,nodes=max(size,1048576),max(nodes,8)
    return size,nodes


def quota(d,proof,outputs,now_ns,*,refs=None):
    """Projection for resource_o.project. Authentication, issuer authority, exact raw
    binding, allocation lock and evidence of stability are external responsibilities.
    A direct floor covers all four classes even when details cannot be disclosed.
    Both routes return GROSS lower bounds before the original pending debits.
    """
    h=d['home']
    token=(UID,HOME,h['device'],h['inode'])
    end=d['sample']['end_ns']
    need(proof is not None,'missing')
    need(set(proof)==set('host home placement outputs sampled_ns expires_ns evidence coverage basis mode values refs'.split()),
         'form')
    need(d['uid']==UID and h['root']==HOME and d['host']==proof['host']==HOST
         and tuple(proof['home'])==token and pin(outputs) and outputs==proof['outputs']
         and d['placement']==proof['placement'] and pin(d['placement']),'scope')
    need(natural(now_ns) and natural(end) and end>0 and natural(proof['sampled_ns'])
         and natural(proof['expires_ns']) and proof['sampled_ns']==end<=now_ns<proof['expires_ns'],'generation')
    need(pin(proof['evidence']) and proof['basis']=='before-pending'
         and tuple(proof['coverage'])==CAPS,'coverage')
    if refs is None:
        need(proof['refs'] is None,'external')
    else:
        need(type(refs) is tuple and len(refs)==2 and all(pin(r) for r in refs)
             and list(refs)==proof['refs'],'endpoints')
    free=h['free_bytes'],h['free_inodes']
    need(all(natural(v) for v in free),'free')
    values=proof['values']
    if proof['mode']=='assured':
        # Independently guaranteed joint bytes AND nodes for precisely these outputs.
        need(type(values) in (list,tuple) and len(values)==2 and all(natural(v) for v in values),'floor')
        effective=[min(v,f) for v,f in zip(values,free)]
    else:
        need(proof['mode']=='components' and type(values) is dict and set(values)==set(CAPS),'components')
        effective=list(free)
        for key in CAPS:
            pair=values[key]
            need(type(pair) in (list,tuple) and len(pair)==2,'component')
            for i,v in enumerate(pair):
                # A certified absence of a tighter restriction is not an unknown value.
                if v=='verified-no-tighter':continue
                need(natural(v),'unverified '+key)
                effective[i]=min(effective[i],v)
    return dict(evidence=proof['evidence'],home=token,placement=d['placement'],sampled_ns=end,
                coverage='all-applicable',bytes=('remaining',effective[0]),inodes=('remaining',effective[1]))


def attach(d,control,proof,outputs,now_ns,*,refs=None):
    """Non-mutating adapter. The original project() debits only prior commitments.
    Pass charge() for each new need to U.request. No second allocation here.
    """
    q=quota(d,proof,outputs,now_ns,refs=refs)
    need(control.get('quota') is None,'existing quota')
    need(natural(control['expires_ns']) and now_ns<control['expires_ns'],'expired control')
    return dict(control,quota=q,expires_ns=min(control['expires_ns'],proof['expires_ns']))
