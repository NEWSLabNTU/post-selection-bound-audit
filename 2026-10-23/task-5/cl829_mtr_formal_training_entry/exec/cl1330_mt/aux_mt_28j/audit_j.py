"""Scan only the command journal of this 28J Codex segment and its local Python sources."""
from pathlib import Path
from collections import defaultdict
import ast, csv, json, re, sys
from intake_j import here,t5,checked,eq

catalog={int(k):v for k,v in {
 "1": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PARALLEL_28J.md",
 "2": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PARALLEL_28J.txt",
 "3": "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
 "4": "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
 "5": "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_and_pre_28j.json",
 "6": "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_AUX_28I.md",
 "7": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_AUX_28I.txt",
 "8": "cl_mainline_coord_resume_20261226\\takeover\\FOUR_DECISIONS_28I_r3.md",
 "9": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_FOUR_DECISIONS_28I_r3.txt",
 "10": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\HANDOFF_MTR_A17_A18_28I_R2.md",
 "11": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\CLAIMS_HANDOFF_MTR_A17_A18_28I_R2.txt",
 "12": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\STOP_MTR_WOMD_28I.md",
 "13": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\CLAIMS_STOP_MTR_WOMD_28I.txt",
 "14": "cl958_reviewer_tools_v6\\r3\\gate_all.py",
 "15": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\intake_j.py",
 "16": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\HANDOFF_REMAINING_28.md",
 "17": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\CLAIMS_HANDOFF_REMAINING_28.txt",
 "23": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\ROOT_VERSION_HANDOFF_28.md",
 "24": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\CLAIMS_ROOT_VERSION_HANDOFF_28.txt",
 "27": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_tail.py",
 "29": "cl_mainline_coord_resume_20261226\\takeover\\RECEIVED_MTR_SCG_12749_20261227.md",
 "30": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIVED_MTR_SCG_12749_20261227.txt",
 "31": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28d\\HANDOFF_MTR_WOMD_A04_28D.md",
 "32": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28d\\CLAIMS_HANDOFF_MTR_WOMD_A04_28D.txt",
 "34": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\peer28.py",
 "35": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\ledger41.py",
 "36": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\native.py",
 "37": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\response_table\\read_mtr.py",
 "41": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\reduce_remaining28.py",
 "42": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py",
 "43": "cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py",
 "45": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\paired_i.py",
 "46": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md",
 "47": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\site241\\pack53.py",
 "53": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resume.py",
 "54": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\HANDOFF_241_RESUME_12749.md",
 "55": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SCG_RESUME_ONCE_20261227.md",
 "57": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\prelabel41.py",
 "58": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\release41.py",
 "59": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\parent41.py",
 "60": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\DELIVERY_MTR_WOMD_28H.md",
 "62": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_pc28\\records\\am_premises28.tsv",
 "65": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\a03_sources_28h.tsv",
 "66": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\response_table\\test_read_mtr.py",
 "67": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\issue41.py",
 "68": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_records42.py",
 "69": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\downstream.py",
 "70": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\read54.py",
 "71": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\pre06_54.py",
 "74": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\site241\\b02_45301.part",
 "75": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\site241\\b02_45302.part",
 "76": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\site241\\b02_9602.part",
 "77": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\CLAIMS_DELIVERY_MTR_WOMD_28H.txt",
 "78": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\mtr_projection_h.py",
 "79": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\lineage_j.py",
 "80": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\doc_j.py",
 "81": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\records\\intake_j.txt",
 "82": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\a18_j.py",
 "83": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\records\\lineage_j.txt",
 "84": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\check_a18_j.py",
 "85": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\PLAN_A18_J.md",
 "86": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\CLAIMS_PLAN_A18_J.txt",
 "87": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\rows_i.txt",
 "88": "cl_mainline_coord_resume_20261226\\takeover\\AUX_REGISTER_20261228_r3.md",
 "89": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SCG_RESUME_ONCE_20261227.txt",
 "90": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\CLAIMS_HANDOFF_241_RESUME_12749.txt",
 "91": "cl_mainline_coord_resume_20261226\\takeover\\records\\aux_mt_28.json",
 "92": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\records\\check_a18_j.txt",
 "93": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\records\\gate_plan_j.txt",
 "95": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\trace_j.py",
 "96": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\records\\trace_j.txt"
}.items()}
track=defaultdict(set)
def add(k,how):
    track[str(k).replace('/','\\')].add(how)
def rel(b):
    return str(b.relative_to(t5))
