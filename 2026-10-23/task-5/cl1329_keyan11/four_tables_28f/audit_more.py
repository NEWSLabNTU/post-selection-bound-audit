from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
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
import ast,re,json
seen=[
 [
  "前提1,2,3",
  "C17",
  "T5\\cl1329_keyan11\\b2_1226\\b2_sec2_01.py",
  "91014508b0067aa1f3616b367db0b20c947aeaab8a25c98002dc0655bc3923b4"
 ],
 [
  "工具",
  "C27",
  "T5\\cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 [
  "前提1,2,3",
  "C216",
  "T5\\cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py",
  "409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"
 ],
 [
  "前提1,2,3",
  "C590",
  "T5\\cl1328_wf_origin\\range_a04_28d\\HANDOFF_A04_WF_WOMD_28D.md",
  "936bec2dae11808920258032e6c9b79752d3ead1351031a1225450bee7c1490d"
 ],
 [
  "前提1,2,3",
  "C614",
  "T5\\cl1329_keyan11\\range_a04_28d\\HANDOFF_A04_28D.md",
  "66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec"
 ],
 [
  "前提1,2,3",
  "C690",
  "T5\\cl1329_keyan11\\range_a04_28e\\counts_e.py",
  "b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"
 ],
 [
  "前提0,1,2,3",
  "C701",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.md",
  "4d069a5968a7f58de35e1a18e2ab23591366c299b9ca9fceac78a2e455330bb3"
 ],
 [
  "前提0,1,2,3",
  "C702",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.txt",
  "14eb84908ab5e3e63e2369c026f2e23fbdef8b3ae21fe254de55abadef12c05f"
 ],
 [
  "背景",
  "C704",
  "T5\\cl1329_keyan11\\range_a04_28e\\HANDOFF_COUNTS_28E.md",
  "2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae"
 ],
 [
  "背景",
  "C716",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md",
  "3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218"
 ],
 [
  "背景",
  "C717",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt",
  "c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36"
 ],
 [
  "前提1,2,3",
  "C730",
  "T5\\cl1329_keyan11\\b2_1226\\b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 [
  "前提1,2,3",
  "C731",
  "T5\\cl1329_keyan11\\b2_1226\\b2_item4_03.py",
  "890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"
 ],
 [
  "前提0,1,2,3",
  "C734",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\records/owner_28f.json",
  "947183d2919a669331708eecce794cccff6ec1ef452a0b7126c624422a431f5b"
 ],
 [
  "前提1,2,3",
  "C735",
  "T5\\cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md",
  "c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"
 ],
 [
  "前提1,2,3",
  "C736",
  "T5\\cl1329_keyan11\\b2_1226\\deliv\\CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt",
  "7ad69fa6ba0804949300869ff297667c958e920cd9dd7b00b0b5884437ae736f"
 ],
 [
  "前提1,2,3",
  "C737",
  "T5\\cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md",
  "bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"
 ],
 [
  "前提1,2,3",
  "C738",
  "T5\\cl1329_keyan11\\b2_1226\\deliv3\\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt",
  "ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3"
 ],
 [
  "前提1,2,3",
  "C739",
  "T5\\cl1329_keyan11\\b2_1226\\pc_fields_four_1227\\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md",
  "23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358"
 ],
 [
  "工具",
  "C1800",
  "T5\\cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 [
  "前提1,2,3",
  "C13152",
  "T5\\cl1329_keyan11\\b2_1226\\pc_fallback_same_windows_1226\\columns.py",
  "c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976"
 ]
]
fixed={
 "start_f.py": "6769c1cd1bca153518106f8fd1debf492d27cc137dc502237c493210bd468a9e",
 "records/start_f.txt": "886eed552eb337c2dfc7fc3c8a1257d41c19c25a2148ae659ff4089c691c1d26",
 "sources_f.py": "7c861c18d4beebea9af513977689e5bbe20e249f6adcaef25f9406487bd0741b",
 "records/sources_f.txt": "9149f2ae6b49ea955b3022371ad26a64497d5330e7fcb04ac9a529db711cacb1",
 "bind_f.py": "64a8be6be435cb97c9598f1333320e19c5f462fde7f85bc30d0ae93ee15ec050",
 "records/bind_f.txt": "730c158f4af57711af6637b33d3ef82c7f3ebb911b04f20acb20fe856639b6c3",
 "gate_f.py": "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569",
 "table2.py": "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30",
 "hand2.py": "6000036a4ece258ebb8f8650d0b15f5a80afa5581ccb36e620655d9ff177a2b0",
 "check2.py": "f3f82df49db029716b4a491d8947fcc82ac43982bfb0c8cd750c19aa314f2420",
 "PLAN_T2_28F.md": "5f294080739ab67db7b8ccbbe019dc6e93b3c1029682293c2b334374a2159a03",
 "CLAIMS_PLAN_T2_28F.txt": "b47420469af6a01f4ca6ca11ff7223b38d251badf0ea7a8e241332e494d8917d",
 "records/gate_plan2.txt": "26820166f4de02972b81f713a3c42f3035ca8aed92524badc918aa51d52abe5b",
 "run2.py": "e404945aaeb4840d3458d9d6c6a00326c715e8c329b10bb75447f33c77302e7c",
 "records/run2.txt": "0146413c96cd9b116c0bee281bc73af06d99a5cd3c4124db61938cf621aa1b91",
 "records/calls2.json": "23cb17508916cf2e24278210fc6a92a63b1983961808ce1cd7fa3c198c30b71f",
 "audit2.py": "ed3544cf76e08389b7740d5c92bc81ab8b4f095af6a8b22f2efe1558b0e8e303",
 "records/audit2.txt": "1bd6656273311f582f663bcc33c84d1438719dc9f323ace0db6d047559c8ac46",
 "HANDOFF_T2_28F.md": "e29a265e078c0d4a2b501471d2a59caabcce8fee6d0fc1efa7918b3cec8ed4c1",
 "CLAIMS_HANDOFF_T2_28F.txt": "d05c6e7f80fdf99183d72a702a50dafaaa3102ede16c2937caf80ef161577f0c",
 "records/gate_t2.txt": "2c33cf3282aade9e8d70d17dae86f0be86724dd3a6c7445d0f4a2cbe56814d90",
 "extensions.py": "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe",
 "more_hand.py": "827e6e7e59a02d1f651ddd47040da8762d7e4757ed0b1c1ab6d3051f69f284e7",
 "check_more.py": "8dd5063f6393b44867818031d28ef282fd7b23ecd731e78afd4132f39b8b94b6",
 "PLAN_MORE_28F.md": "2504c876fe8f8da95c9bd834f568fc3c74f3152bac3c21eb7d61f020262d4f97",
 "CLAIMS_PLAN_MORE_28F.txt": "490ea49077af14629138eae5b98e36710ca227dbc4abc2d85e83d3ccd95ac0b7",
 "records/gate_plan_more.txt": "717098ea036145b0a3026b1f07580eb98c5b314293e31ef43e62dc438d09a2fd",
 "run_more.py": "2e7b9e6f89da39a46966b75802d674b711b61d6cd239c83ec1bfc179e55f44f2",
 "records/run_more.txt": "4d43d77c240eaf0d37c222627ed9f52499cfa219d7c4e415faed701ab9fbd2fa",
 "records/calls_more.json": "a9316b8d9ae23295bdc218be101264642163f6c70ef77c9cee65436d2d578029"
}
for role,key,path,pin in seen:print(role,key,path,pin,'indexed per start_f, sources_f and bind_f')
for t in ('research-core/SKILL.md','research-analysis/SKILL.md','cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/review_rules.py'):
    print('工具',t)
