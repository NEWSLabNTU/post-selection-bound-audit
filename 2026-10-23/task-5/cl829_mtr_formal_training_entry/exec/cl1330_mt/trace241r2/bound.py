"""Inactive in-domain component. No file access or forwarding. Rows and target keys stay private."""
from collections import Counter
from math import isfinite
def need(b):
    if not b:raise ValueError("diagnostic identity")
def choose(seed,rows):
    """Caller verifies original fingerprints and supplies each original diagnostic in order, once."""
    totals={'06':1615,'07':1442}
    selected=[None,None,None]
    frames=[0]*30
    modes=[0]*64
    touched=Counter()
    total=actions=0
    for k,d in zip(range(5858),rows,strict=True):
        need(d['k']==k)
        count,max_mm,_,above=d['counts']['all64']
        actions+=count
        need(type(count) is int and count>0 and len(d['above1'])==above)
        last=-1
        maximum=0
        for a in d['above1']:
            j,p,m,t=a['action0'],a['peak_mm'],a['mode0'],a['t0']
            need(type(j) is int and last<j<count and isfinite(p) and p>1)
            last=j
            need(0<=m<64 and m in a['affected'] and 0<=t<30 and a['xy'] in ('x','y'))
            maximum=max(maximum,p)
            total+=1;frames[t]+=1;modes[m]+=1
            top,six=a['touches_top'],a['touches_six']
            need(type(top) is type(six) is bool)
            touched[(top,six)]+=1
            for i,take in enumerate((True,top,six and not top)):
                if take and (selected[i] is None or p>selected[i][0]):
                    selected[i]=(p,k,j,tuple(a['key']),count,m,t)
        need(not above or maximum==max_mm)
    need(actions==3150786 and total==totals[seed])
    # First in window / action order wins an exact tie. Dedup before batching.
    batches={}
    for role,hit in enumerate(selected):
        if hit is None:continue
        p,k,j,key,n,m,t=hit
        start=128*(j//128)
        batch=(k,start,min(start+128,n))
        v=batches.setdefault(batch,{}).setdefault(j,dict(key=key,mode=m,frame=t,roles=[]))
        v['roles'].append(role)
    need(1<=len(batches)<=sum(map(len,batches.values()))<=3)
    public=dict(actions=actions,over=total,peak_frame=frames,peak_mode=modes,
                touches_top=sum(v for (a,b),v in touched.items() if a),
                touches_six=sum(v for (a,b),v in touched.items() if b),
                touches_both=touched[True,True],groups=len(batches),
                targets=sum(map(len,batches.values())))
    return public,batches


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

