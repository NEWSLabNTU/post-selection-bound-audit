from pathlib import Path
p=Path(__file__).resolve().parent/'site/posix_on_pc.py';s=p.read_text(encoding='utf-8')
a="os.fchmod=lambda fd,mode:None\n";assert s.count(a)==1
s=s.replace(a,a+"""_readlink=os.readlink
def _link(p,*a,**k):
    # /proc/N/cwd is a link on the host; here a small file holds its target.
    d,n=os.path.split(os.path.normpath(str(p)))
    if n=='cwd' and os.path.normcase(os.path.dirname(d))==PROCDIR and os.path.isfile(p):
        with open(p,encoding='utf-8') as f:return f.read()
    return _readlink(p,*a,**k)
os.readlink=_link
""");p.write_bytes(s.encode());compile(s,'p','exec');print('ok')
