"""Read only the direct Codex tool journal and pinned local implementations. Never follow references."""
from intake_b import checked,eq,here,t5
from pathlib import Path
from collections import defaultdict
import ast,csv,sys,re,json

me,record=sys.argv[1:]
checked(Path(__file__),me)
journal=here/'records'/'calls_b.json'
calls=json.loads(checked(journal,record).decode('utf-8-sig'))
print('Source: this 29B Codex turn, recorded exec_command shells + apply_patch add names through event',len(calls))
eq('events',len(calls),63)
catalog={int(k):v for k,v in {
 "1": "cl_mainline_coord_resume_20261226\\takeover\\ORDER_ONCE_BY_KEEPER_29B.md",
 "2": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_ONCE_BY_KEEPER_29B.txt",
 "3": "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
 "4": "cl_mainline_coord_resume_20261226\\takeover\\AUX_35_ASSIGNMENTS_28K_r2.md",
 "5": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\HANDOFF_MTR_WOMD_28K.md",
 "6": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\CLAIMS_HANDOFF_MTR_WOMD_28K.txt",
 "7": "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
 "8": "cl958_reviewer_tools_v6\\r3\\gate_all.py",
 "9": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\intake_b.py",
 "10": "cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt",
 "11": "cl_mainline_coord_resume_20261226\\takeover\\records\\pending_owner_28k.json",
 "12": "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_AUX_28K_r2.md",
 "13": "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_main_29.json",
 "16": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\HANDOFF_REMAINING_28.md",
 "21": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\HANDOFF_MTR_WOMD_28J.md",
 "22": "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_AUX_28J_r2.md",
 "23": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\ROOT_VERSION_HANDOFF_28.md",
 "24": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SPEED_CUSTODIAN_20261227.md",
 "25": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\RELAY_AND_PATH_28.md",
 "26": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228.md",
 "27": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SPEED_FRONT_PC_20261228.md",
 "28": "cl_mainline_coord_resume_20261226\\takeover\\CONTINUE_MTR_BOTH_LOCAL_20261228.md",
 "29": "cl_mainline_coord_resume_20261226\\takeover\\MT241_PLANTED_DIRECTORY_DIAG_PC_20261228.md",
 "30": "cl_mainline_coord_resume_20261226\\takeover\\CUSTODY_AND_ROOT_CONTINUE_20261228.md",
 "31": "cl_mainline_coord_resume_20261226\\takeover\\MT241_ISSUANCE_AND_CHECKPOINT_PC_20261228.md",
 "32": "cl_mainline_coord_resume_20261226\\takeover\\ACTIVE_GAPS_HANDOVER_R2_20261228.md",
 "33": "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_SPEED_JOIN_ROUTE_20261227.md",
 "34": "cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_SPEED_20261227.json",
 "35": "cl1347_coordinator_20261226\\HANDOVER_TO_CODEX_COORDINATOR_20261226.md",
 "36": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\authority_k.py",
 "37": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\records\\authority_k.txt",
 "38": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md",
 "39": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\HANDOFF_241_RESUME_12749.md",
 "40": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SCG_RESUME_ONCE_20261227.md",
 "41": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_MAIN_AFTER_RESTORE_20261227.md",
 "42": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\ACCEPTANCE_PLAN_PRE06_20261225_r2.md",
 "43": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\records\\lineage_j.txt",
 "44": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\records\\trace_j.txt",
 "45": "cl_mainline_coord_resume_20261226\\takeover\\MAIN_HELD_PC_CUSTODY_20261227.md",
 "46": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MAIN_HELD_PC_20261227.md",
 "47": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.md",
 "48": "cl_mainline_mtr_correction_20261225\\NOTE_TO_MTR_SESSION_PRE06_RUN_20261225.md",
 "49": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md",
 "50": "cl_mainline_threeway_20261226\\DECISION_LOCAL_ACL_20261226.md",
 "51": "cl1341_mtr_first_read_prep\\DISPATCH_MTR_FIRST_READ_PREP_20261223.md",
 "52": "cl1341_mtr_first_read_prep\\SUPP01_MTR_FIRST_READ_PREP_20261223.md",
 "53": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\read54.py",
 "54": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\pre06_54.py",
 "55": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\issue41.py",
 "56": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\doc_b.py",
 "57": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\identity_b.py",
 "58": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\intake_b.txt",
 "59": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\PLAN_ORIGIN_29B.md",
 "60": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\CLAIMS_PLAN_ORIGIN_29B.txt",
 "61": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\gate_plan_b.txt",
 "62": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\research-core_SKILL_07.md",
 "63": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\research-analysis_SKILL_07.md",
 "64": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\reissue_b.py",
 "65": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\PLAN_ORIGIN_29B_r2.md",
 "66": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\plan_r2.diff",
 "67": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\reissue_b.txt",
 "68": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\CLAIMS_PLAN_ORIGIN_29B_r2.txt",
 "69": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\gate_plan_b_r2.txt",
 "70": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\reason_b.txt",
 "71": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\anchor_b.py",
 "72": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\confirm_b.py",
 "73": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\reader_b.diff",
 "74": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\anchor_b.txt",
 "75": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\pair_b.py",
 "76": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\PLAN_BOUND_29B.md",
 "77": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\binding_b.diff",
 "78": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\pair_b.txt",
 "79": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\CLAIMS_PLAN_BOUND_29B.txt",
 "80": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\gate_paired_b.txt",
 "81": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\identity_b.txt"
}.items()}
expected={
9: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\intake_b.py","7439084ec04ea9ba8ff0c6ba89b6268ec2b555a3789702e513f2c6bf4db549ec"],
56: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\doc_b.py","b4784d393adca07c1ecdee1a1e1b3f359446f93234a98b9f7cb339ffe1a2f376"],
57: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\identity_b.py","66e748e548d726d3bd194eaaad6e273580375c60ac0969ba8cb309c05745c9e7"],
59: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\PLAN_ORIGIN_29B.md","6850e65044f97e129a17c469b3388ee66e7896f15b41f204fcf09d28e21394fb"],
60: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\CLAIMS_PLAN_ORIGIN_29B.txt","ae4a528aa585ad406380fa7e217d9d26348a5d3c8cd3a594d295b6b24360dd1c"],
61: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\gate_plan_b.txt","5044842ecdb13a0db75284f6fba6ab5a3a399b6ff9243c5b34d44eeb16052da1"],
64: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\reissue_b.py","48f861c461011ecd9977fcc088ef7c2f85a34c49ede96f781f3d6a7a9539a714"],
65: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\PLAN_ORIGIN_29B_r2.md","e0adbdc868ca0f9f793124a8850f1ffba5d5880ab3a3d3968f79b2b09f163b56"],
68: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\CLAIMS_PLAN_ORIGIN_29B_r2.txt","bdf58b35693734f772c668f84fbf68b7a6e90420317c978d73f61be66868ec1d"],
69: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\gate_plan_b_r2.txt","90926c6d99d14b5e8138bccd341c594e2679676c275d94868d259c7a6499c90b"],
71: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\anchor_b.py","5241a99f94cf8cfe9ce60af0f8c9cecf94d09e43973a598ff38640478ad7ba50"],
72: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\confirm_b.py","cf3ccddf428b53281da383b9d23f92dac5e198b066dae78be53bb191f0c37cc0"],
75: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\pair_b.py","69ef05a7bf77908139993c7aa18242bd7f0bf11d06ed301bb2a6356fc5aba0a7"],
76: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\PLAN_BOUND_29B.md","cc9a281eaab8fa41b12447790506ecef308b751b25c381e7e6f6a05333105cbd"],
79: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\CLAIMS_PLAN_BOUND_29B.txt","5cda4442942d0aa3fa74c577380f6c0cb66771fdecfaf9ffb926145192bd6197"],
81: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\identity_b.txt","0d56f3b89b5bad0978e4a76c640a67d9e54876e6e8ed8bf9ba425d6c7ca8d135"],
}
scope={0:[1,2,3,4,5,6,7,8,10,11,12,13,58],
       1:[1,4,5,12,13,35,40,41,45,49,50,51,52],
       2:[1,4,5,12,13,16,21,23,25,27,30,31,35,37,38,42,43,48],
       3:[3,7,8,57,58,59,60,61,62,63,65,66,67,68,69,70,72,73,74,76,77,78,79,80,81],
       4:[3,8,9,56,57,64,71,72,75,81]}
