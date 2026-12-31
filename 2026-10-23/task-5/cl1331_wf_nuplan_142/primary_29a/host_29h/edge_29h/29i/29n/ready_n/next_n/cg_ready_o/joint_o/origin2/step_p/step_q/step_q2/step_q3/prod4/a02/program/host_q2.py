"""CG software only. The trusted bootstrap authenticates these exact bytes first.

No business run mode. On the host only the install request supplies install().
A fresh isolated trusted loader for each role uses activate() on the measured
readback from the software owner. Never import from the installation directory.
"""
import base64
from contextlib import contextmanager
import hashlib
import importlib.metadata as meta
import json
import os
from pathlib import Path
import socket
import stat
import sys
from threading import Lock
import types
import zlib

HOME = '/home/thsxw'
NAME = 'wf_cg_dev_29o_a02'
CODE = 'software'
ROOT = Path(HOME)/NAME
SITE = 'newslab-server-241'
OWNER = 1000090
BASE = (2065, 33751041)
EXE = Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
LIB = EXE.parent.parent/'lib/python3.10/site-packages'
PYTHON = '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
VERSION = 'f3d75376f3eb55cfaee80d548d3a992b0a3df2dc5361921de12a2aeccda127ab'
TABLE = 'e99446330f47c535aa8ac0d53f272c37d117d9d5e8b10150bac6cb1b343732f5'
NAMES = (
    "origin_ready",
    "projection_ready",
    "reader_ready",
    "launch_ready",
    "cg_single",
    "cg_supervisor_o",
    "joint_o",
    "custody2",
    "order2",
    "native_s0",
    "holder_o",
    "transfer_o",
    "source_batch",
    "child_o",
    "junction_o",
    "native_dev_p",
    "native_dev_q",
    "guard131_q2",
    "live_q2",
)
SOFTWARE = tuple(key+'.py' for key in ('host_q2',)+NAMES)
INDEX = 'MANIFEST_Q2.json'
FORMAT = 'WF-CG-SOFTWARE-Q2'
_ONCE = Lock()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def wire(obj):
    return (json.dumps(obj,ensure_ascii=True,allow_nan=False,sort_keys=True,
                       separators=(',',':'))+'\n').encode('ascii')


def check(test, reason):
    if not test:
        raise RuntimeError(reason)


def manifest(files):
    check(type(files) is dict and set(files)==set(SOFTWARE) and
          all(type(v) is bytes and 0<len(v)<1048576 for v in files.values()), 'software set')
    return wire(dict(format=FORMAT, root=(ROOT/CODE).as_posix(), modules=[
        [k,len(files[k]),sha(files[k])] for k in SOFTWARE]))


def _validate(index, files, expected):
    check(type(index) is bytes and sha(index)==expected and index==manifest(files),
          'software manifest')


def _decode(packed, expected):
    # No file paths, extraction, pickle, import or execution in the decoder.
    raw=zlib.decompress(base64.b64decode(packed, validate=True))
    obj=json.loads(raw)
    check(wire(obj)==raw and set(obj)=={'manifest','files'} and type(obj['files']) is dict,
          'package syntax')
    index=base64.b64decode(obj['manifest'], validate=True)
    files={k:base64.b64decode(v, validate=True) for k,v in obj['files'].items()}
    _validate(index,files,expected)
    return index,files


def _environment():
    check(sys.platform=='linux' and socket.gethostname()==SITE and
          sys.flags.isolated and sys.flags.dont_write_bytecode and sys.flags.no_site
          and not sys.flags.optimize and os.getuid()==os.geteuid()>0, 'host')
    prefix=EXE.parent.parent
    check(Path(sys.executable)==EXE and prefix.resolve(strict=True)==prefix and
          EXE.resolve(strict=True).is_relative_to(prefix) and LIB.resolve(strict=True)==LIB
          and sha(EXE.resolve().read_bytes())==PYTHON and
          sha(sys.version.encode('utf8'))==VERSION, 'interpreter')
    rows=[]
    for d in sorted(meta.distributions(path=[str(LIB)]),key=lambda x:str(x._path)):
        r=d._path/'RECORD'
        check(d._path.resolve().is_relative_to(prefix) and r.resolve().is_relative_to(prefix),
              'package origin')
        rows.append([d.metadata['Name'],d.version,sha(r.read_bytes()) if r.is_file() else None])
    check(len(rows)==166 and sha(wire(rows))==TABLE,'package catalog')


