from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
refs={"1600":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.md","7f54cebf3f29518129dc5858bf6470afe6c4fe7c18240ffbfe0051152b10ac64"],"1601":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.txt","d0004ec0b2e52cf6a803eca21801371c53f8fea4480c984c09bc913df38c9f32"],"1644":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\mock_visit.py","b76a1e8bf323dba627907df5f32a169f16816907e05f0bdf39f66be61882416c"],"1674":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\resource27.py","a7c122b5ea46ef9d3c60cadb0d36d33d08bfb18fa3e86c1386ec49f9e978f9ea"],"1675":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],"1676":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract_resource.json","f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b"],"1677":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resource.py","7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4"],"1681":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\mock_resource.py","bf4c0f97d4751207f295d17aea64e87a418fab0a463b44eb1362e6c27a2a5ac6"],"1682":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_resource.py","c519f0fffc2253749d0ea96f113d2db98386730352e847bc276f9593214fb2cb"],"1683":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\PLAN_RESOURCE_27.md","f9afe3ccb9eecb81dbbf2ecdfc10201f9d6957f3fc1119ec1bb43b46c3561cb2"],"1684":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_PLAN_RESOURCE_27.txt","c8267d3db57ca03bbdf6653665f5ca25060d2d3cef12ead7b61c2fd0abb7acee"],"1686":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_resource.txt","68a5df36ecbdaad50f855dd62f1b01d8ef0a7c67cb45b3389c8aaa9ab993fd0f"],"1688":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_raw.txt","5033d5b6b32f51e4ad6fc5c5b86e60590fa72f96338ca58f9d494e818aae2298"],"1691":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\scan_resource_raw.txt","d5fcd10a0b33387344c1dff97544718ab157dc6bbf7c0724cfcc115cba784f52"],"1693":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\scan_bytes.txt","dd9b4cfc322d6c09403ab0317d4784413255e9d3a10d664b018d74ba08c2c3d9"],"1694":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_cause.txt","9f38cdbc212bc15c9d99323e7b3c0344019e0b8cdc094afad03e7c3049a59f02"],"1695":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\bind_resource_fixture.py","8036ed32acf854cab4e5ad6842fad68e6d0cb4f78c794ca08194270eb8757136"],"1696":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\bind_resource_fixture.txt","b7242d4e91382c71489b672d1332371229ee9a73dffc07a0cfc76ab43aeac585"],"1698":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\binding_raw.txt","00ee59c5b1be08aec91567b4bd042e13bd0ea50229b3a06c1cb353f47897405c"],"1703":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\binding_cause.txt","dab553e67fc8eb32db6581cbee2e3c8aca021b49b3ed2f520d90929bf2d7d48b"]}
def source(k):
    path,digest=refs[str(k)]
    b=(root/path).read_bytes()
    ck('input '+str(k),sha(b),digest)
    return b.decode('utf8')
def save(p,s):
    b=s.encode('utf8')
    with (home/p).open('xb') as g:g.write(b)
    ck('output '+p,sha((home/p).read_bytes()),sha(b))
    say('saved',p,len(b),sha(b))
import difflib,ast,traceback
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
for a,b in ((1601,1600),(1684,1683)):
    proof=source(a).splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    ck('digest',any(sha_value in s for s in proof for sha_value in [refs[str(b)][1]]),True)
    source(b)
for k in [1644,1674,1675,1676,1677,1686,1688,1691,1693,1694]:source(k)
def once(s,a,b):
    ck(a[:38],s.count(a),1)
    return s.replace(a,b)
mock=source(1681)
test=source(1682)
fix="""pinned_fixture=Path(__file__).resolve().with_name('mock_visit.py')
fixture_bytes=pinned_fixture.read_bytes()
if hashlib.sha256(fixture_bytes).hexdigest()!='"""+refs['1644'][1]+"""':raise RuntimeError('fixture')
F=types.ModuleType('mock_visit')
F.__file__=str(pinned_fixture)
exec(compile(fixture_bytes,str(pinned_fixture),'exec'),F.__dict__)"""
m=once(mock,'import mock_visit as F',fix)
u=test
for a,b in [('import mock_resource as M','import mock_resource_bound as M'),("'mock_resource.py'","'mock_resource_bound.py'"),('resource_standins','resource_standins_bound'),("    for k,h in zip(('PLAN_RESOURCE_27.md','CLAIMS_PLAN_RESOURCE_27.txt'),sys.argv[2:]):","    for k,h in zip(('PLAN_BOUND_RESOURCE_27.md','CLAIMS_PLAN_BOUND_RESOURCE_27.txt'),sys.argv[2:]):"),("receipt=(home/'CLAIMS_PLAN_RESOURCE_27.txt').read_text(encoding='utf-8-sig').splitlines()","receipt=(home/'CLAIMS_PLAN_BOUND_RESOURCE_27.txt').read_text(encoding='utf-8-sig').splitlines()")]:
    u=once(u,a,b)
u=u.replace('resource_files.tsv','resource_files_bound.tsv')
additional={k:refs[k] for k in ('1682','1683','1684','1686','1688','1694')}
additional['1706']=[str((rec/'mock_resource_bound.py').relative_to(root)),sha(m.encode())]
u=once(u,'refs={','refs={**'+json.dumps(additional)+',')
ck('line 92',u.splitlines()[91],test.splitlines()[91])
ck('all assertions',[s for s in u.splitlines() if s.lstrip().startswith('ck(')],[s for s in test.splitlines() if s.lstrip().startswith('ck(')])
ck('all six cases',next(s for s in u.splitlines() if s.startswith('for case,rc')),next(s for s in test.splitlines() if s.startswith('for case,rc')))
ast.parse(m)
ast.parse(u)
save('records/mock_resource_bound.py',m)
save('records/check_resource_bound.py',u)
patch=''
for a,b,name in [(mock,m,'mock_resource'),(test,u,'check_resource')]:
    patch+=''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=name+'.py',tofile=name+'_bound.py',n=1))
save('records/bound_import.diff',patch)
for k in (1696,1698,1703):source(k)
save('records/bound_editor.diff',''.join(difflib.unified_diff(source(1695).splitlines(True),src.read_text(encoding='utf8').splitlines(True),fromfile='bind_resource_fixture.py',tofile=src.name,n=1)))
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
