"""241 owner only. Called by the approved software-only request, never on import."""
import hashlib
import json
import os
from pathlib import Path
import socket
import stat
import sys
import types
import zlib

HOME = '/home/thsxw'
ROOT = 'wf_cg_dev_29o_a02'
TARGET = 'host06_30f'
BOOT = '1b9091d5b566286c8095bddbb2f37497e5614b4d4fee53e0f17682b42294bc44'
INDEX = 'e87c4dbb67ab91e2731505aa20572f73e149cdc13c2ff2837a2164e966d9b9e1'
DELTA = '672653337c51c6ea4634149a6e64a675511b145609f508baa91e2351ec227a31'
EXE = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
INDEX_BYTES = 1901
ROWS = [["release06.py",4844,"f2166f51f91ee23c05e6db5bc99b48178429d5eadd35de3f33f98cbcc148e710"],["mount06.py",1764,"e610748d28eb4f865c1f6ec7215fcbad0aa767acac98d375d1648b67c3942764"],["p09_load06.py",5312,"0c7bf3e89eef2c428190b72bac8c47d277d0e2e5ca69e42952c2a62cb2310ede"],["program_q7.py",16574,"c1090301b954b08bef4f7a480372a53a906bd7159da579d506b7fc01471d1765"],["link_q5.py",5703,"7bf593e9c1fb8a652b02827d0ce2d5fee70362178ac11af1bdeff139641226d2"],["routes_q3.py",7550,"198ffcdd08489afceefa1110df749c1bc1eb36ee1717bd7ee010140faa4414a0"],["CATALOG_Q7.json",4341,"8d33364cbc553ba9e7b408b49133f13c0b0061352dc6382feea8c12e1e782f02"],["realbind.py",10021,"4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48"],["REVIEW.tsv",1170,"3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0"]]


def need(ok):
    if not ok:
        raise ValueError('host release stopped')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def unpack(packed):
    raw = zlib.decompress(bytes.fromhex(packed))
    files = {}
    pos = 0
    for leaf, size, pin in ROWS:
        data = raw[pos:pos+size]
        need(len(data) == size and sha(data) == pin)
        files[leaf] = data
        pos += size
    need(len(files) == 9 and pos == len(raw))
    return files


def check_dir(parent, leaf, fd, ino):
    a = os.fstat(fd)
    b = os.stat(leaf, dir_fd=parent, follow_symlinks=False)
    need(os.path.samestat(a,b) and stat.S_ISDIR(a.st_mode)
         and (a.st_dev,a.st_ino,a.st_uid)==(2065,ino,1000090)
         and (leaf==HOME or stat.S_IMODE(a.st_mode)==0o700))


def load_boot(fd):
    leaf = 'host_q2.py'
    flags = os.O_RDONLY | os.O_CLOEXEC | os.O_NOFOLLOW | os.O_NONBLOCK
    with os.fdopen(os.open(leaf,flags,dir_fd=fd),'rb') as f:
        a = os.fstat(f.fileno())
        need(stat.S_ISREG(a.st_mode) and a.st_uid == 1000090 and a.st_nlink == 1 and
             a.st_dev == 2065 and a.st_size == 12102 and stat.S_IMODE(a.st_mode)==0o600)
        data = f.read(12103)
        need(len(data)==12102 and sha(data)==BOOT and
             os.path.samestat(a,os.stat(leaf,dir_fd=fd,follow_symlinks=False)))
    mod = types.ModuleType('host_q2')
    exec(compile(data,leaf,'exec',dont_inherit=True),vars(mod))
    return mod


def install(packed):
    files = unpack(packed)
    need(sys.platform=='linux' and socket.gethostname()=='newslab-server-241'
         and os.getuid()==os.geteuid()==1000090 and sys.executable==EXE
         and sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode
         and not sys.flags.optimize and Path(HOME).resolve(strict=True)==Path(HOME))
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_DIRECTORY
    home = os.open(HOME,flags)
    try:
        check_dir(None,HOME,home,33751041)
        root = os.open(ROOT,flags,dir_fd=home)
        try:
            check_dir(home,ROOT,root,36449651)
            base = os.open('software',flags,dir_fd=root)
            try:
                check_dir(root,'software',base,36449652)
                h = load_boot(base)
                need(h.EXE.resolve(strict=True).is_relative_to(h.EXE.parent.parent)
                     and sha(h.EXE.read_bytes())==h.PYTHON and sha(sys.version.encode())==h.VERSION)
                index, pin = h._read(base,h.INDEX,INDEX_BYTES)
                need(sha(index)==INDEX)
                space = os.fstatvfs(root)
                block = space.f_frsize
                need(block > 0)
                units = 1 + sum((len(b)+block-1)//block for b in files.values())
                need(space.f_bavail >= units and space.f_favail >= 10)
                # The new directory itself is the exclusive reservation. No reopen.
                with h._at(root,TARGET,True) as (dst,ident):
                    created = {k:h._create(dst,k,b) for k,b in files.items()}
                    os.fsync(dst)
                    need(set(os.listdir(dst))==set(files))
                    for k,b in files.items():
                        need(h._read(dst,k,len(b))==(b,created[k]))
                    need(set(os.listdir(dst))==set(files))
                    allocated = 512*(os.fstat(dst).st_blocks +
                          sum(os.stat(k,dir_fd=dst,follow_symlinks=False).st_blocks for k in files))
                    need(len({v[0] for v in created.values()})==9)
                os.fsync(root)
                need(h._regular(os.stat(h.INDEX,dir_fd=base,follow_symlinks=False),len(index))==pin)
                check_dir(root,'software',base,36449652)
            finally:
                os.close(base)
            check_dir(home,ROOT,root,36449651)
        finally:
            os.close(root)
        check_dir(None,HOME,home,33751041)
    finally:
        os.close(home)
    return h.wire(dict(status='P09_HOST06_SOFTWARE_ONLY',host=h.SITE,uid=h.OWNER,
        root=[2065,36449651],code=[2065,36449652],name=TARGET,identity=ident,
        count=len(files),logical_bytes=sum(map(len,files.values())),inodes=10,
        allocated_bytes=allocated,fragment_bytes=block,base=INDEX,delta=DELTA,
        entries=sha(h.wire(ROWS)),entry=sha(files['release06.py'])))
