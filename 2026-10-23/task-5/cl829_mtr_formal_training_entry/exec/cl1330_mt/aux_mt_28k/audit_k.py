"""Scan the local 28K Codex command journal only, with source-level supplements."""
from collections import defaultdict
from pathlib import Path
import ast,csv,json,re,sys
from intake_k import checked,eq,t5,here

catalog={int(k):v for k,v in {
 "3": "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
 "4": "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
 "14": "cl958_reviewer_tools_v6\\r3\\gate_all.py",
 "16": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\HANDOFF_REMAINING_28.md",
 "23": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\ROOT_VERSION_HANDOFF_28.md",
 "24": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\CLAIMS_ROOT_VERSION_HANDOFF_28.txt",
 "25": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\RELAY_AND_PATH_28.md",
 "26": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\CLAIMS_RELAY_AND_PATH_28.txt",
 "42": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py",
 "43": "cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py",
 "44": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\segments.py",
 "45": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\paired_i.py",
 "80": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\doc_j.py",
 "85": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\PLAN_A18_J.md",
 "98": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\audit_j.py",
 "101": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\HANDOFF_MTR_WOMD_28J.md",
 "102": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\CLAIMS_HANDOFF_MTR_WOMD_28J.txt",
 "103": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_TO_EXECUTION_28K.md",
 "104": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_TO_EXECUTION_28K.txt",
 "105": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\intake_k.py",
 "107": "cl_mainline_coord_resume_20261226\\takeover\\records\\source_28j.json",
 "108": "cl_mainline_coord_resume_20261226\\takeover\\records\\source_links_28j.json",
 "112": "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_AUX_28J_r2.md",
 "113": "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_and_status_28k.json",
 "114": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SPEED_CUSTODIAN_20261227.md",
 "115": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SPEED_CUSTODIAN_20261227.txt",
 "116": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228.md",
 "117": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228.txt",
 "118": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SPEED_FRONT_PC_20261228.md",
 "119": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SPEED_FRONT_PC_20261228.txt",
 "120": "cl_mainline_coord_resume_20261226\\takeover\\CONTINUE_MTR_BOTH_LOCAL_20261228.md",
 "121": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CONTINUE_MTR_BOTH_LOCAL_20261228.txt",
 "122": "cl_mainline_coord_resume_20261226\\takeover\\MT241_PLANTED_DIRECTORY_DIAG_PC_20261228.md",
 "123": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MT241_PLANTED_DIRECTORY_DIAG_PC_20261228.txt",
 "124": "cl_mainline_coord_resume_20261226\\takeover\\CUSTODY_AND_ROOT_CONTINUE_20261228.md",
 "125": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CUSTODY_AND_ROOT_CONTINUE_20261228.txt",
 "126": "cl_mainline_coord_resume_20261226\\takeover\\MT241_ISSUANCE_AND_CHECKPOINT_PC_20261228.md",
 "127": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MT241_ISSUANCE_AND_CHECKPOINT_PC_20261228.txt",
 "128": "cl_mainline_coord_resume_20261226\\takeover\\ACTIVE_GAPS_HANDOVER_R2_20261228.md",
 "130": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_root_pc_1228\\custody28.py",
 "131": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_root_pc_1228\\office28.py",
 "132": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_root_pc_1228\\peer28.py",
 "133": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_root_pc_1228\\route28.py",
 "134": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_root_pc_1228\\reduce_remaining28.py",
 "135": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_root_pc_1228\\admin27.py",
 "136": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_root_pc_1228\\speed27.py",
 "137": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_root_pc_1228\\front28.py",
 "138": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_root_pc_1228\\admission28.py",
 "139": "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_SPEED_JOIN_ROUTE_20261227.md",
 "140": "cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_SPEED_20261227.json",
 "141": "cl1347_coordinator_20261226\\HANDOVER_TO_CODEX_COORDINATOR_20261226.md",
 "142": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\doc_k.py",
 "143": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\INTENT_K.txt",
 "144": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\authority_k.py",
 "145": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\records\\intake_k.txt",
 "146": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\contrast_k.py",
 "147": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\records\\authority_k.txt",
 "148": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\check_contrast_k.py",
 "149": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\PLAN_CONTRAST_K.md",
 "150": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\CLAIMS_PLAN_CONTRAST_K.txt",
 "151": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\records\\gate_plan_k.txt",
 "152": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\records\\check_contrast_k.txt"
}.items()}
sources=[16,23,24,25,26,101,102,103,104,105,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,139,140,141]
test=[42,43,44,45,105,132,133,134,135,146]
plan=[3,4,23,42,43,44,45,101,102,103,104,105,112,113,118,132,133,134,135,137,138,142,143,145,146,147,148]
journal=here/'records/calls_k.json'
audit=here/'records/premises_k.tsv'
seen=defaultdict(set)
def add(name,v):
    seen[str(name).replace('/','\\')].add(v)
