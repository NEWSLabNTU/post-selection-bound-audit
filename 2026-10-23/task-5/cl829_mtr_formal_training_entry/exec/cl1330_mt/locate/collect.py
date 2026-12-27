"""Use with the exact selection.py prefix. Original in-domain only."""
import os,sys,socket,stat,time,json,hashlib
from pathlib import Path
HOME=Path('/home/thsxw')
REQUEST='bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb'
OWNER='aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2'
ORIG={
'06':('newslab-server-241','06','cl1286_mtr06_gpu0.CL1330','CAUSE','cl1286_mtr06_gpu0/diagnostics',
'233e5b9e8a2b7833fa4b20bbe09bbb382655519aa7bb696d419faeaa9cb49a11','c2619323bacfac3f697c637ffc86673c16ad6bc3177e6cc6605f3a3447568908'),
'07':('newslab-server139','07B','MT139-CL1311-07-a01.CL1330_07B','SUPPLEMENT','MT139-CL1311-07-a01/audit/diagnostics',
'a79109510e7e127b1351c293308240d95aae5072e13907eb77f7d8fb2b9c807e','654a5d13c017fb32d12a0d526986242200c3f680ff3a9c4a6f9adc31db67cc46')}
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def stamp(v):return v.st_dev,v.st_ino,v.st_size,v.st_mtime_ns,v.st_ctime_ns
def read(p,pin=None):
    need(p.resolve(strict=True)==p)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        st=os.fstat(f.fileno())
        need(stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and st.st_size<64*2**20)
        b=f.read()
        need(len(b)==st.st_size and stamp(st)==stamp(os.fstat(f.fileno()))==stamp(p.lstat()))
    if pin is not None:need(sha(b)==pin)
    return b
def save(root,n,obj):
    b=enc(obj)
    with (root/n).open('xb') as f:
        f.write(b);f.flush();os.fchmod(f.fileno(),0o400);os.fsync(f.fileno())
    fd=os.open(root,os.O_RDONLY|os.O_DIRECTORY);os.fsync(fd);os.close(fd)
    return sha(b)
def run(seed,code,review):
    host,kind,dest,item,folder,auth,pin=ORIG[seed]
    need(socket.gethostname()==host and os.getuid()==os.geteuid()==1000090)
    os.umask(0o077)
    root=HOME/('MT_CL1330_DIAG_'+seed)
    need(root==Path.cwd() and root.resolve()==root and root.stat().st_uid==os.getuid() and root.stat().st_mode&0o777==0o700)
    need(set(p.name for p in root.iterdir())=={'collect.py','request','owner','review'})
    read(root/'collect.py',code);read(root/'owner',OWNER);read(root/'request',REQUEST);read(root/'review',review)
    job=HOME/('MT_CL1330_'+kind)
    src=HOME/dest
    def clear():
        need(not any(os.path.lexists(p/'COMMON_STOP') for p in (root,job,src,HOME/folder,(HOME/folder).parent,HOME/'MT139-CL1311-07-a01' if seed=='07' else HOME/'cl1286_mtr06_gpu0')))
        need(not os.path.lexists(src/'HOLD'))
    clear()
    need(read(job/'EXIT')==b'0\n' and read(job/'receipt').splitlines()[-1]==('SEALED '+kind+' '+pin).encode())
    read(src/'START',auth)
    old=json.loads(read(src/item,pin))
    need(old['authority']==auth and old['release'] is False)
    fps=json.loads(read(src/'fingerprints',old['fingerprints']))
    paths=[HOME/folder/f'{i:04}.json' for i in range(5858)]
    need(all(str(p) in fps and len(fps[str(p)])==64 for p in paths))
    start=save(root,'START',dict(time=time.time_ns(),seed=seed,code=code,owner=OWNER,request=REQUEST,review=review,previous=pin))
    progress=[-1]
    def rows():
        for k,p in enumerate(paths):
            progress[0]=k
            clear()
            yield json.loads(read(p,fps[str(p)]))
    try:
        public,batches=choose(seed,rows())
        clear()
        private=save(root,'TARGETS',[[*batch,[[j,v] for j,v in cases.items()]] for batch,cases in batches.items()])
        result=dict(seed=seed,previous=pin,start=start,private_sha=private,counts=public,windows=5858,scientific_release=False)
        closed=save(root,'CLOSED',result)
        print(json.dumps(dict(state='CLOSED',receipt=closed,**result),sort_keys=True),flush=True)
    except BaseException as e:
        save(root,'HOLD',dict(start=start,category=type(e).__name__,ordinal=progress[0]))
        raise
if __name__=='__main__':
    try:run(*sys.argv[1:])
    except BaseException as e:
        print('STOP',type(e).__name__,flush=True)
        sys.exit(1)