scope[1].append(81)
scope[2].append(81)
skills=["C:\\Users\\12254\\.codex\\skills\\research-core\\SKILL.md","C:\\Users\\12254\\.codex\\skills\\research-analysis\\SKILL.md"]
def norm(p):
    return str(Path(p))
def local(name):
    return str(here.relative_to(t5)/name)
by_name={norm(v):k for k,v in catalog.items()}
usage=defaultdict(list)
def note(path,token):
    path=norm(path)
    if token not in usage[path]:
        usage[path].append(token)

risk=re.compile(r'(?i)(?:^|[\s;|&])(?:rm|rmdir|rd|del|erase|mv|move|remove-item|clear-content|clear-item|set-content|move-item|rename-item|copy-item|robocopy|format-volume|kill|stop-process|start-process|taskkill|start-job|invoke-command|ssh|ssh\.exe|scp|sftp|curl|wget|invoke-webrequest|git\s+(?:push|clean|reset))(?:\s|$)|(?<!\d)>{1,2}(?![=&])')
bindings=[1,2,3,4,5,6,7,8,9,10,11,12,13,16,21,23,25,27,30,31,35,37,38,40,41,42,43,45,48,49,50,51,52,56,57,58]
flags=[]
unknown=[]
runs=[]
print('All original shell exit targets were zero. A nonzero first return is reported as such.')
for seq,event in enumerate(calls,1):
    if 'add' in event:
        print('PATCH new files',seq,event['add'])
        for p in event['add']:
            note(local(p),f'{seq} create')
        continue
    print('SHELL',seq,event['tag'],'exit observed=',event['exit'],'original expected=0')
    for lineno,line in enumerate(event['cmd'].splitlines(),1):
        shell=re.sub(r"'[^']*'|\"[^\"]*\"",' Q ',line)
        hits=[m.group(0) for m in risk.finditer(shell)]
        if hits:flags.append((seq,lineno,hits))
        if 'Get-Content -LiteralPath' in line:
            f=re.search(r"Get-Content -LiteralPath '([^']+)'",line)
            if f:note(f.group(1),f'{seq}:{lineno} read')
            else:unknown.append((seq,lineno))
        elif line.startswith('Get-FileHash '):
            for p in re.findall(r"'([^']+)'",line.partition(' | ')[0]):
                note(p,f'{seq} sha')
        elif line.startswith('New-Item '):
            note(line.split("'")[1],f'{seq} directory')
        elif line.startswith('python '):
            py,dest=re.findall(r"'([^']+)'",line)[:2]
            note(py,f'{seq} execute')
            note(dest,f'{seq} stream')
            name=Path(py).name
            runs.append(name)
            if name=='intake_b.py':
                read=list(range(1,9))
                for p in skills:note(p,f'{seq} skill')
            elif name=='doc_b.py':
                r2='PLAN_ORIGIN_29B_r2.md' in line
                pair='PLAN_BOUND_29B.md' in line
                if pair:
                    read=[9,8,76,62,63,65,68,69,70,71,73,74]+[72 if num==57 else num for num in bindings]
                else:
                    read=[9,8,65 if r2 else 59]+bindings+([62,63] if r2 else [])
                note(catalog[79 if pair else (68 if r2 else 60)],f'{seq} issue')
                note(catalog[8],f'{seq} local gate')
            elif name=='reissue_b.py':
                read=[1,2,3,7,9,56,57,58,59,60,61]
                for p in skills:note(p,f'{seq} skill')
                for k in (62,63,65,66):note(catalog[k],f'{seq} create and readback')
            elif name=='anchor_b.py':
                read=[1,2,3,9,57,59,60,61,65,68,69,70]
                for k in (72,73):note(catalog[k],f'{seq} create and readback')
            elif name=='pair_b.py':
                read=[9,56,57,65,68,69,70,71,72,73,74]
                for k in (76,77):note(catalog[k],f'{seq} create and readback')
            elif name=='confirm_b.py':
                read=[9,65,68]+[1,4,5,10,11,12,13,16,21,23,25,27,30,31,35,37,38,40,41,42,43,45,48,49,50,51,52]
            else:
                unknown.append((seq,lineno))
                read=[]
            for k in read:note(catalog[k],f'{seq} bound')
        elif not line.startswith(('$ec=', 'Write-Output "exit ', 'exit $ec')):
            unknown.append((seq,lineno))
