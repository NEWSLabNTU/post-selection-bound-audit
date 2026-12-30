from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'PREP_CARDS_AND_NONLABEL_ID_20261227.md','7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2','c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22')
import re,json
pins={k:(T/path[3:],h) for k,_,path,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}
def checked(k):
    path,h=pins[k]
    ck('present '+k,path.is_file(),True)
    data=path.read_bytes()
    ck(k+' identity',hashlib.sha256(data).hexdigest(),h)
    return data.decode('utf-8-sig').splitlines()
log=Path('C:/Users/12254/.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl')

for k in ('C13','C1930','C1996','C2002','C2003','C2008','C1925','C1816','C2010'):
    rr=checked(k)
    lines=[i for i,s in enumerate(rr,1) if re.search(r'(?<![A-Za-z0-9])243(?![A-Za-z0-9])',s)]
    print(k,'literal 243 lines, not authority by itself:',lines)
print('Current thread only. Earlier direct user directions or incoming administrative orders. No tool results or assistant notes.')
print('source',log)
host=re.compile(r'(?<![A-Za-z0-9])243(?![A-Za-z0-9])')
with log.open('rb') as f:
    for i,b in enumerate(f,1):
        if i>100751:break
        if b'243' not in b:continue
        x=json.loads(b)
        p=x.get('payload',{})
        if p.get('type') not in ('message','user_message') or (p.get('type')=='message' and p.get('role') not in ('user','codex_app')): continue
        if p.get('type')=='user_message':
            msg=p.get('message','')
        else:msg='\n'.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
        if not host.search(msg) or '<environment_context>' in msg:continue
        for ln in re.split(r'[。\n]',msg):
            if not host.search(ln) or re.search(r'私件|受限|封存|真值|标签|Dense|trace.cuts|MTR|holdout|逐窗|secret|密码',ln,re.I):continue
            if not re.search(r'允许|禁|授权|停止|归还|回收|只读|同意|占用|不再|撤|拒|断开|停用|无权|卡盘|可用|清点|状态|不用|不接|不要|无许可|禁用|退还',ln):continue
            j=host.search(ln).start()
            s=ln[max(0,j-45):j+77]
            print('admin lead only',i,x.get('timestamp','')[:10],re.sub(r'[\w.-]*[\\/][^ \u4e00-\u9fff]+|[a-f0-9]{8,}', '<omitted>',s))
print('End: prior user/admin scope only, no reconstruction of current availability or host access.')