def main():
    own,raw=sys.argv[1:]
    checked(Path(__file__),own)
    book=here/'records'/'calls_j.json'
    calls=json.loads(checked(book,raw))
    print('Source Codex 28J per-invocation journal (PowerShell literal commands + exit, patch names).')
    print('Range 1..',len(calls),'no search of other conversations')
    eq('entries',len(calls),47)
    flags=[]; tools=[]
    danger=re.compile(r'(?i)(?:^|[|;&\n])\s*(?:remove[-]item|clear-item|del|erase|rm|rmdir|rd|move-item|mv|move|copy-item|cp|set-content|out-file|ssh|ssh.exe|scp|rsync|sudo|kill|stop-process|start-process|taskkill|git|curl|invoke-webrequest|invoke-expression|cmd|bash|wsl)(?=\s|$)')
    literal=re.compile(r"'((?:''|[^'])*)'")
    for i,record in enumerate(calls,1):
        if 'cmd' in record:
            c=record['cmd']
            eq('PC %d exit'%i,record['exit'],0)
            shown=literal.sub('PATH',c)
            hits=danger.findall(shown)
            if hits or re.search(r'(?<!\d)>{1,2}(?![&=])',shown):
                flags.append((i,hits))
            for value in literal.findall(c):
                if value.startswith(('cl','C:\\Users\\')) and '\\' in value:
                    add(value,'PC'+str(i))
            if c.startswith('python '):
                tools.append((i,c.splitlines()[0].split("'")[1].split('\\')[-1]))
            elif not c.startswith(('Get-Content ','Write-Output ','Get-FileHash ')):
                print('manual command',i)
        else:
            names=record['add'] if 'add' in record else [record['draft'].split(' ',1)[0]]
            print('patch',i,names)
            for k in names: add(rel(here/k),'edit'+str(i))
    print('direct script entries',tools)
    print('lexical destructive, remote or redirection flags',flags,'expected=[]; review separately if present')
    for n in (15,79,80,82,84,95):
        tree=ast.parse((t5/catalog[n]).read_text(encoding='utf-8-sig'))
        notes=[]
        for x in ast.walk(tree):
            if isinstance(x,ast.Call):
                name=ast.unparse(x.func)
                if name.split('.')[-1] in ('remove','unlink','rmdir','rmtree','rename','replace','move','system',
                   'eval','exec','run','Popen','kill','write','write_text','write_bytes','open','compile','shared'):
                    notes.append((x.lineno,name))
        print('manual Python calls C%d'%n,sorted(notes))
    # Supplement runtime paths for these exact pinned scripts. No walk, no cited file expansion.
    for n in [1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,23,24,27,29,30,31,32,34,35,36,37,41,42,43,45,46,53,54,57,58,59,60,62,65,66,67,68,69,70,71,74,75,76,77,78]: add(catalog[n],'lineage')
    for n in [12,23,27,29,46,47,53,54,55,68,69,70,71,74,79,81,83,84,85,86,87,88,89,90,91,92,93]: add(catalog[n],'trace')
    for n in list(range(1,15)): add(catalog[n],'intake')
    for n in (1,2,10,15,34,41,42,43,45,82,85,86): add(catalog[n],'check')
    for n in (1,2,3,4,10,11,14,15,16,34,41,42,43,45,80,81,82,84,85,86): add(catalog[n],'plan-gate')
    for name in ('research-core','research-analysis'):
        add(Path.home()/'.codex'/'skills'/name/'SKILL.md','release-07')
    add(rel(book),'scan')
    add(rel(here/'audit_j.py'),'scan')
    add(rel(here/'records'/'premises_j.tsv'),'scan-output')
    add(rel(here/'records'/'audit_j.txt'),'scan-output')
    add(rel(here),'mkdir')
    key={s:i for i,s in catalog.items()}
    sections={
        '0':(1,2,3,4,5,6,7,8,9,10,11,12,13,15,81),
        '1':(12,16,17,23,24,27,29,30,31,32,35,36,37,46,47,53,54,55,57,58,59,60,62,65,66,67,68,69,70,71,74,75,76,77,78,79,83,87,88,89,90,91,95,96),
        '2':(10,16,34,41,42,43,45,82,84,85,86,87,92,93,96),
        '3':(80,81,83,92,93,96)}
    path=here/'records'/'premises_j.tsv'
    with path.open('x',encoding='utf-8',newline='') as f:
        table=csv.writer(f,delimiter='\t')
        table.writerow(('role','section','binding','file or directory','journal or runtime'))
        for s,how in sorted(track.items()):
            k=key.get(s)
            support=','.join(a for a,v in sections.items() if k in v)
            if s.endswith('calls_j.json'): support='3'
            if s.endswith('SKILL.md'): support='0'
            role='前提' if support else '背景' if s.endswith(('proof_r.py','records','aux_mt_28j')) else '工具'
            table.writerow((role,support,'C%02d'%k if k else '',s,','.join(sorted(how))))
    print('unique paths including script supplements',len(track))
    print('manual supplement unbound',sorted(s for s in track if s not in key))
    print('Not covered: shell internals, imported libraries, gate child internals, post-cutoff journal and delivery.')
    checked(Path(__file__),own)
    print('SCAN END')
if __name__=='__main__':
    main()
