from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='RESOURCE_RULE_PARALLEL_20261228'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())
mt=home.parent
def bind(f,h,r,rh):
    ck(str(r),r.is_file(),True)
    b=r.read_bytes();ck('claims sha',sha(b),rh)
    v=b.decode('utf-8-sig').splitlines()
    ck('last',v[-1],'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[h])
    ck(str(f),f.is_file(),True)
    a=f.read_bytes();ck('body sha',sha(a),h)
    return a.decode('utf-8-sig').splitlines()
def order(k,h,rh):return bind(tc/(k+'.md'),h,tc/('CLAIMS_'+k+'.txt'),rh)


o=["CUSTODY_AND_ROOT_CONTINUE_20261228","20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b","8662f4611b4c3bcaf02066d7928cbd2234a63e5f5022b16bdc1587f1179557ce"]
ds=order(*o)
tab={p[0]:(root/p[2][3:],p[3]) for p in (l.split(' | ') for l in ds) if len(p)==4 and p[1]=='sha' and p[2].startswith('T5'+chr(92))}
def known(k):
    f,h=tab[k]
    raw=f.read_bytes()
    ck(k+' '+f.name,sha(raw),h)
    return raw

import difflib
inputs={"custody28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/custody28.py","7deb979f16d0dc71e79026e59c5919255facd6f3d7a122bf3aef9e33609e1f4f"],"office28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/office28.py","c60acf4c748a4835b95e4b062e8ce27beb94ba481d2987c9545b5df1c654c1f7"],"peer28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/peer28.py","64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d"],"route28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/route28.py","7648664b1b2b6ccf3c96968beadd0d89e031e2f9f7c6491d5aaebe23226f33ed"],"reduce_remaining28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/reduce_remaining28.py","c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5"],"admin27.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/admin27.py","1ea1cfed1553013186a514fb47da45eed843fb59852907a2f2f57578fa3afc92"],"speed27.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_pc_1227/speed27.py","40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0"],"segments.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_pc_1227/segments01/segments.py","2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09"],"post27.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/postjoint_pc_1227/post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],"front28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/front28.py","4f2b4998ba4bcc8adf542cc54d342232ce24ac8df6daa02cbd3b7bd5a6884316"],"admission28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/admission28.py","f21271d1f40c0227b0bace3353a77a05008bc77bf4890f6a71f887094535796c"]}
dst=mt/'speed_root_pc_1228'
ck('separate version unused',os.path.lexists(dst),False)
def once(b,old,new):
    old,new=old.encode(),new.encode()
    ck('source token '+old.decode(),b.count(old),1)
    return b.replace(old,new)
data={}
for name,(path,pin) in inputs.items():
    b=(root/path).read_bytes()
    ck('before '+name,sha(b),pin)
    data[name]=b
base=known('C3183').decode('utf8').splitlines()
ck('working root in extraction program',base[1],'cd /mnt/evo/thsxw/cl1346_pre06_b01')
ck('declared collection roots',base[2].split('ls ')[-1].split(),['run/planted/root/admin','run/blank/root/admin'])
begin=known('C3182').decode('utf8').splitlines()
ck('make and go argument',('$PWD/run' in begin[19], '$PWD/run' in begin[20], '$PWD/run' in begin[22]),(True,True,True))
pri=(rec/'issued_root28.txt').read_bytes()
ck('local configuration record',sha(pri),'694317a7a530521cce7c8bd8f7e874947f6f3324bb1d3dfba30c59b7dc69b586')
ck('all three start scripts use the same base',pri.decode().count("working directory observed [(4, '/mnt/evo/thsxw/cl1346_pre06_b01')]"),3)
ck('all three start script tails are exact',pri.decode().count('exact suffix observed True'),3)
outfiles={n:b for n,b in data.items() if n not in ('segments.py','post27.py')}
sp=data['speed27.py']
for k in ('planted','blank'):
    sp=once(sp,'"/mnt/evo/thsxw/cl1346_pre06_b01/'+k+'/root"','"/mnt/evo/thsxw/cl1346_pre06_b01/run/'+k+'/root"')
outfiles['speed27.py']=sp
new='speed_root_pc_1228'
route=once(data['route28.py'],'MT/"speed_pc_1227"/"speed27.py", "'+sha(data['speed27.py'])+'"','MT/"'+new+'"/"speed27.py", "'+sha(sp)+'"')
outfiles['route28.py']=route
custody=once(data['custody28.py'],'speed_remaining_pc_1228/route28.py',new+'/route28.py')
for k in ('route28.py','speed27.py'):
    custody=once(custody,sha(data[k]),sha(outfiles[k]))
outfiles['custody28.py']=custody
front=once(data['front28.py'],"'speed_remaining_pc_1228'","'"+new+"'")
front=once(front,sha(data['custody28.py']),sha(custody))
outfiles['front28.py']=front
admit=once(data['admission28.py'],sha(data['front28.py']),sha(front))
admit=once(admit,"HERE/'records/origins28.txt'","HERE.parent/'speed_front_continue_pc_1228/records/origins28.txt'")
outfiles['admission28.py']=admit
diff=[]
for n,b in outfiles.items():
    diff.extend(difflib.unified_diff(data[n].decode().splitlines(True),b.decode().splitlines(True),
                fromfile=inputs[n][0],tofile=new+'/'+n,n=1))
dst.mkdir()
dstrec=dst/'records'
dstrec.mkdir()
manifest={}
for n,b in outfiles.items():
    with (dst/n).open('xb') as f:ck(n+' bytes',f.write(b),len(b))
    v=sha((dst/n).read_bytes())
    ck('new '+n,v,sha(b))
    manifest[n]=v
for n,b in [('root_chain28.diff',''.join(diff).encode()),
            ('root_versions28.json',json.dumps(manifest,sort_keys=True,indent=2).encode())]:
    with (dstrec/n).open('xb') as f:ck(n+' bytes',f.write(b),len(b))
    ck(n,sha((dstrec/n).read_bytes()),sha(b))
for n,(p,h) in inputs.items():ck('after '+n,sha((root/p).read_bytes()),h)
ck('after',sha(src.read_bytes()),sys.argv[1])
