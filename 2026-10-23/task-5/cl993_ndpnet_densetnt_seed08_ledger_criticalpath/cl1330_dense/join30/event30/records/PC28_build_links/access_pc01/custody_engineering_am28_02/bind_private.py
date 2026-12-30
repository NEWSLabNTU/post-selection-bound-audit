from pathlib import Path
import os,sys,re,json,stat,hashlib
base=Path.cwd().resolve()
desk=Path(__file__).resolve().parent
rec=desk/'records'
work=desk.parent.parent
adm=base/'cl_mainline_coord_resume_20261226/takeover'
evidence=base/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/evidence_link_pc_1228/access_note_28_01/records/attest.post'
name='DENSE241_CUSTODY_ENGINEERING_AM28'
mandate=adm/(name+'.md')
claims=adm/('CLAIMS_'+name+'.txt')
owner=adm/'records/owner_oldfour28.json'
mandate_hash='3fd5e56620ec0c077bb74a15869ddff5327dc1a43b00f66895f6704fa48d8903'
claims_hash='1c6fc26b9c32c251b89a040951b1ec55e42a9a0067baf48fb03c337fb2821748'
owner_hash='9b64fad55d3b78f57c985f11c4c62bcf8244a422444e26fe84ea91c1ace876cb'
admin_hash='100300c7eaa6167fad7af02e15a66c65f893569e2e1c9e7da33a2b7a8cf54c8c'
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(prop,obs,exp):
    print(prop,'observed=',obs,'expected=',exp,flush=True)
    if obs!=exp:
        print('ADMIN HOLD',prop,flush=True)
        raise SystemExit(2)
def pinned(prop,p,h):
    st=p.lstat()
    ck(prop+' identity',p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and not (getattr(st,'st_file_attributes',0)&1024),True)
    b=p.read_bytes()
    ck(prop+' bytes',sha(b),h)
    return b
def header():
    r=pinned('release receipt',claims,claims_hash).decode('utf-8-sig').splitlines()
    ck('result',r[-1],'RESULT: PASS')
    ck('receipt to release',r[1],'draft sha256 after fill: '+mandate_hash)
    d=pinned('release',mandate,mandate_hash).decode('utf-8-sig')
    o=pinned('owner scope',owner,owner_hash).decode('utf-8-sig')
    a=pinned('delegation',adm/'records/ENGINEERING_DELEGATION_AM28.json','4dc5c17e70a0470d47ef1c649508d2012c2c484194002c22851cf72e276455f4').decode('utf-8-sig')
    return d,r,o,a
def manifest(doc):
    d={}
    for l in doc.splitlines():
        if re.match(r'^C[0-9]+ \| (sha|exec) \| ',l):
            n,k,v,h=l.split(' | ')
            q=int(n[1:])
            ck('no duplicate '+n,q not in d,True)
            d[q]=(k,v,h)
    return d
def loc(s):
    p=base/Path(s).relative_to('T5')
    ck('relative reference',p.is_relative_to(base) and '..' not in p.parts,True)
    return p

import types,ast
def module(path,expected):
    body=pinned(path.name,path,expected)
    m=types.ModuleType(path.stem)
    m.__file__=str(path)
    exec(compile(body,str(path),'exec'),m.__dict__)
    return m
d,r,o,a=header()
c=manifest(d)
g=module(desk.parent/'custody_engineering_am28_01'/'custody28.py','e125f67df87235188fff5943fcf7b48996c053e0676693d7d60acf985cdfed88')
src=pinned('C1925',loc(c[1925][1]),g.WRAPPER)
def program(n):return module(loc(c[n][1]),c[n][2])
def tag():return desk/'auditB'


first=desk.parent/'custody_engineering_am28_01'
ident='DENSE_ACK28_PRIVATE_B'
remedy=adm/'DENSE241_PC_REGISTER_PARENT_AM28.md'
rem_receipt=adm/'CLAIMS_DENSE241_PC_REGISTER_PARENT_AM28.txt'
ph='e7b0c06764150996a7beb50645a71be3b55017aa53f45111a1fb5e9ef6ab5368'
rh='8a5b9e7779c7f464a9865b3d27bbd0cad9b7c8afadfc5e999edf03222cf55806'
amend=manifest(pinned('parent order',remedy,ph).decode('utf-8-sig'))
ck('order receipt',pinned('parent receipt',rem_receipt,rh).decode('utf-8-sig').splitlines()[-1],'RESULT: PASS')
previous_doc=desk.parent/'DENSE_ACK28_ACCESS.md'
previous=pinned('original access',previous_doc,'cdd9782f60f410f25b4a792e49927e27b28d397402e407bc16f7f21107e5004c').decode('utf8')
pr=desk.parent/'CLAIMS_DENSE_ACK28_ACCESS.txt'
ck('original receipt',pinned('accepted list',pr,'63199ca1432e35bbd4192899d799ae12565f44e237932da437e41c18bd33e0eb').decode('utf8').splitlines()[-1],'RESULT: PASS')
prior=manifest(previous)
ck('prior count',len(prior),20)
ck('original request',prior[3263][2],g.REQUEST)
ck('original wrapper',prior[1925][2],g.WRAPPER)
C=dict(prior)
C[1925]=('sha',*prior[1925][1:])
for source in (amend,c):
    for n in (52,59,80,82,83,84,3326,3379):
        if n in source:
            if n in C:ck('shared C'+str(n),C[n]==source[n],True)
            C[n]=source[n]