print('shell mutation or remote matches observed=',flags,'expected=[]')
print('unclassified shell lines observed=',unknown,'expected=[]')
print('direct scripts observed=',runs,'expected=local intake, plan gate, edition binding, second gate, filename binding, companion, companion gate, one comparison')
print('identity_b.py direct run observed=',runs.count('identity_b.py'),'expected=0 before a usable plan binding')
print('confirm_b.py direct run observed=',runs.count('confirm_b.py'),'expected=1')
print('Administrative provenance; direct commands only. No host requests expected.')
body={}
for k,(p,d) in expected.items():
    body[k]=checked(t5/p,d).decode('utf-8-sig').splitlines()
    note(p,'audit source')
    if p.endswith('.py'):
        print('AST',p,'direct script' if Path(p).name in runs else 'unexecuted source only')
        tree=ast.parse('\n'.join(body[k]))
        for node in ast.walk(tree):
            if isinstance(node,ast.Call):
                n=getattr(node.func,'attr',getattr(node.func,'id',''))
                if n in ['run','Popen','system','call','check_call','check_output','exec','eval','unlink','rmtree','remove','rmdir','rename','replace','open','write_bytes','write_text','write']:
                    print('  inspect L',node.lineno,body[k][node.lineno-1].strip())
for k,idx in [(9,[8,9]),(57,[166,168,169]),(60,[2,-1]),(68,[2,-1]),(72,[166,168,169]),(79,[2,-1]),(81,[63,117,216,-1])]:
    for n in idx:print('RAW',catalog[k],n,body[k][n-1 if n>0 else n])
print('Scope exclusions: no library or transitive subprocess tracing, no earlier sessions. Add-file journal records names, not payloads. Paths in historical text are not traversed.')
out=here/'records'/'premises_b.tsv'
with out.open('x',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['类型','陈述','编号','本轮路径','事件与动作'])
    for path,marks in sorted(usage.items()):
        k=by_name.get(path)
        sect=[str(s) for s,ids in scope.items() if k in ids]
        if path in skills:sect=['0','3']
        if sect:kind='前提'
        elif k in [9,56,64,71,75] or Path(path).name in ['records','commit_gate.py','README_v6.md','ENVIRONMENT.md']:kind='工具'
        else:kind='背景'
        w.writerow([kind,','.join(sect),k or '',path,' | '.join(marks)])
print('files and directories in premise table',len(usage),'source',out.name)
checked(journal,record)
checked(Path(__file__),me)
print('END OF INVENTORY. Earlier refusal retained.')
