"""Additional software boundary. No runtime authority, deployment or business CLI.

The software owner alone calls read_addition. Host files come from the pinned
host_q2.read_image, not a worker path. Authenticated roots, images and the
attestation callback must originate outside the consumer. For a spawned child,
run bootstrap in the trusted __mp_main__ before resolving any process target.
"""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import sys
import types

HOST_INDEX='47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542'
SUP_INDEX='09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f'
HOST_LIVE='590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d'
SUP_LIVE='b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632'
LIVE='live_q2.py'
PEER='cl812_live_q2'
EXTRA=('local29p.py','bounded_q.py','linux_q.py',LIVE)


def need(cond,reason):
    if not cond:
        raise RuntimeError(reason)


def digest(b):
    return hashlib.sha256(b).hexdigest()


def roots(approved,actual):
    """Two independently supplied absolute local origins, never inferred from imports."""
    need(type(approved) is tuple and len(approved)==2 and actual==approved,'root binding')
    for name in approved:
        need(type(name) is str and name.startswith('/') and not name.startswith('//')
             and chr(92) not in name and chr(0) not in name and '..' not in PurePosixPath(name).parts
             and str(PurePosixPath(name))==name and len(PurePosixPath(name).parts)>1,'absolute root')
    a,b=map(PurePosixPath,approved)
    need(a!=b and a not in b.parents and b not in a.parents,'separate roots')
    return a,b


def _read(fd,name):
    def identity(st):
        need(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and 0<st.st_size<1048576,'regular software')
        return (st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns)
    with os.fdopen(os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_NONBLOCK,
                           dir_fd=fd),'rb') as f:
        before=identity(os.fstat(f.fileno()))
        data=f.read(before[2]+1)
        need(len(data)==before[2] and before==identity(os.fstat(f.fileno()))==
             identity(os.stat(name,dir_fd=fd,follow_symlinks=False)),'readback')
    return data


def read_addition(*,approved,actual):
    """Only in the software owner's verified immutable tree. No business inputs."""
    a,b=roots(approved,actual)
    need(all(Path(p).resolve(strict=True)==Path(p) for p in (a,b)),'local ancestry')
    fd=os.open(b,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC)
    try:
        st=os.fstat(fd)
        need(not os.path.samestat(st,os.stat(a,follow_symlinks=False)),'same directory')
        manifest=_read(fd,'MODULES_Q2.sha256')
        need(digest(manifest)==SUP_INDEX,'supervisor manifest')
        pins=_pins(manifest)
        blobs={}
        for name in EXTRA:
            data=_read(fd,name)
            need(digest(data)==pins[name],'supervisor bytes')
            blobs[name]=data
        need(os.path.samestat(st,os.stat(b,follow_symlinks=False)),'directory changed')
        return manifest,blobs
    finally:
        os.close(fd)


def _pins(manifest):
    need(type(manifest) is bytes and digest(manifest)==SUP_INDEX,'supervisor manifest')
    return {n:h for h,n in (line.split() for line in manifest.decode('ascii').splitlines())}


def host_files(index,files):
    need(type(index) is bytes and digest(index)==HOST_INDEX,'host manifest')
    rows=json.loads(index)['modules']
    need(type(files) is dict and len(files)==len(rows) and type(files.get(LIVE)) is bytes
         and digest(files[LIVE])==HOST_LIVE,'holder bytes')
    need(all(type(files.get(n)) is bytes and len(files[n])==size and digest(files[n])==h
             for n,size,h in rows),'host bytes')


def concordance(index,files,sup_index,addition):
    host_files(index,files)
    pins=_pins(sup_index)
    need(type(addition) is dict and set(addition)==set(EXTRA) and
         all(type(addition[n]) is bytes and digest(addition[n])==pins[n] for n in EXTRA)
         and pins[LIVE]==SUP_LIVE!=HOST_LIVE,'supervisor bytes')
    shared=set(pins)-set(EXTRA)
    need(len(shared)==16 and all(n in files and digest(files[n])==pins[n] for n in shared),
         'common bytes')
    return tuple(sorted(shared))


def _clean():
    targets=tuple(n[:-3] for n in EXTRA[:-1])+(PEER,)
    need(not any(n in sys.modules for n in targets),'preloaded peer')
    return targets


def bind(*,role,runtime,approved,actual,index,files,graph,addition=None,attest):
    """After host_q2.activate in each separate process. Never use an unverified graph."""
    host,sup=roots(approved,actual)
    need(role in ('holder','parent','source','child'),'process role')
    host_files(index,files)
    need(set(graph)=={n[:-3] for n in files if n!='host_q2.py'} and
         all(sys.modules.get(n) is m and m.__name__==n and m.__file__==str(host/(n+'.py'))
             for n,m in graph.items()),'host origins')
    h=graph['live_q2']
    need(h._IMAGE==(role,HOST_INDEX,runtime,os.getpid()) and h.junction_o is graph['junction_o']
         and h.cg_single is graph['cg_single'] and h.native_dev_q is graph['native_dev_q']
         and h.HolderDesk.__module__=='live_q2','process binding')
    targets=_clean()
    evidence=dict(role=role,pid=os.getpid(),runtime=runtime,host=HOST_INDEX,
                  holder_file=str(host/LIVE),holder_sha256=HOST_LIVE)
    if role=='holder':
        need(addition is None,'holder only')
        need(attest(h.canon(evidence)) is True,'independent origins')
        return h,None
    sup_index,blobs=addition
    blobs=dict(blobs)
    shared=concordance(index,files,sup_index,blobs)
    mods=[]
    for name,leaf in zip(targets,EXTRA):
        need(name not in sys.modules,'preloaded peer')
        mod=types.ModuleType(name)
        mod.__file__=str(sup/leaf)
        mods.append(mod)
        sys.modules[name]=mod
        exec(compile(blobs[leaf],mod.__file__,'exec',dont_inherit=True),mod.__dict__)
    old,bounded,linux,peer=mods
    need(all(sys.modules[n] is m for n,m in zip(targets,mods)) and
         all(sys.modules[n] is m for n,m in graph.items()) and
         peer is not h and peer.run is linux and linux.bounded_q is bounded and
         bounded.old is linux.old is old and peer.s is old.s is graph['cg_supervisor_o']
         and peer._boot.__module__==PEER and peer.child.__module__==PEER,'peer identity')
    evidence.update(supervisor=SUP_INDEX,peer_file=str(sup/LIVE),peer_sha256=SUP_LIVE,
                    peer_name=PEER,shared=shared)
    need(attest(h.canon(evidence)) is True,'independent origins')
    return h,peer


def child_fields(h,plan,seed,*,binding_bytes,proof,original_code,review_bytes,
                 provider,witness,take,journal,authority,channels,receive_seconds):
    """Return loader(seed) fields for CL812. Never invoke two child or dev entries."""
    image=h._enter('child',plan.runtime)
    _,b=h._peer(plan,seed,binding_bytes,proof,original_code,review_bytes)
    target=h.transfer_o.target(plan,seed,os.getpid(),binding_bytes)
    original=h._Original(target,b,json.loads(h.canon(proof)),image,provider,witness)
    return dict(plan=plan,binding_bytes=binding_bytes,proof=proof,original=original,
                journal=journal,authority=authority,engine=h.cg_single,
                original_code=original_code,review_bytes=review_bytes,channels=channels,
                receive_seconds=receive_seconds,take=original.attach(take))
