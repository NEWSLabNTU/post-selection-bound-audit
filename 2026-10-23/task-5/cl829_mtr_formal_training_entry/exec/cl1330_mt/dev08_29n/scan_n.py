"""Codex. Scan the 29N command and edit transcript recorded by this turn's wrappers."""
import ast
from collections import defaultdict
from datetime import datetime, timezone, timedelta
from hashlib import sha256
from pathlib import Path
import json, re, sys

refs={
1: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRIMARY_29N.md","c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"],
2: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRIMARY_29N.txt","e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"],
3: ["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
4: ["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
5: ["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
6: ["cl_mainline_mtr_nuplan_heldout_20261225\\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md","730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"],
7: ["cl1332_mtr_nuplan_118\\dev08_29m\\HANDOFF_DEV08_29M.md","41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705"],
8: ["cl1332_mtr_nuplan_118\\dev08_29m\\REQUEST_DEV08_F3_29M.md","fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"],
9: ["cl1332_mtr_nuplan_118\\dev08_29m\\REQUEST_DEV08_SCORE_29M.md","75003758357b36e88a0f232158d3c1898324e096b5d567624ce900826d54f9ea"],
10: ["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\HANDOFF_ADAPTER_29M.md","18d487588a7a6b53ca9ad5ceb9e30c7b425cbb8d058a02a330512ef157f5e199"],
11: ["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\CLAIMS_HANDOFF_ADAPTER_29M.txt","066e0d0894f2f936c7b79b688ed4ec8410d9fb7c4a3d3cc9ed90d20f0c201499"],
12: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\intake_n.py","5b018d6352f2224c00919d893e139ca1ac7924fe80193abc251ad828ac1d2f77"],
13: ["cl_mainline_mtr_nuplan_heldout_20261225\\CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt","facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69"],
14: ["cl1332_mtr_nuplan_118\\exec\\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md","2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7"],
15: ["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt","2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"],
16: ["cl1346_mtr_nuplan08_release_20261225\\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md","eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616"],
17: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],
18: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],
19: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\preconditions.py","f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"],
20: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\packing_gate.py","9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45"],
21: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\order_gate.py","1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed"],
22: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\f3_inputs.py","8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"],
23: ["cl1332_mtr_nuplan_118\\dev08_29m\\RECORD_DEV08_29M.txt","97e273f838452bd70040e48b7e811f139f2d6d31b585e24365cc78b756aa63ab"],
24: ["cl1332_mtr_nuplan_118\\dev08_29m\\ORDER_08.in.json","0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c"],
25: ["cl1332_mtr_nuplan_118\\dev08_29m\\PACKING_08.in.json","6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db"],
26: ["cl1332_mtr_nuplan_118\\dev08_29m\\CLAIMS_HANDOFF_DEV08_29M.txt","69ca7b1e8818c1cc73cf354492cab3c2e957efbd0f7e47ea22d6843a11fb73d1"],
27: ["cl1332_mtr_nuplan_118\\dev08_29m\\CLAIMS_REQUEST_DEV08_F3_29M.txt","53326196a96e97a4aff6481115d892727adf986ddd8342e191bdbf7c72695cbd"],
28: ["cl1332_mtr_nuplan_118\\dev08_29m\\CLAIMS_REQUEST_DEV08_SCORE_29M.txt","9c91fdfed85af6feba9ab73cdbe7759a1a3c9a9b8a593aaed410776036f5c148"],
29: ["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\adapter08.py","bea468c64d979d9369a8507b3c1b8805517c7a4fdaea7b4ad38729394ad77db9"],
30: ["cl1332_mtr_nuplan_118\\exec\\report_s08\\DIGESTS_S08.txt","b48e6f416a28ebfc3989983d981bb6bcb8484f51b26d95c7045420dd5e477cca"],
31: ["cl1332_mtr_nuplan_118\\exec\\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md","32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4"],
32: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\HANDOFF_CAUSE_118_28.md","5f69a75d746736a16e67793bd540cfb5e490d07c3551ae2f180b1736317bb152"],
33: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\CLAIMS_HANDOFF_CAUSE_118_28.txt","ef9162d461a8a5946b6f62e86fb0ff7beaf59a8e806b60bf4e54cca6fe9d2183"],
34: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\REPORT_DEV08_T01_P01_B01.md","0d472cadb16c6b195a08279cee89c69f36c10639fac89d081a0edef4596ca1c7"],
35: ["cl1332_mtr_nuplan_118\\pc_b01_scope_1228\\scope02\\REPORT_B01_SCOPE_02.md","936b5a0db9244843970ca23f538025a00708f5cddefe53200373fa370faaf08e"],
36: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\REPORT_DEV08_PREP.md","b44f4e43bf216db6b45135d9ec2b57c0444471b706bc015a8d6b4f74ad92b810"],
37: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\REPORT_DEV08_I01_r2.md","25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77"],
38: ["cl1332_mtr_nuplan_118\\exec\\CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt","b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8"],
39: ["cl1346_mtr_nuplan08_release_20261225\\CLAIMS_RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.txt","dc4768fcf3801ca9d5c3d39afb204d8b597e83bf21d36e2c083b95f095522396"],
40: ["cl1332_mtr_nuplan_118\\exec\\CLAIMS_PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.txt","ae724b3b11944c469bf0303c8b1fa46de95a80c96787ddbf07fcc97abe62c44f"],
41: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\CLAIMS_REPORT_DEV08_T01_P01_B01.txt","69e071492be7fd4d20d947fa40308e88e98ef84ea58d4c9a5b381ceb935a3b3d"],
42: ["cl1332_mtr_nuplan_118\\pc_b01_scope_1228\\scope02\\CLAIMS_REPORT_B01_SCOPE_02.txt","c234e11355160449af81f20caaca0cfe9390956ee4995eac9a42667fdee65ea3"],
43: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\CLAIMS_REPORT_DEV08_PREP.txt","c936168daf2c504d70837db294fcd42743f742f7d4b4f8ee83318c318be3bd80"],
44: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\CLAIMS_REPORT_DEV08_I01_r2.txt","e42c0baa2dfa2fb86ee7939c1b03c017191d8c37c681b7955c2d35e73fb37e00"],
45: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\paper_n.py","f440eb5a58794cfb2295906df9dc10d9649fb8211e93317a9ed8b2436a68b8ca"],
46: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\records\\intake_n.txt","ffd12414852954b30d7c43ac229e8db5205900eedd72ee9255a530c2f41e91f1"],
47: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\assemble_n.py","a359490b7cd8dce40c015a1177b779c1e737c931a232ee2c02b5ce4cdeb1af3a"],
48: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\check_n.py","7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898"],
49: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\PLAN_08_29N.md","557275ea03188f5f0df3bba117ca26e4f1eaaad21f4130b7753acd0e02764234"],
50: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\CLAIMS_PLAN_08_29N.txt","7c760ad46f2a5562434accbc8443e00e8947c272ad819566f07dd9610950bbd1"],
51: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\records\\gate_plan_n.txt","38598600b462c4ed59976f8d632ca2048a8abebf1ae5a2d4cffa4e32f5a424c6"],
52: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\PC_F3_08.json","e3423bdda5afe7b004e7a9935250783644294322809540ce5fda14ad17516498"],
53: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\PC_SCORE_08.json","9bc95235abded8fbef3bb582f066248e74436f7e6fbf2c0a5b9c79a074e79681"],
54: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\GAPS_08.tsv","bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99"],
55: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\records\\check_n.txt","4d91eff5321831041a000c4c57ab0146aa7d9c2e07c7cbd052bdffc7e5c7cc29"],
}
here=Path(__file__).resolve().parent
root=here.parents[3]
log=here/'records'/'operations_n.json'
out=here/'records'/'premises_n.tsv'
me,expected=sys.argv[1:]
def eq(k,v,w):
    print(k,'observed=',v,'expected=',w,flush=True)
    if v!=w: raise SystemExit(1)
def check(path,h):
    b=path.read_bytes()
    eq(path.name+' sha256',sha256(b).hexdigest(),h)
    return b
check(Path(__file__),me)
events=json.loads(check(log,expected))
print('Source = operations_n.json. Native commands recorded verbatim with returned exit. Edits recorded as paths and draft diff.')
print('Range = current task, first receipt retrieval through inspection of check output and gap rows inclusive.')
print('No shell history, other sessions, server files, live process probes or SSH logs used.')
eq('first and last tags',[events[0]['tag'],events[-1]['tag']],['firstN','finaldetailsN'])
danger=re.compile(r'(?i)(?:^|[\s;&|{}()])(?:rm|rmdir|move|mv|erase|del|rd|kill|pkill|taskkill|ren|ssh|scp|sftp|rsync|sudo|chmod|truncate|dd|curl|wget|remove-item|move-item|clear-content|clear-item|rename-item|set-content|out-file|start-process|stop-process|start-job|invoke-webrequest|invoke-expression|invoke-command)(?=\s|$)')
use=defaultdict(set)
creates=[]
hits=[]
unparsed=[]
def mark(i,text):
    use[i].add(text)
def tag(p,msg):
    for i,(name,h) in refs.items():
        if Path(p)==Path(name):
            mark(i,msg)
            return
    unparsed.append([str(p),msg])
for k,e in enumerate(events,1):
    uid=f'E{k:02d}'
    if 'add' in e:
        for name in e['add']:
            tag((here/name).relative_to(root),uid+' create')
            creates.append(name)
        print(uid,'patch add',e['add'])
        continue
    if 'draft_edit' in e:
        tag((here/e['draft_edit']).relative_to(root),uid+' prefreeze')
        print(uid,'patch draft before freeze',e['draft_edit'])
        continue
    cmd=e['cmd']
    eq(uid+' '+e['tag']+' exit',e['exit'],0)
    masked=re.sub(r"'[^']*'","''",cmd)
    for line_no,s in enumerate(masked.splitlines(),1):
        if danger.search(s) or re.search(r'(?<![0-9])>>?\s*[^&\s]',s):
            hits.append([uid,line_no,'shell match'])
    if cmd.startswith('Write-Output'):
        for target in re.findall(r"Get-Content -LiteralPath '([^']+)'",cmd):
            tag(target,uid+' read')
    elif cmd.startswith('New-Item'):
        print(uid,'created local records directory')
    elif cmd.startswith('Get-FileHash') or cmd.startswith('foreach '):
        for target in re.findall(r"'([^']+)'",cmd.split(' | ForEach-Object')[0]):
            tag(target,uid+' hash')
    elif cmd.startswith("$d='"):
        folder=cmd.split("'")[1]
        for file in re.findall(r"'([^']+)'",cmd.split('@(')[1].split(')')[0]):
            tag(Path(folder)/file,uid+' hash')
    elif cmd.startswith('python '):
        f,rec=re.findall(r"'([^']+)'",cmd)
        tag(f,uid+' execute')
        tag(rec,uid+' write')
        name=Path(f).name
        if name=='intake_n.py':
            touched=range(1,12)
        elif name=='paper_n.py':
            touched=[*range(1,49),49]
            mark(5,uid+' execute v6')
            mark(50,uid+' v6 receipt write/read')
            mark(12,uid+' local import')
        elif name=='check_n.py':
            touched=[*range(1,45),47,49,50]
            for i in (52,53,54):
                mark(i,uid+' write/read')
            for i in (12,47):
                mark(i,uid+' local import')
        else:
            touched=[]
            unparsed.append([uid,name])
        for i in touched: mark(i,uid+' bound read')
    else:
        unparsed.append([uid,cmd[:60]])
print('Operations',len(events),'new files by patch',len(creates))
print('Shell token and redirection findings',hits,'expected []')
print('Unclassified names and command forms',unparsed,'expected [] or manual supplement')
calls=[]
for i in (12,45,47,48):
    body=(root/refs[i][0]).read_bytes()
    eq('scanner reads same C'+str(i),sha256(body).hexdigest()==refs[i][1],True)
    for node in ast.walk(ast.parse(body)):
        if isinstance(node,ast.Call):
            fn=ast.unparse(node.func)
            if fn in ('exec','eval','compile','open','os.system','os.kill','shutil.rmtree') or fn.endswith(
                  ('.run','.Popen','.replace','.unlink','.rename','.remove','.mkdir','.rmdir','.open','.write_bytes','.write_text','.write','.send','.connect','.system')):
                calls.append((i,node.lineno,fn,ast.unparse(node)[:164]))
print('New Python prior to cutoff. Process and write candidates, including stdout')
for row in calls: print(row)
print('Bound v6 internals follow their own design. No OS event tracing or terminal profile/library internals.')
print('No remote calls in these recorded commands. SSH observation / log lines N/A.')
print('Cutoff excludes creation and hash of transcript/scanner, scan run, receipt preparation, final v6 and readback. Supplement in handoff.')
# Claims 0. authority. 1. provenance. 2. gaps. 3. local verification and limits.
role={}
for i in range(1,56):
    if i in (5,12,45): role[i]=('工具','-')
    elif i in (1,2,3,4,46): role[i]=('前提','0,3')
    elif i in (32,33): role[i]=('前提','0,1')
    elif i in (6,7,8,9,10,11,13,15,23,24,25,26,27,28,29): role[i]=('前提','0,1,2')
    elif i in (47,48,52,53,54,55): role[i]=('前提','1,2,3')
    elif i in (49,50,51): role[i]=('前提','3')
    else: role[i]=('前提','1,2')
rows=['role\tstatements\tclaim\tname\tsha256\tuses']
for i,(p,h) in refs.items():
    r,nums=role[i]
    rows.append('\t'.join([r,nums,'C%02d'%i,p,h,', '.join(sorted(use[i]))]))
for skill in ('research-core','research-analysis'):
    p=Path.home()/'.codex'/'skills'/skill/'SKILL.md'
    rows.append('\t'.join(['前提','0','C04+C46',str(p),'C04','E08 version check, current 07 instructions']))
print('Premise files without captured reference',sorted(set(refs)-set(use)),'expected [] or manual supplement')
print('Analytic orphans by statement set',sorted({'0','1','2','3'}-set(','.join(r[1] for r in role.values()).split(','))),'expected []')
print('Expected local files absent for this task = none. Deferred field references never probed.')
for i in (46,51,55,52,53,54):
    path=root/refs[i][0]
    eq('bound '+path.name,sha256(path.read_bytes()).hexdigest()==refs[i][1],True)
    print('local mtime',path.name,datetime.fromtimestamp(path.stat().st_mtime,timezone(timedelta(hours=8))).isoformat())
data=('\n'.join(rows)+'\n').encode('utf-8')
with out.open('xb') as dst:
    dst.write(data)
eq('premise row count',len(out.read_text(encoding='utf-8').splitlines())-1,len(refs)+2)
eq('premise readback',out.read_bytes()==data,True)
check(log,expected)
check(Path(__file__),me)
print('End of raw scan. Review all candidates and cutoff in handoff.')
