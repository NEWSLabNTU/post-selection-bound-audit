from pathlib import Path
from hashlib import sha256
import sys,os,json,ast,types,subprocess
D=Path(__file__).resolve().parent
def h(b):return sha256(b).hexdigest()
def load(name,raw):
    m=types.ModuleType(name.stem)
    m.__file__=str(name)
    exec(compile(raw,str(name),'exec',dont_inherit=True),vars(m))
    return m
p=D/'startup08.py'
b=p.read_bytes()
assert h(b)=='a79cc4353a6fd5276cd4157cabfff70d3e5923bf97f21e8894e4ff9ffd5465f2'
q=load(p,b)
a,bill,read=q.inputs()
def save(p,b):
    with p.open('xb') as f:assert f.write(b)==len(b)
    assert p.read_bytes()==b
    return h(b)

def write(p,raw):
    if p.suffix=='.py':compile(raw,p.name,'exec')
    pin=save(p,raw)
    print(p.name,pin)
    return pin
def one(b,x,y):
    assert b.count(x.encode())==1,x
    return b.replace(x.encode(),y.encode())
def js(obj):return (json.dumps(obj,sort_keys=True,indent=2)+'\n').encode()
T=q.T
rel=D/'release'
dest=D/'fixed'
side=dest/'side'
side.mkdir(parents=True)
oldmain='c9933ff1a64020e01eba885f70e3b1c056fab8950def34539db189d9bd3582d8'
oldlocal='ff0a8e7572bd81ee52cb29323b949d8fc9baf4ccef48a7544453168cfad54b3c'
main=json.loads(q.get(rel/'ordinary08.json',oldmain))
local=json.loads(q.get(rel/'local08.json',oldlocal))
img=json.loads(q.get(D/'image08.json','10bd67e7bd30947167a2927c5b96200c417c4d08ab6ba52ef612f355d7a4bf10'))
def changed(k,file,b):
    rec=[file.relative_to(T).as_posix(),write(file,b)]
    if k in main:main[k]=img[k]=rec
    else:local[k]=img['side/'+file.name]=rec
def orig(k):
    n,p=(main|local)[k]
    return q.get(T/n,p)
s0=orig('S')
s=one(s0,"CONTROL=('label_calls'", """BLAS_INIT=('OPENBLAS_MAIN_FREE','GOTOBLAS_MAIN_FREE')
ALLOWED_ENV=ALLOWED_ENV.union(BLAS_INIT)
def startup_ok(env):
    return not set(env)-ALLOWED_ENV and all(env.get(k)=='1' for k in BLAS_INIT)
CONTROL=('label_calls'""")
s=one(s,'and not set(os.environ)-ALLOWED_ENV)','and startup_ok(os.environ))')
assert (len(s)+4095)//4096==(len(s0)+4095)//4096
changed('S',side/'service_q3.py',s)
for k,n in [('W','worker_q3.py'),('Z','deploy_q2.py')]:changed(k,side/n,orig(k))
for k,n in [('side','side4.py'),('issue','nd_issue_30i.py')]:
    changed(k,dest/n,one(orig(k),h(s0),h(s)))
