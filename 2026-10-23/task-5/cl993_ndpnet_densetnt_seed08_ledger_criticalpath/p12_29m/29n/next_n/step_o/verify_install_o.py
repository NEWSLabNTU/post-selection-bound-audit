"""Parse the candidate in memory. Never call its main, a shell body, or a real installer."""
import ast,sys,subprocess,hashlib,stat
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
from fixture_o import FS,ck,rejected
from private_o import s,chain,held,contents
def get():
    user=s.owner()
    with chain(user) as (p,seq):
        with held(p/'prepared.json',user,False):
            ck('sealed generation',(p/'prepared.json').read_bytes()==contents(p,user,seq),True)
        with held(p/'INSTALL_29O.sh',user,False):
            b=(p/'INSTALL_29O.sh').read_bytes()
            ck('candidate',hashlib.sha256(b).hexdigest(),s.BOUND)
    return b
def inert(b):
    front,tail=b.split(b"<<'DT29O_SOFTWARE'\n")
    src,rest=tail.split(b'\nraise SystemExit(main(WIRE))\n')
    assert rest==b'DT29O_SOFTWARE\n' and b'\r' not in b
    m={'__name__':'fixture_defs'}
    exec(compile(ast.parse(src,feature_version=(3,10)),'<installation-functions>','exec'),m)
    return m,m['unpack'](m['WIRE'])
def main():
    b=get()
    chk=subprocess.run(['C:/Program Files/Git/bin/bash.exe','--noprofile','--norc','-n','-s'],input=b,capture_output=True)
    ck('syntax only',(chk.returncode,len(chk.stdout),len(chk.stderr)),(0,0,0))
    m,(tsv,items)=inert(b)
    ck('manifest from PC',tsv==(D.parent/'SOFTWARE.tsv').read_bytes(),True)
    ck('members',len(items),56)
    ck('byte equality with all originals',sum((D.parents[4]/n).read_bytes()==v for n,v in items),56)
    f=FS()
    apply=m['install']
    a=apply(tsv,items,f)
    ck('receipt',(a['files'],a['directories'],a['bytes'],a['state']),(56,65,418877,'SOFTWARE_READ_BACK'))
    ck('writes reads fsync handles',(len(f.writes),len(f.reads),len(f.fsyncs),len(f.handles)),(56,56,122,0))
    ck('files',[p for p in f.contents]==[m['ROOT']+'/'+n for n,v in items],True)
    ck('private nodes',sum(stat.S_IMODE(v.st_mode)==(0o700 if stat.S_ISDIR(v.st_mode) else 0o600)
       for p,v in f.nodes.items() if p.startswith(f.home+'/')),121)
    rejected('occupied',lambda:apply(tsv,items,f),'FileExistsError')
    ck('no overwrite',len(f.writes),56)
    rejected('table mismatch',lambda:apply(tsv+b' ',items,FS()),'manifest')
    bad=items.copy()
    n,v=bad[1]
    bad[1]=(n,v[:-1]+bytes([v[-1]^1]))
    rejected('one byte',lambda:apply(tsv,bad,FS()),'content')
    rejected('role reversed',lambda:apply(tsv,items[::-1],FS()),'roles')
    for kind,reason in [('dev','device'),('short','short'),('read','readback'),('link','file'),
                        ('parent','owner'),('writable','directory'),('symlink','OSError'),
                        ('inodes','space'),('space','space')]:
        f=FS(kind)
        if kind=='parent':f.nodes[f.home].st_uid+=1
        if kind=='writable':f.nodes[f.home].st_mode|=0o002
        if kind=='symlink':f.nodes[f.home].st_mode=stat.S_IFLNK
        if kind=='inodes':f.usage.f_favail=120
        if kind=='space':f.usage.f_bavail=0
        rejected(kind,lambda:apply(tsv,items,f),reason)
        ck('no leaked handles '+kind,len(f.handles),0)
    print('INSTALL VIRTUAL PASS')
if __name__=='__main__':main()
