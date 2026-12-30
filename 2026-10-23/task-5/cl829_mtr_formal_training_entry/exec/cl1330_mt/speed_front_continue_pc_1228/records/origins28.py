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
def refs(k):
    v=(tc/(k+'.md')).read_text(encoding='utf-8-sig').splitlines()
    return {x.split(' | ')[0]:(root/x.split(' | ')[2][3:],x.split(' | ')[3]) for x in v if x.startswith('C') and ' | sha | T5' in x}
def admin(r,k):
    f,h=r[k];b=f.read_bytes();ck(k+' '+f.name,sha(b),h)
    return b.decode('utf-8-sig').splitlines()
def excerpts(tag,v,rx):
    say('ADMIN',tag)
    for i,l in enumerate(v,1):
        if l.startswith(chr(96)*3+'claims') or l.startswith(chr(96)*3+'access'):break
        if l and re.search(rx,l) and not re.search('private|sealed|^python |受限目录|^SUPERSEDED',l,re.I):say(tag,i,clean(l)[:670])
def clean(s):
    s=re.sub(r'(?i)[a-z0-9]{30,}', '[pin]',s)
    s=re.sub(r'(?i)(?:[a-z]:|T5)?[/\\][^ ，。；\]\)）\n]*?(?:private|restricted|sealed|custody_27|handoff02)[^ ，。；\]\)）\n]*','[protected]',s)
    s=re.sub(r'(?<!\w)[+-]?\d+\.\d+(?:[eE][-+]?\d+)?','[fraction]',s)
    return s
