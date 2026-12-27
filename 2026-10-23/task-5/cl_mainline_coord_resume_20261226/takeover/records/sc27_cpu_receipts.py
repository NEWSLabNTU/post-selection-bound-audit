"""PC-only readback of the submitted live request. No import or execution of the bound payload."""
from pathlib import Path
import hashlib, ast, json,sys
pins={"1597":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\PLAN_RESOURCE_27.md","f9afe3ccb9eecb81dbbf2ecdfc10201f9d6957f3fc1119ec1bb43b46c3561cb2"],"1598":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_PLAN_RESOURCE_27.txt","c8267d3db57ca03bbdf6653665f5ca25060d2d3cef12ead7b61c2fd0abb7acee"],"1599":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_resource.py","c519f0fffc2253749d0ea96f113d2db98386730352e847bc276f9593214fb2cb"],"1600":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_resource.txt","68a5df36ecbdaad50f855dd62f1b01d8ef0a7c67cb45b3389c8aaa9ab993fd0f"],"1602":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_raw.txt","5033d5b6b32f51e4ad6fc5c5b86e60590fa72f96338ca58f9d494e818aae2298"],"1603":["cl_mainline_coord_resume_20261226\\takeover\\records\\sc27_mock_repair_order.json","fc6bd72eda92caa3238b8831a27374c1a5c7967e9b6a276f91ec990d0fa85581"],"1610":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\bind_resource_fixture.txt","b7242d4e91382c71489b672d1332371229ee9a73dffc07a0cfc76ab43aeac585"],"1611":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\binding_raw.txt","00ee59c5b1be08aec91567b4bd042e13bd0ea50229b3a06c1cb353f47897405c"],"1619":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\mock_resource_bound.py","eb14d3181ff93dd0e62fc763069a6026f0b5ff599933c3e2d4dda9485303cae7"],"1620":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_resource_bound.py","f02f1a61e525c7deb893ad50fb2307c1a91257efe71bbc72c285d0781d1fd61e"],"1621":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\PLAN_BOUND_RESOURCE_27.md","7f6e958b315452d4e9f33850dbc7ac5eee8ea3b2b5f83f50d697638a838f3749"],"1622":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\paper_PLAN_BOUND_RESOURCE_27.txt","2a826ddc8c5de1d7e02a158c9423ea775f1c385e779d57136b7773405b2c53de"],"1623":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\verify_cpu_entry.py","af3ccf07c515b62e1516c062618249c68d1a02d5663fcf3d99627146d8d0f2a1"],"1624":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\plan_title.diff","fac21f5906f10a0d0ea3af9c9acbff321fdc7c46a550a51a5d9d7e53fce6e4af"],"1625":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\bind_plan_title.txt","6f132d11a74387e9e44482bfe85498bf4a86a3dc5051c13e1f72ea7da31956dd"],"1626":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CPU_ENTRY_SIX_27.md","febd58d5b7eceb4b6e631534404284daf7c71bbf8282c10de208a4fa977dab71"],"1627":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_CPU_ENTRY_SIX_27.txt","d56f35728885727a50b68041e69bea719139781c10837d315fc2b5e7a1f848e8"],"1628":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\verify_cpu_entry.txt","977b0a5c6e712bd03688d5de0c86c82080642fa08fd2b837c7c0b26811bd84e9"],"1629":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_files_bound.tsv","65d5713fc17610992491ecb240bb513cd6b6f823d797c0f44d7902a04d0ee7f6"],"1630":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\paper_CPU_ENTRY_SIX_27.txt","292d61fdd038a23a40fa963c3b297390e758a81dfe899c79766f0e0f0883f0ac"]}
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
src={}
for k,(f,h) in pins.items():
    v=Path(f).read_bytes()
    check(k,sha(v),h)
    src[int(k)]=v.decode('utf-8-sig')
def chk_claims(n,N):
    ls=src[n+1].strip().splitlines()
    check('receipt:'+str(n),ls[1].split()[-1],pins[str(n)][1])
    check('result:'+str(n),ls[-2:],['flags: 0','RESULT: PASS'])
    lines=[r.split(' | ') for r in src[n].splitlines() if r.startswith('C') and (' | sha | ' in r or ' | exec | ' in r)]
    check('refs:'+str(n),len(lines),N)
    for k,kind,path,val in lines:
        if not(path.startswith('T5\\') and '..' not in Path(path[3:]).parts):raise ValueError(k)
        check(k,sha(Path(path[3:]).read_bytes()),val)
chk_claims(1597,24)
check('first failure',src[1600].strip().splitlines()[-1],'single port exit observed (1, 1, 1, 1, 1) expected (1, 0, 0, 0, 0)')
check('cause','ModuleNotFoundError' in src[1602],True)
check('plan refusal','SUMMARY bound=39 refusals=2' in src[1622],True)
check('preparer',src[1610].strip().splitlines()[-1],'CLAIMS_PLAN_RESOURCE_27.txt observed 2 expected 1')
check('same test assertions',[x for x in src[1623].splitlines() if x.strip().startswith('ck(')]==[x for x in src[1599].splitlines() if x.strip().startswith('ck(')],True)
check('only plan refs changed',[j for j,(x,y) in enumerate(zip(src[1620].splitlines(),src[1623].splitlines()),1) if x!=y],[20,23])
check('line 92',src[1623].splitlines()[91],src[1599].splitlines()[91])
chk_claims(1626,45)
rows=src[1628].strip().splitlines()
check('status',rows[-1],'RESULT: PASS')
check('case groups',[x for x in rows if x.startswith('END ')],['END '+k for k in 'positive exe low duplicate missing empty'.split()])
check('exit tuples',[ast.literal_eval(x.split(' observed ')[1].split(' expected ')[0]) for x in rows if x.startswith('single port exit observed ')],[(1,k,k,k,int(k!=0)) for k in (0,91,92,92,92,93)])
check('negative pre-store',rows.count('entrance and reads observed [] expected []'),5)
check('equivalent projections',sum(x.startswith('exact prior normal ') and x.split(' observed ')[1].split(' expected ')[0]==x.split(' expected ')[1] for x in rows),2)
check("after",own(),sys.argv[1])
print("RESULT: PASS")