def record(i_list,activity):
    for i in i_list:add(catalog[i],activity)

def describe(i):
    if i in (80,85,98,107,108):return '背景','上一轮工具、计划或已准普通线索，仅看格式与本岗适用性'
    if i in (14,105,142,144,148):return '工具','本机文证、读前核验或合成检查'
    if i in (3,4,103,104,113,145):return '前提','§0 本岗分工和准入'
    if i in (101,102,112):return '前提','§0–3 前件接收范围及未接事项'
    if i in (16,23,24,118,119,130,131,136,137,138):return '前提','§1–2 原受理和同批边界'
    if i in (42,43,44,45,132,133,134,135,143,146,149,150,151,152):return '前提','§2 新接口、预期或首跑证据'
    if i is None:return '工具','本机工具、记录位置或手工补列'
    return '前提','§1 授权、使用情况及交接边界'

def run():
    s,h=sys.argv[1:]
    checked(Path(__file__),s)
    calls=json.loads(checked(journal,h).decode('utf-8-sig'))
    print('SOURCE calls_k.json. 28K Codex workspace commands only. Cut at event',len(calls))
    print('exec_command literal PowerShell and exit, apply_patch add names and draft edit. No inference about hidden runtime activity.')
    matches=[]; extra=[]; launch=[]; patches=[]; external=[]; scripts=[]
    rx=re.compile(r'(?i)(?:^|[\s;|&])(?:rm|rmdir|rd|del|erase|mv|move|remove-item|clear-content|clear-item|set-content|move-item|rename-item|copy-item|robocopy|format-volume|kill|stop-process|start-process|taskkill|start-job|invoke-command|ssh|ssh\.exe|scp|sftp|curl|wget|invoke-webrequest|git\s+(?:push|clean|reset))(?:\s|$)|(?<!\d)>{1,2}(?![=&])')
    for n,c in enumerate(calls,1):
        if 'cmd' not in c:
            paths=c.get('add') or [c['edit']]
            for name in paths:
                op='add' if 'add' in c else 'draft edit'
                add(here.relative_to(t5)/name,str(n)+' '+op)
                patches.append((n,op,name))
            continue
        eq('exit #'+str(n),c['exit'],0)
        for line in c['cmd'].splitlines():
            # Quoted select patterns are data, not commands. Exact inputs remain in the journal.
            clean=re.sub(r"'[^']*'|\"[^\"]*\"",' string ',line)
            if rx.search(clean):matches.append([n,clean])
            for path in re.findall(r"'([^']+)'",line):
                if path.startswith(('cl829_','cl_mainline_','cl1347_','cl1329_')):
                    add(path,str(n)+' shell')
            if line.startswith('python '):
                name=line.split("'")[1]
                launch.append((n,name))
                scripts.append(name)
                add(name,str(n)+' execute')
            elif not line.startswith(('Get-Content ','Get-FileHash ','Write-Output ','New-Item ','exit ','$ec=')):
                extra.append((n,line[:64]))
    print('patches',patches)
    print('python entries',launch)
    print('lexical command flags observed=',matches,'expected=[]')
    print('unclassified lines observed=',extra,'expected=[]')
    for script in scripts:
        for item in ast.walk(ast.parse((t5/script).read_text(encoding='utf-8-sig'))):
            if isinstance(item,ast.Call):
                fun=ast.unparse(item.func)
                if fun.split('.')[-1] in ('run','Popen','exec','eval','unlink','rmdir','rename','remove','replace','rmtree','write_text','write_bytes','system','connect','send','put','delete'):
                    external.append((Path(script).name,item.lineno,fun))
    print('Python sensitive or dynamic call sites, manual review',sorted(external))
    record([3,4,14,101,102,103,104,105],'intake_k READ')
    for name in ('research-core','research-analysis'):
        add(Path.home()/'.codex'/'skills'/name/'SKILL.md','intake_k READ')
    record(sources,'authority_k READ')
    record(plan,'plan gate binding')
    record([14],'doc_k EXEC')
    record([149,150,151],'gate plan and receipt')
    record(test+[149,150],'check_contrast_k READ')
    record([42,43,44,45,132,133,134,135,146],'compiled local code')
    record([105],'import')
    for i in (145,147,151,152):record([i],'tee WRITE')
    add(here.relative_to(t5)/'records','directory creation')
    lookup={name:i for i,name in catalog.items()}
    with audit.open('x',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(['类别','对应陈述或用途','位置','调用或处理'])
        for name,ops in sorted(seen.items()):
            w.writerow([*describe(lookup.get(name)),name,' | '.join(sorted(ops))])
    print('rows',len(seen),'unclassified locations',sorted(set(seen)-set(lookup)))
    print('Not a process trace. Does not expand imported libraries, v6 internals, session text or post-cutoff work. See handoff for manual additions.')
    checked(journal,h)
    checked(Path(__file__),s)

if __name__=='__main__':
    run()