for i,(path,pin) in enumerate(fixed.items()):
    role='工具' if path.startswith(('gate','audit','records/calls')) else ('前提0' if i<6 else '前提1,2,3')
    ck(role+' '+path,hashlib.sha256((D/path).read_bytes()).hexdigest(),pin)
z=(R/'run_more.txt').read_text(encoding='utf-8-sig').splitlines()
for line in ["More property 1 PASS","More property 2 PASS","More property 3 PASS","More property 4 PASS","child exit observed 0 expected 0","exit observed 0 expected 0"]:
    ck(line,z.count(line),1)
c=json.loads((R/'calls_more.json').read_text(encoding='utf-8-sig'))
print(c['source'])
for a in c['steps']:print('step',a)
for a in c['tail']:print('tail template',a)
danger=re.compile(r'(?:^|[|&;\s])(?:Remove-Item|Move-Item|Clear-Content|Stop-Process|Start-Process|Set-Content|Out-File|rm|rmdir|del|erase|mv|kill|ssh|scp|curl|sudo|git\s+(?:push|reset|clean))(?:\s|$)',re.I)
ck('shell verbs',[(i,m.group()) for i,l in enumerate(c['templates']+c['steps']+c['tail']) for m in danger.finditer(l)],[])
bad=[]; foreign=[]
for f in fixed:
    if not f.endswith('.py'):continue
    for n in ast.walk(ast.parse((D/f).read_text(encoding='utf-8-sig'))):
        if not isinstance(n,ast.Call):continue
        op=ast.unparse(n.func)
        verb=op.split('.')[-1]
        if verb in ('run','Popen','check_call','check_output') and op.startswith('subprocess.'):
            foreign.append(f);print('external',f,n.lineno,ast.unparse(n))
        if verb in {'open','unlink','rmdir','rmtree','remove','system','connect','urlopen','send','kill','exec','eval',
                     'rename','truncate','write_text','write_bytes','save','savez'} or op=='os.replace':
            bad.append((f,n.lineno,op))
ck('external subprocess sites',sorted(foreign),sorted([x for x in ('gate_f.py','run2.py','run_more.py') if x in fixed]))
ck('destructive, overwrite or remote sites',bad,[])
print('No missing files needed for the new synthetic cases. No host commands. No OS, library internals or dynamically supplied commands scanned.')
print('RESULT: PASS')
