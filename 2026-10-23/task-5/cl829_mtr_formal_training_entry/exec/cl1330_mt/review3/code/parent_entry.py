"""Callable for the already trusted 241 operator. No command-line issuer or authority defaults."""
from pathlib import Path
import os,sys,hashlib,socket

def enter(seed,role,release_sha,source_sha):
    app=Path('/home/thsxw/mtr_formal_241/mt_cl1308_a02/downstream')
    cpu=app.parent/'code'
    if not (sys.flags.isolated and sys.dont_write_bytecode and socket.gethostname()=='newslab-server-241'
            and os.getuid()==os.geteuid()==1000090 and Path(__file__).resolve()==app/'parent_entry.py'):
        raise ValueError('parent')
    def verify(folder,manifest,expected):
        raw=(folder/manifest).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=expected:raise ValueError('package')
        for line in raw.decode().splitlines():
            h,name=line.split('\t')
            if (h,name)==('sha256','file'):continue
            p=folder/name
            if p.resolve(strict=True)!=p or folder not in p.parents or hashlib.sha256(p.read_bytes()).hexdigest()!=h:
                raise ValueError('member')
            if p.suffix=='.py' and p.stem in sys.modules and p!=app/'parent_entry.py':
                raise ValueError('fresh parent required')
    verify(app,'FILES.tsv',source_sha)
    verify(cpu,'PACKAGE.tsv','28a68fd2cfcbf6855a1fee674bbb5073cf59235edc0b2c0fd13d1ad5e892ce86')
    sys.path[:0]=[str(app),str(cpu)]
    from site241 import run
    return run(seed,role,release_sha,source_sha)
