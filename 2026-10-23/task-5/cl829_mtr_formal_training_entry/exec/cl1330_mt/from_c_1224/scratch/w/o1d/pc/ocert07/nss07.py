"""07 only. No library loading, path override or mutation of the original record."""
import os,stat,hashlib
from pathlib import Path
from supervisor import need,sha,enc,publish,read,FORMAL
OLD='8c882fc66c0b3ac61992b4415c00e72e0208ba28524ba9e89506cf809a186a19'
NEW='692b46b99ac8fbf53c74a94b55d3ef9bbe14314645549dcc12600c4c0b1c3619'
def registered(e):
    # The authoritative path comes exclusively from this arm's pinned identity.
    names=[p for p,h in e.items() if h==OLD]
    need(len(names)==1)
    k=names[0]
    p=Path(k)
    need(str(p)==k and p.name=='libnss_sss.so.2' and p.parent in
         (Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1d/usr/lib/x86_64-linux-gnu'),Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1d/usr/lib2/x86_64-linux-gnu')))
    need([q for q in e if Path(q).name.startswith('libnss_sss.so')]==[k])
    return k
def inode(z):
    need(z.st_uid==0 and not z.st_mode&0o022 and stat.S_ISREG(z.st_mode))
    return z.st_dev,z.st_ino,z.st_mode,z.st_size,z.st_mtime_ns,z.st_ctime_ns
def source(key):
    p=Path(key)
    need(p.resolve(strict=True)==p)
    before=inode(p.lstat())
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        need(inode(os.fstat(f.fileno()))==before)
        digest=hashlib.sha256()
        for block in iter(lambda:f.read(1048576),b''):digest.update(block)
        need(digest.hexdigest()==NEW and inode(os.fstat(f.fileno()))==before)
    need(p.resolve(strict=True)==p and inode(p.lstat())==before)
    return before
def bind(role,run,stage):
    need(role==stage.name and role in ('formal','certificate'))
    key=registered(run['runtime_start']['libraries'])
    token=sha(key.encode())
    if role=='certificate':
        import json
        parent=FORMAL
        receipt=read(parent/'NSS')
        need(json.loads(read(parent/'CLOSED'))['nss']==sha(receipt))
        need(json.loads(receipt)['path_sha']==token)
    return key,source(key)
def audit(key,stamp,e,a,pins,stage):
    need(registered(e)==key and key not in pins and source(key)==stamp)
    # evidence.mapped_libraries verifies actual device+inode against C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1d/proc/self/maps.
    hits=[p for p in a if Path(p).name.startswith('libnss_sss.so')]
    need(not hits or (hits==[key] and a[key]==NEW))
    publish(stage/'NSS',dict(path_sha=sha(key.encode()),original=OLD,current=NEW,
             category='mapped_validated' if hits else 'unmapped_source_validated',changed=True))