def _id(st):
    return (st.st_dev,st.st_ino)


def _directory(st):
    check(stat.S_ISDIR(st.st_mode) and st.st_uid==OWNER and
          st.st_dev==BASE[0] and st.st_ino>0 and stat.S_IMODE(st.st_mode)==0o700,'directory')
    return _id(st)


@contextmanager
def _at(parent, name, create):
    if create:
        os.mkdir(name,0o700,dir_fd=parent)
        os.fsync(parent)
    fd=os.open(name,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY|os.O_CLOEXEC,dir_fd=parent)
    try:
        ident=_directory(os.fstat(fd))
        yield fd,ident
        check(ident==_directory(os.fstat(fd))==
              _directory(os.stat(name,dir_fd=parent,follow_symlinks=False)),'directory changed')
    finally:
        os.close(fd)


@contextmanager
def _tree(create):
    check(os.getuid()==os.geteuid()==OWNER and Path(HOME).resolve(strict=True)==Path(HOME),
          'installer identity')
    fd=os.open(HOME,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY|os.O_CLOEXEC)
    try:
        st=os.fstat(fd)
        check(_id(st)==BASE and st.st_uid==OWNER and stat.S_ISDIR(st.st_mode),'home identity')
        with _at(fd,NAME,create) as (root,rid), _at(root,CODE,create) as (code,cid):
            check(rid!=cid,'directories')
            yield code,rid,cid
        check(_id(os.lstat(HOME))==BASE,'home changed')
    finally:
        os.close(fd)


def _regular(st, size):
    check(stat.S_ISREG(st.st_mode) and st.st_uid==OWNER and st.st_nlink==1 and
          st.st_dev==BASE[0] and st.st_ino>0 and stat.S_IMODE(st.st_mode)==0o600
          and st.st_size==size,'file identity')
    return (_id(st),size,st.st_mtime_ns,st.st_ctime_ns)


def _create(code,name,data):
    fd=os.open(name,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC,
               0o600,dir_fd=code)
    try:
        view=memoryview(data)
        while view:
            n=os.write(fd,view)
            check(n>0,'short write')
            view=view[n:]
        os.fsync(fd)
        return _regular(os.fstat(fd),len(data))
    finally:
        os.close(fd)


def _read(code,name,size):
    fd=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_NONBLOCK,dir_fd=code)
    with os.fdopen(fd,'rb') as f:
        a=_regular(os.fstat(fd),size)
        data=f.read(size+1)
        check(len(data)==size and a==_regular(os.fstat(fd),size)==
              _regular(os.stat(name,dir_fd=code,follow_symlinks=False),size),'readback race')
        return data,a


def _inventory(code):
    check(set(os.listdir(code))==set(SOFTWARE+(INDEX,)), 'unexpected software')


def _readback(code,index,expected,created=None):
    _inventory(code)
    check(type(index) is bytes and sha(index)==expected,'manifest authority')
    sizes={n:k for n,k,h in json.loads(index)['modules']}
    check(set(sizes)==set(SOFTWARE) and all(type(k) is int and 0<k<1048576
                                             for k in sizes.values()),'software lengths')
    files={}
    for name in SOFTWARE+(INDEX,):
        data,ident=_read(code,name,len(index) if name==INDEX else sizes[name])
        if created is not None:
            check(created[name]==ident,'installation identity')
        if name==INDEX:
            check(data==index,'index changed')
        else:
            files[name]=data
    _validate(index,files,expected)
    _inventory(code)
    return files


def _write(code,index,files,expected):
    _validate(index,files,expected)
    created={}
    for name in SOFTWARE+(INDEX,):
        created[name]=_create(code,name,index if name==INDEX else files[name])
    os.fsync(code)
    check(_readback(code,index,expected,created)==files, 'byte readback')


def _report(rid,cid,index,files):
    return wire(dict(status='SOFTWARE_ONLY',host=SITE,uid=OWNER,root=rid,code=cid,
                     count=len(files)+1,logical_bytes=len(index)+sum(map(len,files.values())),
                     manifest=sha(index),python=PYTHON,version=VERSION,catalog=TABLE,packages=166))