def path(p):return str(Path('T5')/p.relative_to(base))
def ref(n,p,k='sha',h=None):
    ck('new id '+str(n),n not in C,True)
    C[n]=(k,path(p),sha(p.read_bytes()) if h is None else h)
ref(5710,tag()/'ssh_log.py','exec',g.WRAPPER)
ref(5711,first/'custody28.py','exec','e125f67df87235188fff5943fcf7b48996c053e0676693d7d60acf985cdfed88')
ref(5712,desk/'join.py','exec','06c0cc5bcce981ea425256ae422844b4a6394993698810bad01dc831baf3e634')
for n,p in enumerate((remedy,rem_receipt,previous_doc,pr,rec/'initial.anchor',tag()/'binding.json',
       first/'records/setup.post',rec/'cause.post',rec/'parent.diff',rec/'static.post',rec/'setup_r2.post',rec/'fixture.post',
       desk/'fixture.plan',desk/'fixture.py',desk/'simchild_win.py',desk/'setup_r2.py',first/'records/chain.post',desk/'reason.txt'),5720):
    ref(n,p)
for task in ('step0','cause','static','setup_r2','fixture'):
    raw=(rec/(task+'.post')).read_text(encoding='utf8')
    ck(task+' return',raw.splitlines()[0],'script_plan_same=True rc=0')
    ck(task+' identity',(rec/(task+'.pre')).read_text(encoding='utf8').splitlines()==[sha((desk/(task+ext)).read_bytes()) for ext in ('.py','.plan')],True)
ck('active instance alias',ident!=g.DOMAIN,True)
with g.Locked(work) as lock:
    lock.chain(rec)
    lock.chain(work/'records')
    anchor=lock.read(rec/'initial.anchor',64).decode('ascii')
    role=g.validate_domain(lock,tag(),ident,g.REQUEST,anchor)
    ck('active instance and full wrapper',role['wrapper']==g.WRAPPER and role['request']==g.REQUEST and role['domain']==ident,True)
    ck('original and current bytes',src==lock.read(tag()/'ssh_log.py',65536),True)
    for leaf in ('spent','local','out','err','status'):
        ck('no live '+leaf,os.path.lexists(work/'records'/('ACK28.'+leaf)),False)
    ck('no first auxiliary side effect',os.path.lexists(first/'records/initial.anchor'),False)
fence=chr(96)*3
old=previous.split(fence+'access\n')[1].split(fence,1)[0].splitlines()
ck('previous extent',len(old),82)
old_wrapper=prior[1925][1]
old_log=path(loc(old_wrapper).parent/'ssh_log')
new_log=path(tag()/'ssh_log')
new=[]
for line in old:
    rule,comment=line.split(' # ',1)
    op,h,p=rule.split(' | ')
    if h=='pc' and (p==old_wrapper or p==old_log or p.startswith(old_log+'\\')):
        p=C[5710][1] if p==old_wrapper else new_log+p[len(old_log):]
        comment=comment.replace('[C1925]','[C5710]')
    new.append(' | '.join((op,h,p))+' # '+comment)
ck('no shared reads or writes',any(old_log in row or old_wrapper in row for row in new),False)
ck('unchanged site set',[row for row in new if ' | 241 | ' in row]==[row for row in old if ' | 241 | ' in row],True)
ck('five original run bindings',sum(line.startswith('RUN | ') for line in new),5)
for n in (5711,5712):
    for op in ('RUN','READ','CHECK'):
        new.append(f'{op} | pc | {C[n][1]} # custodian controls [C{n}]')
for n in (5720,5721,5722,5723,5724,5725):
    new.append(f'CHECK | pc | {C[n][1]} # administrative binding [C{n}]')
for p in (*reversed((tag()/'ssh_log').parents),tag()/'ssh_log',work/'records',rec):
    new.append('CHECK | pc | '+str(p)+' # handle identity and ACL metadata, no listing [C5711]')
