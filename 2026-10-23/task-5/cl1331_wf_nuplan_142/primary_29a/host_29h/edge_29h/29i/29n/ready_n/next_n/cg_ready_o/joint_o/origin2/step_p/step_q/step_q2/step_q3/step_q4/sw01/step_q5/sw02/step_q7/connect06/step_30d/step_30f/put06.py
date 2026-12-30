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
ROOT = 'wf_cg_dev_29o_a01'
TARGET = 'host06_30f'
BOOT = '490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7'
INDEX = '47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542'
DELTA = '1f4d09bb613dd71af6647f69a0a7c2d802ef7f98d272661ad8fecf1e843886fa'
EXE = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
INDEX_BYTES = 1901
ROWS = [["release06.py",4844,"7353cb447668d348270b340a0d7150d0fb1ecbf5c0265cef6d8da2c056453e32"],["mount06.py",1764,"26578f752db82c652fe10a24623586ce7d8303ac2c795e693119a2f796e96656"],["p09_load06.py",5312,"5fc838af2109bf27bfa0d5ecfbff74494dbe446ae0f3f33015fcd3b2ddb25a80"],["program_q7.py",16574,"4bcb21fae0382c2a85c4a49a2d05b6353f439628ee5ac495b9f6e74548dfc068"],["link_q5.py",5703,"4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a"],["routes_q3.py",7550,"de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec"],["CATALOG_Q7.json",4341,"ac1a31ad2e2ad63123b45f4d88a14ff19342ce468fd3915b2ac2dfb081bece55"],["realbind.py",10021,"4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48"],["REVIEW.tsv",1170,"3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0"]]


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
            check_dir(home,ROOT,root,36447877)
            base = os.open('software',flags,dir_fd=root)
            try:
                check_dir(root,'software',base,36447878)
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
                check_dir(root,'software',base,36447878)
            finally:
                os.close(base)
            check_dir(home,ROOT,root,36447877)
        finally:
            os.close(root)
        check_dir(None,HOME,home,33751041)
    finally:
        os.close(home)
    return h.wire(dict(status='P09_HOST06_SOFTWARE_ONLY',host=h.SITE,uid=h.OWNER,
        root=[2065,36447877],code=[2065,36447878],name=TARGET,identity=ident,
        count=len(files),logical_bytes=sum(map(len,files.values())),inodes=10,
        allocated_bytes=allocated,fragment_bytes=block,base=INDEX,delta=DELTA,
        entries=sha(h.wire(ROWS)),entry=sha(files['release06.py'])))
