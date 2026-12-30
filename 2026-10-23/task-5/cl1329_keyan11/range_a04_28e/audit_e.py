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
import re,json,ast
seen=[
 [
  "工具",
  "C27",
  "T5\\cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 [
  "前提3",
  "C181",
  "T5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md",
  "7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"
 ],
 [
  "前提3",
  "C183",
  "T5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md",
  "5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"
 ],
 [
  "前提3",
  "C185",
  "T5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
  "437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"
 ],
 [
  "背景",
  "C186",
  "T5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md",
  "a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6"
 ],
 [
  "前提3",
  "C187",
  "T5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md",
  "f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"
 ],
 [
  "前提3",
  "C188",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\records/owner_r16_decisions_28.json",
  "bc7068e34aa62d1fdfbd29c9e7fc2b2465c4d232e3100be91667532bed7aa41d"
 ],
 [
  "背景",
  "C570",
  "T5\\cl_mainline_range_table_20261224\\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md",
  "1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc"
 ],
 [
  "背景",
  "C572",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\records/owner_A04_diagnostic_28d.json",
  "d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d"
 ],
 [
  "前提0,1,2",
  "C574",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md",
  "d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"
 ],
 [
  "前提0,1,2",
  "C575",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt",
  "5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3"
 ],
 [
  "前提0,1,2",
  "C585",
  "T5\\cl1329_keyan11\\range_a04_28d\\method28d.txt",
  "dcd9d74e7461dc934841a57867ae1f111b90431dcd3e0d39d4a414052112b00e"
 ],
 [
  "前提3",
  "C616",
  "T5\\cl1329_keyan11\\range_a04_28d\\CONDITIONAL_REGISTER_28D.md",
  "2af617c23992da218ebb11344f02f732b862c0cfe79ef5964b4b4f8306e8f819"
 ],
 [
  "前提3",
  "C617",
  "T5\\cl1329_keyan11\\range_a04_28d\\CLAIMS_CONDITIONAL_REGISTER_28D.txt",
  "b32b2efa9f7203ae065772d4def73a5f6adb2625ba133ffc0171b35fbeb90eeb"
 ],
 [
  "前提0,1,2",
  "C629",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_DISTANCE_28D_01.md",
  "bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b"
 ],
 [
  "前提0,1,2",
  "C630",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_DISTANCE_28D_01.txt",
  "8cf7dd912387ddc0e18156aaff4675508827da4fddba0b287a20fc7b5e382317"
 ],
 [
  "前提0,1,2",
  "C650",
  "T5\\cl1329_keyan11\\range_a04_28d_distance\\history_d1.py",
  "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"
 ],
 [
  "前提0,1,2",
  "C651",
  "T5\\cl1329_keyan11\\range_a04_28d_distance\\summary_d1.py",
  "98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"
 ],
 [
  "前提0,1,2",
  "C658",
  "T5\\cl1329_keyan11\\range_a04_28d_distance\\HANDOFF_A04_DISTANCE_28D_01.md",
  "ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c"
 ],
 [
  "前提0,1,2",
  "C659",
  "T5\\cl1329_keyan11\\range_a04_28d_distance\\CLAIMS_HANDOFF_A04_DISTANCE_28D_01.txt",
  "3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e"
 ],
 [
  "前提0,1,2",
  "C675",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md",
  "4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e"
 ],
 [
  "前提0,1,2",
  "C676",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt",
  "d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4"
 ],
 [
  "前提0,1,2,3",
  "C680",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\records/owner_28e.json",
  "ba7a10376cba9fe000901bf6dd950619cbf56454c770175af843183f7c8d0d12"
 ],
 [
  "前提0,1,2,3",
  "C681",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md",
  "bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f"
 ],
 [
  "前提0,1,2,3",
  "C682",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt",
  "74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4"
 ],
 [
  "前提0",
  "C683",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\ENGINEERING_RESUME_PC_WRITER_28E.md",
  "5f2ff8816dde86efa6092f1a32fe1edb5ef3c8c5f3823fc43aed0c21287df98b"
 ],
 [
  "前提0",
  "C684",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ENGINEERING_RESUME_PC_WRITER_28E.txt",
  "5fce38619e110890914b9e141a2e1ef31f8936d0c084b3a9a8f95015da14da54"
 ],
 [
  "前提0",
  "C685",
  "T5\\cl_mainline_coord_resume_20261226\\takeover\\records/pc_writer_stop_28e.json",
  "44c35529051714f1d610e9e32859b78860cf2870c2ea5b19527659dd41ef8391"
 ],
 [
  "工具",
  "C1800",
  "T5\\cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ]
]
fixed={
 "start_e.py": "0adf3a33638268b590833e62ba32e4fbe5f6d65a01fd85369692c83d7b683658",
 "records/start_e.txt": "ac5c3e8c83a5c796c2f12b0ed342094292005045e2804db350581f3c063a4783",
 "sources_e.py": "d3dbc2ececda4404bd7e83b1e78dd05a96a6a16cd55640b13b8875719be9416b",
 "records/sources_e.txt": "53f5740237b519d2f2d6a1e78a2a171ef2ff632b09e4bb9602dfdc5d8d5b3ded",
 "records/writer_change_e.txt": "f14fff4db43502906523871a26ffd78da7ec61b2505ef726a7bbfcb7cf73bcbb",
 "counts_e.py": "b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb",
 "cases_e.py": "593f7f659a15c10c107a370bc1b331130c4ef129fc5284b37dc907b51914e629",
 "verify_e.py": "7eebce2ed6ffd903fae3ea37eb87a4442efc3b0a70b101928375587fe1071d2d",
 "gate_e.py": "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569",
 "PLAN_A04_COUNTS_28E.md": "e859fca9943a5ecfc36a63b5d753433cf26f418e9e66c87f3069d46d8fabf5ea",
 "CLAIMS_PLAN_A04_COUNTS_28E.txt": "7dc4155a8628cd3322678f951817966a07693b29a55b2bc14f903f4df971a5bb",
 "records/gate_plan_e.txt": "d5bd632f26b908824787d929116d1f6bb7b6ee713efd8d0d20c3c8ac573f7979",
 "run_e.py": "58abba93a28f12fc33166cb3dacf97e19908bbd50bbee7a63ee8677b02687f9a",
 "records/run_e.txt": "11dbaba0f340a20f6a538d42ef4dd68630556b80592505fe336ba0ab5c781a49",
 "CONDITIONAL_REGISTER_28E.md": "2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328",
 "CLAIMS_CONDITIONAL_REGISTER_28E.txt": "3317776fca300010a95ddb9c623a09b99d5007520d05a6647d2f2eac87c858dd",
 "records/gate_register_e.txt": "61ffc42a2d3241b85ef10b2c771e8d248a8daaa5368217a17bd6a2d8b44bf283",
 "records/calls_e.json": "f5fbee5ad29838d0b8eceae685f0d1cbf7b09ae78771f5022ce4fccf5a8ba5e2"
}
for role,key,f,h in seen:print(role,key,'indexed from start_e and sources_e',f,h)
for q in ['research-core/SKILL.md','research-analysis/SKILL.md','cl958_reviewer_tools_v6/r3/commit_gate.py',
          'cl958_reviewer_tools_v6/r3/review_rules.py','audit_e.py','records/audit_e.txt']:
    print('工具',q)
for i,(f,h) in enumerate(fixed.items()):
    role='工具' if i in (8,17) else '前提0' if i<5 else '前提1,2' if i<14 else '前提3'
    ck(role+' '+f,hashlib.sha256((D/f).read_bytes()).hexdigest(),h)
z=(R/'run_e.txt').read_text(encoding='utf-8-sig').splitlines()
print('new run transcript length',len(z))
for p,n in [('base unchanged observed True expected True',8),('input unchanged observed True expected True',8),
            ('accepted candidate exact observed True expected True',8),('original after counterexamples observed True expected True',2),
            ('observed counts-only expected counts-only',8),('observed old-status expected old-status',4),
            ('observed old-marginal expected old-marginal',1),('observed old-by-band expected old-by-band',1),
            ('property 1 RESULT: PASS',1),('property 2 RESULT: PASS',1),('child exit observed 0 expected 0',1)]:
    ck(p,sum(line.endswith(p) for line in z),n)
ck('parent exit',z[-1],'exit observed 0 expected 0')
c=json.loads((R/'calls_e.json').read_text(encoding='utf-8-sig'))
print('transcription source',c['source'])
print('shell templates and recorded commands',len(c['shell']))
for i,l in enumerate(c['ordered'],1):print(i,l)
for l in c['tail']:print('tail, manual completion list only',l)
danger=re.compile(r'(?:^|[|&;\s])(?:Remove-Item|Move-Item|Clear-Content|Stop-Process|Start-Process|Set-Content|Out-File|rm|rmdir|del|erase|mv|kill|ssh|scp|curl|sudo|git\s+(?:push|reset|clean))(?:\s|$)',re.I)
ck('shell command verb hits',[(i,m.group()) for i,l in enumerate(c['shell']+c['ordered']+c['tail'],1) for m in danger.finditer(l)],[])
foreign=[]; bad=[]; sites=[]
for f in fixed:
    if not f.endswith('.py'):continue
    for n in ast.walk(ast.parse((D/f).read_text(encoding='utf-8-sig'))):
        if not isinstance(n,ast.Call):continue
        op=ast.unparse(n.func)
        verb=op.split('.')[-1]
        if verb in ('run','Popen','check_call','check_output'):
            foreign.append(f);print('external',f,n.lineno,ast.unparse(n))
        if verb=='open':
            mode=ast.unparse(n.args[0]) if n.args else 'default'
            sites.append((f,n.lineno,mode))
            if mode.strip("'") not in ('xb','x','r','rb','default'):bad.append((f,n.lineno,op))
        if verb in {'unlink','rmdir','rmtree','remove','system','connect','urlopen','send','kill','exec','eval',
                     'rename','truncate','write_text','write_bytes','save','savez'} or op=='os.replace':
            bad.append((f,n.lineno,op))
print('opens',sites)
ck('external subprocess sites',sorted(foreign),['gate_e.py','run_e.py'])
ck('direct destructive, overwrite or remote verb sites',bad,[])
print('Inputs for new hand cases complete. No actual site data or server calls. No missing local premise for these checks.')
print('Only visible session commands, failed commands, templates and new Python files above. No OS/library internals, prior trials, dynamic evaluation, other sessions or gate internals audited.')
print('RESULT: PASS')