new.extend(['READ | pc | '+new_log+'\\index.jsonl # same instance full single row [C5711]',
            'READ | pc | '+new_log+'\\{new_n}_{host}\\request.txt # same new local request transcript [C5711]',
            'WRITE | pc | '+path(tag()/'link.json')+' # new permanent joint identity [C5711]',
            'READ | pc | '+path(tag()/'link.json')+' # verify joint identity [C5711]',
            'FORBID | pc | '+old_log+' # shared log excluded [C82]'])
for leaf in ('spent','local','out','err','status'):
    new.append('READ | pc | '+path(work/'records'/('ACK28.'+leaf))+' # own new receipt readback [C5711]')
ck('current executable closure',sorted(line.split(' | ')[2].split(' # ')[0] for line in new if line.startswith('RUN | '))==sorted(row[1] for row in C.values() if row[0]=='exec'),True)
ck('station entries unchanged',sum(' | 241 | ' in row for row in new),sum(' | 241 | ' in row for row in old))
prose="""# 原岗专属日志实例与历史确认的访问清单 [C82][C5720]
Tier 1 - 第 07 版和纪律 v4 下本地保管工程验收及将来调用界面 [C13][C27][C1800][C82][C5720]
Action: none

适用原单的未核历史确认，旧时段已交还，原放行单停用，现令只处置本机登记顺序，本件不放行 [C13][C52][C59][C80][C82][C83][C84][C3079][C3088][C3089][C5720][C5721]。
原岗首拒留存，原因是首个句柄上下文写本次辅助锚前未登记其父，第二个上下文的登记无法前移生效 [C84][C5726][C5727]。
独立新位置先登记，原保护及原验收判据不变，保留原拒对象不用 [C5711][C5728][C5729][C5730][C5735][C5737]。
保管人持有全路径分量句柄，不共享删除，核非重定向、稳定身份、私域起点及以下属主与独享继承、上级无普通账户删除子项权限，外侧祖先未改权，关柄后不承诺外侧名字不可更动，重新进入须核原身份链 [C5711][C5724][C5725][C5730][C5736]。
原始五件为同字节独立包装实例、保留原请求、原受理、原端口和原验收，另两件负责本机保持句柄及关联核回，不改变原命令或传输范围 [C1925][C5710][C3263][C3233][C3234][C3232][C5711][C5712]。
按原 4982 字节请求首句帮助检查，前台禁卡，固定身份、目录与三颗 06、07、08 已有 ack-sent 逐一只读，首错停止，其后未核，不旁读、重发、重算或开其他研究件 [C3155][C3231][C3246][C3263][C3284][C4501][C4502]。
站端路径和读取规则全部沿用原表，守卫常量是包装器源码比对字符串，不为对应位置增权 [C1925][C5710][C5722][C5723]。
原独占登记与核退链仍用原号，前台外层与内层均实退 0 且原号请求、转录、双流、认证和回读皆符才受理，异常或不明即停锁，外报状态及未核项 [C3191][C3232][C3233][C3234][C3279][C3280][C3326][C5711][C5712]。
日志按 DENSE241_ACK28_01、DENSE_ACK28_PRIVATE_B 和原包装器在此独立域实际返回的内部编号三者关联，统筹与保管端对应登记，原始请求、双流、元数据、完整索引及本域关联凭据保留，编号占位只代表这次新号，不使用旧的共享总账和号源 [C82][C1925][C3379][C5710][C5711][C5712][C5725]。
替身获原样件本地子程序与包装器实际退出，并读回全索引和关联，过宽授权、未登记和重号均拒，未证明网络或站端当前存在性 [C5731][C5732][C5733][C5734]。
新实发前独立核统筹新原令与回执、原岗身份、时段、未撤回、未用、无并发、五件及两件控制程序的全摘要和私域绑定，release_lookup 逐项核原号、范围、原承诺 C3088、原请求 C3263，核齐才返新实发令全摘要，禁自签与复用 [C52][C82][C3088][C3233][C3234][C3263][C3326][C5711][C5712][C5720]。
SUPERSEDED-OK ssh_log.py 原 C1925 作字节来源，C5710 是指定受托的同字节专属实例，不采用其他同名前缀包装器 [C82][C1925][C5710]。
"""
lines=[f'C{n} | {k} | {p} | {h}' for n,(k,p,h) in C.items()]
raw=(prose+'\n'+fence+'access\n'+'\n'.join(new)+'\n'+fence+'\n\n'+fence+'claims\n'+'\n'.join(lines)+'\n'+fence+'\n').encode('utf8')
with (desk/'PRIVATE_EXEC_B.md').open('xb') as out:out.write(raw)
print('ADMIN access',len(new),'claims',len(lines),'exec',sum(v[0]=='exec' for v in C.values()))
print('DRAFT',sha(raw))
