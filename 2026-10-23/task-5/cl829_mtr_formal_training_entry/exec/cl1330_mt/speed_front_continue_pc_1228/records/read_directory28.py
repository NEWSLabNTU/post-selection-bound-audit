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


o=["MT241_PLANTED_DIRECTORY_DIAG_PC_20261228","23473ef06904ccb67def52f1ee30da4af10534acce1a62307b4aba97adf88e82","9f8a7dc4b57bc56af3a7686be4e8b844e8a27728a1fc012101c65348c8b48389"]
ds=order(*o)
tab={p[0]:(root/p[2][3:],p[3]) for p in (l.split(' | ') for l in ds) if len(p)==4 and p[1]=='sha' and p[2].startswith('T5'+chr(92))}
def known(k):
    f,h=tab[k]
    raw=f.read_bytes()
    ck(k+' '+f.name,sha(raw),h)
    return raw

import ast,stat
from itertools import zip_longest
def split_diff(a,b):
    return next((i for i,p in enumerate(zip_longest(a,b)) if p[0]!=p[1]),None)
ordinal=r'(0[1-9]|[1-9][0-9]+)'
def evaluate(path,batch,seed,kind='stage',suffix=''):
    recname='records_%d'%seed
    root0=batch+'/'+recname+'/'
    name_pattern=kind+'_'+ordinal+suffix
    match=re.fullmatch(re.escape(root0)+name_pattern,path)
    # Preserve all empty tokens and every character. A field comparison never admits a path.
    parts=path.rsplit('/',2)
    b,s,n=parts if len(parts)==3 else (None,None,None)
    rx=rf'{name_pattern}'
    name_ok=n is not None and re.fullmatch(rx,n) is not None
    off=[i for i,c in enumerate(path) if c=='/']
    need=[i for i,c in enumerate(root0) if c=='/']
    literal=root0+kind+'_'
    d=split_diff(path[:len(literal)],literal)
    if d is None and match is None:
        digits=path[len(literal):]
        i=0
        while i<len(digits) and '0'<=digits[i]<='9':i+=1
        if not i:d=len(literal)
        elif i<2 or digits[:2]=='00':d=len(literal)+1
        elif digits[0]=='0' and i>2:d=len(literal)+2
        else:
            delta=split_diff(digits[i:],suffix)
            if delta is not None:d=len(literal)+i+delta
    return dict(raw=path,root_observed=b,root_expected=batch,root_ok=b==batch,
                seed_observed=s,seed_expected=recname,seed_ok=s==recname,
                name_observed=n,name_expected=rx,name_ok=name_ok,
                separators_observed=off,separators_expected=need,separators_ok=off==need,
                root_first_difference_0=split_diff(b,batch) if b is not None else None,
                first_difference_0=d,exact=match is not None)
def no_duplicates(items):
    d=dict(items)
    if len(d)!=len(items):raise ValueError('duplicate field')
    return d
def fileid(st):
    return st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns
ck('predeclared scope',sha((rec/'range_directory28.txt').read_bytes()),sys.argv[2])
ck('source trace',sha((rec/'directory_source28.txt').read_bytes()),'3f17648bb88008a905900e4e7967d7798cbe95092f7f28fb419c195aaf670dd4')
prior=known('C3092').decode('utf-8-sig').splitlines()
script=known('C3094').decode('utf-8-sig').splitlines()
scope=known('C3096')
for k in ('C3102','C3098','C3100'):known(k)
a=ast.parse(known('C3101').decode('utf-8-sig'))
v={x.targets[0].id:ast.literal_eval(x.value) for x in a.body if isinstance(x,ast.Assign)
   and isinstance(x.targets[0],ast.Name) and x.targets[0].id in ('ROOTS','SEEDS','CASES')}