newlocal=write(dest/'local08.json',js(local))
newmain=write(dest/'ordinary08.json',js(main))
newimg=write(D/'image08i.json',js(img))
oj='3dde5f030b952a6d1bd2216821322aae71d1e4a22f8408722b3b50bb42d28e8d'
j0=q.get(D/'join08.py',oj)
j1=one(j0,"d=HERE/'release'","d=HERE/'fixed'")
j1=one(one(j1,oldmain,newmain),oldlocal,newlocal)
j1=one(j1,"Y.verify(folder/'side')","Y.verify(HERE/'fixed/side')")
j1=one(j1,main['issue'][1] if main['issue'][1].encode() in j1 else '07732017979769b74177bd7ced2ede22868245ad19d411e08666acfa17d8e3f1',main['issue'][1])
jp=write(D/'join08i.py',j1)
oldprep='a925d221effc994e4d1dc4c4ed409de1e3e03c538cf6e9ed26f54e8f39b0204c'
prep=one(one(q.get(D/'prepare08.py',oldprep),oj,jp),'join08.py','join08i.py')
prep=prep[:prep.index(b'HEAD=')]+prep[prep.index(b'def need('):]
prep=write(D/'prepare08i.py',prep)
oc='6cee54f3ca8e3a627e494df0ec292554581e4ca3857e1c893d52564c0c287ad0'
c=one(one(q.get(D/'custody08.py',oc),'prepare08.py','prepare08i.py'),oldprep,prep)
c=c.replace(b'30i.stage',b'30i2.stage')
c=one(c,"    path=top/'review_30i2.stage'", """    baseline=j.decode(p.parse(get(top/'keeper_30i.stage')))
    first=j.decode(p.parse(get(top/'review_30i.stage')))
    need(baseline['program']==first['program']=='"""+oj+"""' and first['order']==baseline['order']==HORDER
         and baseline['approval']==h(get(top/'review_30i.stage')) and first['epoch']==EPOCH
         and first['trust']==trust and baseline['desk']['grant_bytes']==raw and baseline['desk']['quote']==q
         and baseline['holder']['listed']==v and first['source']==h(proof)
         and first['receipt']==h(get(top/'mapped_29q06.json')),'initial')
    path=top/'review_30i2.stage'""")
c=one(c,'        save(path,wire(',"""        need(reviewed==first['reviewed'],'unchanged five')
        save(path,wire(""")
c=one(c,"    save(top/'keeper_30i2.stage',wire(result))","""    need(all(result[k]==baseline[k] for k in ('holder','review','desk')),'unchanged terms')
    save(top/'keeper_30i2.stage',wire(result))""")
cp=write(D/'custody08i.py',c)
ps=one(one(q.get(D/'hold08.ps1','b7abcbd56498a5143994dd1b78cc8f9cdf097bcc1e31e6f71eaade28f971fb5a'),oc,cp),'custody08.py','custody08i.py')
ps=ps.replace(b'30i.stage',b'30i2.stage')
ps=one(ps,"foreach($v8 in @('mapped_29q06.json'","foreach($v8 in @('review_30i.stage','keeper_30i.stage','mapped_29q06.json'")
write(D/'hold08i.ps1',ps)
of='9453a9f164b14d7833af7b055a8a4c495760627a421138bc3e5776d1d2068897'
fg=q.get(D/'foreground08.py',of)
fg=one(fg,"    need(not set(env)-S.ALLOWED_ENV and not env['CUDA_VISIBLE_DEVICES'],'env')","""    required=('OPENBLAS_MAIN_FREE','GOTOBLAS_MAIN_FREE')
    need(not set(env)-S.ALLOWED_ENV-set(required) and not env['CUDA_VISIBLE_DEVICES'],'env')
    need(all(env.get(k)=='1' for k in required),'blas-init')""")
fg=one(fg,"S.ALLOWED_ENV==oldS.ALLOWED_ENV","S.ALLOWED_ENV==oldS.ALLOWED_ENV.union(('OPENBLAS_MAIN_FREE','GOTOBLAS_MAIN_FREE')) and S.startup_ok(os.environ)")
fp=write(D/'foreground08i.py',fg)
op='f93236b8b46cc1521e3c0774aff791bd0f48a55260815d5966b78368dabaa1e0'
pack=q.get(D/'pack08.py',op)
for x,y in [(oj,jp),(of,fp),('10bd67e7bd30947167a2927c5b96200c417c4d08ab6ba52ef612f355d7a4bf10',newimg),('image08.json','image08i.json'),('foreground08.py','foreground08i.py'),('join08.py','join08i.py'),('dispatch08.ps1','dispatch08i.ps1'),('VECLIB_MAXIMUM_THREADS=1 ','VECLIB_MAXIMUM_THREADS=1 OPENBLAS_MAIN_FREE=1 GOTOBLAS_MAIN_FREE=1 ')]:
    pack=one(pack,x,y)
pp=write(D/'pack08i.py',pack)
disp=one(one(q.get(D/'dispatch08.ps1','ad69ea8464a9102e089857817cbbc7aa1b1b424d1055052da91cb3fceba7a315'),op,pp),'pack08.py','pack08i.py')
dp=write(D/'dispatch08i.ps1',disp)
