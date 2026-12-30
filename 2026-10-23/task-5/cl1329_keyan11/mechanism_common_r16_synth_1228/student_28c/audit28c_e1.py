# -*- coding: utf-8 -*-
from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import ast,re
historical=[["前提0","T5\\cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md","12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d"],
["前提0","T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.txt","b363e19dac743b8636aa6e1ed9826af70551a0a60ea040253d9d56ca1a0e8a51"],
["前提0","T5\\cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],
["工具","T5\\cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
["前提1,2,3","T5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],
["前提0","T5\\cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES_2.txt","67e0d7dfcb7715bbca183bcd62c2c340880c590f858e6a301082b1884bff4d19"],
["前提1","T5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"],
["前提0","T5\\cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE_2.txt","e4663a781b901d67d912201393b9bcbcae95a990be70c26bdead8edcd4a28d60"],
["前提2","T5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],
["背景","T5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md","a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6"],
["前提1,2,3","T5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],
["背景","T5\\cl_mainline_coord_resume_20261226\\takeover\\records/owner_r16_decisions_28.json","bc7068e34aa62d1fdfbd29c9e7fc2b2465c4d232e3100be91667532bed7aa41d"],
["前提0","T5\\cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md","a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b"],
["前提0","T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.txt","6f86d153b9863742abc0a16bd24df571361928c950e37106b2e0189234b25b1f"],
["背景","T5\\cl1329_keyan11\\mechanism_common_r16_synth_1228\\HANDOFF_R16_READBACK_28B.md","86b3d938cb804694a9056680b9b2d4c5aa17379eceec990539fdf56c2db6f402"],
["背景","T5\\cl1329_keyan11\\mechanism_common_r16_synth_1228\\CLAIMS_HANDOFF_R16_READBACK_28B.txt","95889251ba879b5a09e03d12553b38524dd509b5a422d328935b8f57456bb3af"],
["前提1,2,3","T5\\cl_mainline_coord_resume_20261226\\takeover\\records/owner_student28c.json","adab2c06d40894fcbafee094fbebea9d6fa01a2a7df4236568082bbe9446245a"],
["工具","T5\\cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
["工具","home/.codex/skills/research-core/SKILL.md","2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"],
["工具","home/.codex/skills/research-analysis/SKILL.md","c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"],
["前提1","T5/cl1329_keyan11/da29/r2/collect_01/fit29/cl298_core.py","9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"],
["前提1","T5/cl1329_keyan11/da29/r2/collect_01/fit29/cl259_core.py","cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae"],
["前提1","T5/cl1329_keyan11/da29/r2/collect_01/fit29/cl253_core.py","b257d36d25b39739ec431b0573a8361c1cda4973c1afdbfe819011e1c58d44ed"],
["前提1","T5/cl1329_keyan11/da29/r2/collect_01/fit29/cl244_core.py","97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c"],
["工具","T5/cl958_reviewer_tools_v6/r3/commit_gate.py","784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"],
["工具","T5/cl958_reviewer_tools_v6/r3/review_rules.py","1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"]]
local=[["前提0","start28c.py","cd43b1598dc554e4af2c3fefe5ca103303a8f030993cbe891a80933617d4126e"],
["前提0","scope28c.py","407c4b774a13c9ab9601951364e5fae631de5ba2278efcc95c84bcd09a38b4ba"],
["前提1","grid28c.py","9397cbdb582bdfa246de68b122f9e90acaf72ceed44cff31206801e028441b12"],
["工具","gate28c.py","fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8"],
["前提1","before28c.py","2a612030c412abed3869316bf4aced2262db484b28e621a3096ec71192a1fbd7"],
["前提0","records/start28c.txt","5b2badb0b0f2c5b125181536cf5a9b74a1a70dd605371c30ed6f7215b1d2ae72"],
["前提0","records/scope28c.txt","10ad42ba70413414f17cd4ab026526fdd6e178ced4c605fb9aae0e74ad2bdf60"],
["前提1","records/grid28c.txt","ae1642ba31fbce0192884e1a815d2cca3df4161ad14cdd689da3811845a36d61"],
["前提1","records/before28c.txt","74933600cb307186c88a7e2bd2c4da404ebbb7f111aa0f648d914104f1cc56ed"],
["前提1","records/pins28c.json","c406a091567a3de680ad943222b1bbc560a3d131f02b55e920bac7dc253b20ea"],
["工具","records/commands28c.txt","0d8e843a00026816635691ea2dc2ab7e6633c4ed2b9044386abcf537a29ac2c0"],
["前提1","sample28c.py","19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365"],
["前提1","student28c.py","e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"],
["前提1,2,3","check28c.py","56bb667cf512a0f030900c4a9173f78d75c3dd3907dbb63f2c611e09ebe334b3"],
["前提1,2,3","run28c.py","3f9317482255ece0fb6b71f9e0860e4c5c5b529425bede9ceed924e30c28f7df"],
["前提1","records/sample28c.npz","8a8cb70effab3fb41072f3a56aee9c5a88a6705d0d204af5f2ca1942c622d657"],
["前提1","records/sample28c.txt","1fbeede3f3ba5513393f796675f06a0892fb3007483b91627d0c98095b0bcabc"],
["前提1","PLAN_STUDENT_28C.md","7f532855ce892393ea33690bf8573b48138a4d97a5a01950d92eb56096d7935f"],
["前提1","CLAIMS_PLAN_STUDENT_28C.txt","ea91bbb1b4615aa69b03004ae313dcc169b96c6669b713be2c4a8d4bcb1eb91b"],
["前提1","records/gate_plan28c.txt","c3b697bcb3fd447747ece1b2052f958d2a4088d7e761b0710c3f94d5c2288c6c"]]
print('CODEx 28C visible commands + invocation transcripts. Premise numbers follow handoff sections. Prior reads indexed, not reopened.')
for role,path,recorded in historical:print(role,'read/index',path,'recorded',recorded)
for role,path,h in local:
    ck(role+' created/bound '+path,hashlib.sha256((D/path).read_bytes()).hexdigest(),h)
log=read(R/'run28c.txt','69761f61972aa408da1c8c846af898808087271c1db57c5dda2e50ced82ab729')
print('前提2,3 stream',R/'run28c.txt')
ck('exit line',log[-1],'exit observed 0 expected 0')
ck('markers',tuple(sum(row.startswith(s) for row in log) for s in ('START ','ENGINEERING_CASES_DONE ','fold finished ','trace ','archive ','CONTROL ','WORLD_DONE ','ENGINEERING END ')),(1,1,45,9,12,1,3,1))
print('UTC markers as recorded')
for i,row in enumerate(log,1):
    if row.startswith(('START ','ENGINEERING_CASES_DONE ','CONTROL ','WORLD_DONE ','ENGINEERING END ','exit observed ')):
        print(i,row)
    if row.startswith(('archive ','trace ')):
        _,name,h=row.split()
        ck('safe local basename',Path(name).name,name)
        ck('前提2,3 output '+name,hashlib.sha256((R/name).read_bytes()).hexdigest(),h)
    if row.startswith('result digest '):
        ck('前提2,3 result28c.json',hashlib.sha256((R/'result28c.json').read_bytes()).hexdigest(),row.split()[-1])
print('工具 audit28c.py, records/audit28c.txt; final tail as annotated in command transcript')
commands=(R/'commands28c.txt').read_text(encoding='utf-8-sig')
print('SOURCE records/commands28c.txt; visible templates, earlier reads grouped, final gate planned separately')
danger=re.compile(r'(?:^|[|&;\s])(?:Remove-Item|Move-Item|Clear-Content|Stop-Process|Start-Process|Set-Content|Out-File|rm|rmdir|del|erase|mv|kill|ssh|scp|curl|sudo|git\s+(?:push|reset|clean))(?:\s|$)',re.I)
hits=[(i,m.group(0)) for i,row in enumerate(commands.splitlines(),1) for m in danger.finditer(row)]
ck('tool template destructive/remote/overwrite verb matches',hits,[])
print('commands use CreateNew, Test-Path then Add File. No follow-up commands in empty stream reads.')
writes=[];bad=[];external=[]
for _,name,_ in local:
    if not name.endswith('.py'):continue
    node=ast.parse((D/name).read_text(encoding='utf-8-sig'))
    for call in ast.walk(node):
        if not isinstance(call,ast.Call):continue
        op=ast.unparse(call.func)
        short=op.split('.')[-1]
        if short in {'unlink','remove','rmdir','rmtree','rename','replace','truncate','kill','popen','system','write_text','write_bytes','connect','sendto','urlopen','exec','eval'}:bad.append((name,call.lineno,op))
        if short=='open':
            mode=ast.unparse(call.args[0]) if call.args else 'default'
            writes.append((name,call.lineno,op,mode))
            if mode.strip("'") not in ('x','xb','r','rb','default'):bad.append((name,call.lineno,op))
        if short in ('run','Popen','check_output','check_call'):external.append((name,call.lineno,ast.unparse(call)))
        if short in ('savez','dump','write'):print('inspect file-handle write',name,call.lineno,op)
print('direct opens',writes)
print('external calls',external)
ck('expected gate subprocess only',[a[0] for a in external],['gate28c.py'])
ck('direct destructive, overwrite, network call candidates',bad,[])
print('Coverage: 28C only. No SSH commands or remote logs. No absent prerequisite for this synthetic task. Actual-domain inputs out of scope.')
print('Uncovered: transcript beyond visible calls, shell internals, imported packages, dynamic dispatch, OS and original v6 internals. No other sessions searched.')
print('RESULT: PASS')