role=v['CASES'][0]
seed=v['SEEDS'][0]
batch=v['ROOTS'][0]
ck('role and seed',(role,seed),('planted',20261006))
ck('unchanged first regex',script[151].strip(),r"stage=re.fullmatch(re.escape(root0)+r'stage_(0[1-9]|[1-9][0-9]+)',dirs[0])")
ck('historical refusal retained',prior[63],'planted approved stage observed False expected True')
for path,expected,where in [('/pc/case/records_20261006/stage_01',True,None),('/pc/casX/records_20261006/stage_01',False,7)]:
    x=evaluate(path,'/pc/case',seed)
    ck('synthetic exact,offset,seed,name,separators',(x['exact'],x['first_difference_0'],x['seed_ok'],x['name_ok'],x['separators_ok']),(expected,where,True,True,True))
anchor=known('C3017').decode('utf-8-sig').splitlines()[198].split(' | ')
ck('original location source',(anchor[0],anchor[1],Path(anchor[2]).name),('C53','sha','planted__root__admin__CHECK_20261006_01.json'))
base=(root/anchor[2][3:]).parent
ck('same administrative location',base==mt/'first_read_pre06/records/site/final',True)
name=role+'__root__admin__HANDED_20261006.json'
f=base/name
ck('prior source and stable read',all(s in prior for s in ['regular, no alias '+name+' observed (True, True, True, False) expected (True, True, True, False)','stable '+name+' observed True expected True']),True)
st=f.lstat()
ck('original address and permission',(stat.S_ISREG(st.st_mode),st.st_nlink,f.resolve(strict=True)==f,os.access(f,os.R_OK)),(True,1,True,True))
ck('no intervening modification indicated',st.st_mtime_ns<=tab['C3092'][0].stat().st_mtime_ns,True)
destination=rec/'admin_directory_original28.json'
ck('diagnostic destination unused',destination.exists(),False)
with f.open('rb') as fd:
    before=os.fstat(fd.fileno())
    raw=fd.read()
    after=os.fstat(fd.fileno())
ck('same file throughout',fileid(before)==fileid(st)==fileid(after)==fileid(f.lstat()) and len(raw)==st.st_size,True)
obj=json.loads(raw,object_pairs_hook=no_duplicates)
dirs=obj['folders']
evidence=dict(file=name,identity=fileid(st),sha256=sha(raw),role=role,seed=obj['seed'],
              nested_seed=obj['handed']['seed'],release=obj['release'],index=obj['handed']['index'],folders=dirs)
ck('batch and directories',(obj['seed'],obj['handed']['seed'],type(dirs) is list and bool(dirs) and all(type(t) is str for t in dirs)),(seed,seed,True))
first=evaluate(dirs[0],batch,seed)
obs=[first]
for path in dirs[1:]:
    if first['name_ok']:
        number=first['name_observed'].split('_')[1]
        obs.append(evaluate(path,batch,seed,'finish','' if number=='01' else '_of_'+number))
    else:
        obs.append(dict(raw=path,diagnostic='no stage ordinal independently parseable',exact=None))
evidence['raw_field_breakdown']=obs
with destination.open('xb') as fp:
    blob=json.dumps(evidence,ensure_ascii=True,allow_nan=False,indent=2).encode()
    ck('dedicated local evidence bytes complete',fp.write(blob)==len(blob),True)
ck('local projection stored exactly',destination.read_bytes()==blob,True)
say('once only administrative copy; current SHA identifies this read, no retrospective pin')
for i,item in enumerate(obs):
    for k in ['root_ok','seed_ok','name_ok','separators_ok','first_difference_0','exact']:
        say('directory',i,k,'observed',item.get(k,'undetermined'),'expected',None if k=='first_difference_0' else True)
    if item.get('root_observed') is not None:
        u,w=item['root_observed'].split('/'),batch.split('/')
        say('directory',i,'root components including initial empty observed',len(u),'expected',len(w),
            'different raw positions zero based',[m for m,(c,d) in enumerate(zip_longest(u,w)) if c!=d])
say('current disposition observed HOLD expected HOLD regardless of diagnosis; no authorization')
ck('after',sha(src.read_bytes()),sys.argv[1])
say('END DIAGNOSIS ONLY')