def install(packed, *, expected):
    """Only after external command approval, exclusive scheduling and host checks."""
    check(_ONCE.acquire(False),'request spent')
    index,files=_decode(packed,expected)
    _environment()
    with _tree(True) as (code,rid,cid):
        _write(code,index,files,expected)
        receipt=_report(rid,cid,index,files)
    return receipt


def read_image(*, index, expected, installation):
    """Software owner alone, after approved installation. No private or admin directory."""
    _environment()
    with _tree(False) as (code,rid,cid):
        check(type(installation) is bytes and sha(index)==expected and
              json.loads(installation)['root']==list(rid) and
              json.loads(installation)['code']==list(cid),'installation roots')
        files=_readback(code,index,expected)
        check(installation==_report(rid,cid,index,files),'installation')
    return files


def _link(index,files,expected):
    _validate(index,files,expected)
    check(not set(NAMES).intersection(sys.modules),'preloaded name')
    graph={}
    for name in NAMES:
        check(name not in sys.modules,'shadowed module')
        path=str(ROOT/CODE/(name+'.py'))
        mod=types.ModuleType(name)
        mod.__file__=path
        graph[name]=sys.modules[name]=mod
        exec(compile(files[name+'.py'],path,'exec',dont_inherit=True),mod.__dict__)
    check(all(sys.modules[n] is mod for n,mod in graph.items()),'module replacement')
    check(graph['junction_o'].holder_o is graph['holder_o'] and
          graph['junction_o'].order2 is graph['order2'] and
          graph['order2'].base is graph['custody2'] and
          graph['custody2'].joint is graph['joint_o'] and
          graph['joint_o'].sup is graph['cg_supervisor_o'] is graph['transfer_o'].sup and
          graph['joint_o'].launch is graph['launch_ready'] and
          graph['joint_o'].DevelopmentCursor is graph['reader_ready'].DevelopmentCursor and
          graph['source_batch'].native_s0 is graph['native_s0'] and
          graph['child_o'].holder_o is graph['holder_o'] and
          graph['native_dev_q']._Prior is graph['native_dev_p'].Development and
          graph['live_q2'].junction_o is graph['junction_o'] and
          graph['live_q2'].cg_single is graph['cg_single'] and
          graph['live_q2'].guard131_q2 is graph['guard131_q2'], 'module identity')
    return graph


def activate(*, role, index, files, expected, installation, runtime, attest):
    """External verified isolated loader only. No paths or implicit package lookup.

    Installation and runtime pins are authenticated out of band. The installer
    UID may differ from this role. Only reviewed software bytes cross domains.
    """
    check(_ONCE.acquire(False),'process used')
    check(role in ('source','holder','parent','child') and
          type(runtime) is str and len(runtime)==64 and type(installation) is bytes,
          'role')
    _environment()
    view=dict(files)
    _validate(index,view,expected)
    rec=json.loads(installation)
    roots=[rec['root'],rec['code']]
    check(roots[0]!=roots[1] and all(len(pair)==2 and pair[0]==BASE[0] and
          type(pair[1]) is int and pair[1]>0 for pair in roots) and
          installation==_report(*roots,index,view),'installation receipt')
    check(not any(n in sys.modules for n in ('numpy','h5py')) and str(LIB) not in sys.path,
          'unclean numerical loader')
    sys.path.append(str(LIB))
    import numpy, h5py
    check(numpy.__version__=='2.2.6' and all(Path(m.__file__).resolve(strict=True).is_relative_to(LIB)
          for m in (numpy,h5py)), 'numerical libraries')
    graph=_link(index,view,expected)
    details=wire(dict(role=role,pid=os.getpid(),uid=os.getuid(),runtime=runtime,
                 install=sha(installation),manifest=expected,python=PYTHON,catalog=TABLE,
                 numpy=numpy.__version__,h5py=h5py.__version__,hdf5=h5py.version.hdf5_version,
                 libraries=[[name,str(Path(m.__file__).resolve(strict=True))]
                   for name,m in sorted(list(sys.modules.items()))
                   if name.split('.')[0] in ('numpy','h5py') and getattr(m,'__file__',None)]))
    check(attest(details) is True,'independent loaded runtime')
    graph['live_q2']._install(role,expected,runtime)
    return graph