r=refs('DISPATCH_MTR_SPEED_FRONT_PC_20261228')
p=refs('DISPATCH_MTR_SPEED_CUSTODIAN_20261227')
prev=mt/'speed_remaining_pc_1228'
rport={'C1013':(mt/'main_held_pc_1227/receive_after_timeout.py','e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89'),'C920':(root/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')}
orig=mt/'speed_front_pc_1228'
cont='CONTINUE_MTR_BOTH_LOCAL_20261228'
c=refs(cont)

def links(doc):
    lines=doc.read_text(encoding='utf-8-sig').splitlines()
    return {l.split(' | ')[0]:(root/l.split(' | ')[2][3:],l.split(' | ')[3])
            for l in lines if re.match(r'^C\d+ \| (?:sha|exec) \| T5',l)}
q=links(p['C350'][0]);z=links(r['C2703'][0])

w=links(q['C11'][0])

import stat,ast
def unq(pairs):
    obj=dict(pairs)
    if len(obj)!=len(pairs):raise ValueError('duplicate')
    return obj
def wire(d):
    return json.dumps(d,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':')).encode()
def pin(s):return type(s) is str and re.fullmatch('[0-9a-f]{64}',s) is not None
files=set()
def unique(f):
    st=f.lstat()
    ck('regular, no alias '+f.name,(stat.S_ISREG(st.st_mode),st.st_nlink==1,f.resolve()==f,f in files),
       (True,True,True,False))
    files.add(f)
    with f.open('rb') as h:
        before=os.fstat(h.fileno())
        raw=h.read()
        after=os.fstat(h.fileno())
    def ident(t):return (t.st_size,t.st_mtime_ns,t.st_dev,t.st_ino)
    ck('stable '+f.name,ident(st)==ident(before)==ident(after)==ident(f.lstat()) and len(raw)==st.st_size,True)
    return raw
def issue(where,idx):
    f,h=where[idx]
    raw=unique(f)
    ck('issuer pin '+idx,sha(raw)==h,True)
    return raw
def put(filename,obj):
    raw=wire(obj)
    with (rec/filename).open('xb') as fw:ck('stored '+filename,fw.write(raw),len(raw))
    ck('readback '+filename,sha((rec/filename).read_bytes()),sha(raw))
ck('scope before access',sha((rec/'authority_scope28.txt').read_bytes()),'317e792c31a5bc9c313aee79a51e3491756770c2016610b8cf511640b1d72cc3')
for name in ['initial28','schema28','issuer_read28','qualify28','admin_source28','provenance28']:
    f=rec/(name+'.txt')
    say('evidence',name,'observed sha',sha(f.read_bytes()),'expected prior PC evidence')
contract=issue(c,'C3017').decode('utf-8-sig').splitlines()
app=ast.parse(issue(p,'C630').decode('utf8'))
values={v.targets[0].id:ast.literal_eval(v.value) for v in app.body
        if type(v) is ast.Assign and type(v.targets[0]) is ast.Name
        and v.targets[0].id in ('ROOTS','CASES','SEEDS','RUN1')}
roles=values['CASES'];seeds=values['SEEDS']
ck('order',roles,('planted','blank','formal'))
ck('official seed order',seeds,(20261006,20261007,20261008))
ck('run1 cross-reference',p['C92'][1]==values['RUN1'],True)
parts=contract[198].split(' | ')
ck('C3017 line 199 identification', (parts[0],parts[1],Path(parts[2]).name),
   ('C53','sha','planted__root__admin__CHECK_20261006_01.json'))
ck('independent check anchor',pin(parts[3]) and parts[3] in issue(c,'C2895').decode('utf8'),True)
archive=(root/parts[2][3:]).parent
ck('original extracted admin parent',archive==mt/'first_read_pre06/records/site/final',True)
a=issue(w,'C101').decode('utf8').splitlines()
b=issue(w,'C103').decode('utf8').splitlines()
rp=[l.split()[2] for l in a if l.startswith('plan observed ') and len(l.split())==5 and l.split()[2]==l.split()[4]]
op=[l.split()[-1] for l in b if l.startswith('draft for approved shared log only ')]
ck('06 plan plus original readback',len(rp)==len(op)==1 and pin(rp[0]) and rp==op,True)
acl={}
seed_records=[(mt/'run1_1226_pc/records/s06end_fields.json',rp[0]),q['C313'],q['C314']]
for i,((f,h),t) in enumerate(zip(seed_records,seeds)):
    raw=unique(f)
    ck('bound admin registration '+str(t),sha(raw)==h,True)
    v=json.loads(raw,object_pairs_hook=unq)
    if i:ck('registered line '+str(t),v['line_no'],161+i)
    e=v['row'] if i else v
    ck('exit link '+str(t),[e['kind'],e['seed'],e['stage'],e['exit_code'],e['read_again']],
       ['end',t,str(t)+'_01',0,0])
    ck('formal same release '+str(t),e['release_sha256']==values['RUN1'],True)
    ck('recorded hash '+str(t),pin(e['handed_sha256']) and pin(e['start_line_sha256']),True)
    if not i:start=e['start_line_sha256']
    ck('same start '+str(t),e['start_line_sha256']==start,True)
    acl[str(t)]=e['handed_sha256']
ck('seed-distinct formal hands',len(set(acl.values())),3)
put('formal_links28.json',dict(role='formal',release=values['RUN1'],hands=acl,
                              source=['C11.C101+C103','C350.C313','C350.C314']))
arms=['F_statistics','F_acted','F_product']
for pos,role in enumerate(roles[:2]):
    t=seeds[0]
    name=role+'__root__admin__HANDED_20261006.json'
    f=archive/name
    raw=unique(f)
    x=json.loads(raw,object_pairs_hook=unq)
    d0=x['handed']
    ck(role+' closed',[x['seed'],d0['seed'],x['acceptance'],x['judged'],x['open'],x['differs'],x['closed']],
       [t,t,0,'none',[],[],'by the process of the read'])
    ck(role+' administrative release and index',pin(x['release']) and pin(d0['index'])
       and x['release']!=values['RUN1'],True)
    if not pos:base_index=d0['index'];first=x['release']
    ck(role+' fixed index',d0['index']==base_index,True)
    if pos:ck('separate rehearsal releases',x['release']!=first,True)
    dirs=x['folders']
    ck(role+' distinct directories',bool(dirs) and len(set(dirs))==len(dirs),True)
    root0=values['ROOTS'][pos]+'/records_%d/'%t
    stage=re.fullmatch(re.escape(root0)+r'stage_(0[1-9]|[1-9][0-9]+)',dirs[0])
    ck(role+' approved stage',stage is not None,True)
    suffix='' if stage[1]=='01' else '_of_'+stage[1]
    ck(role+' same-stage finish',all(re.fullmatch(re.escape(root0)+r'finish_(0[1-9]|[1-9][0-9]+)'+suffix,n) for n in dirs[1:]),True)
    rows=d0['receipts']
    ck(role+' F reference',pin(rows['F']),True)
    members={}
    for arm in arms:
        names=[key for key in rows if key==arm or key.startswith(arm+'_')]
        ck(role+' legal versions '+arm,bool(names) and all(re.fullmatch(arm+r'(?:_(?:[2-9]|[1-9][0-9]+))?',n) and pin(rows[n]) for n in names),True)
        last=max(names,key=lambda key:(len(key),key))
        members[arm]=dict(name=last,sha256=rows[last])
        say(role,'observed latest',last,'expected maximum by (name length,name) in receipt')
    say(role,'observed location count',len(dirs),'expected one for direct ownership, multiple requires independent members')
    result=dict(role=role,release=x['release'],index=d0['index'],seed=t,
                hand=sha(raw),folder_commitment=sha(wire(dirs)),directory_count=len(dirs),
                members=members,check=parts[3] if pos==0 else None,
                owner_status='unique-scope' if len(dirs)==1 else 'independent-positions-required')
    put(role+'_links28.json',result)
say('original administrative inputs',sorted(f.name for f in files))
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
