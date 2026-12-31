"""Only the authorized batch parent has this reader."""
from limits_k import need,packet
from pathlib import Path
import os,stat

def _tag(s):
    return s.st_dev,s.st_ino,s.st_size,s.st_ctime_ns,s.st_mtime_ns

def take_fixed():
    # The constants are extracted at code build from the pinned original software only.
    from anchor_k import REL,RELEASE,ROOT
    p=Path(REL)
    need(p.is_absolute() and p.resolve(strict=True)==p)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_NONBLOCK),'rb') as f:
        st=os.fstat(f.fileno())
        need(stat.S_ISREG(st.st_mode) and st.st_size>0)
        raw=f.read()
        need(len(raw)==st.st_size and _tag(st)==_tag(os.fstat(f.fileno()))==_tag(p.lstat()))
    return packet(raw,RELEASE,ROOT)
