"""Codex 29H. Direct command and file inventory only. Never run a historical file."""
import ast,csv,json,re,sys
from pathlib import Path
from collections import defaultdict
from intake_h import checked,eq,here,t5

paths={int(i):p for i,p in {
 "1": "cl_mainline_coord_resume_20261226\\takeover\\P12_GENERATOR_SOURCE_29H.md",
 "2": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_GENERATOR_SOURCE_29H.txt",
 "3": "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
 "4": "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
 "5": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md",
 "6": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.txt",
 "7": "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
 "8": "cl958_reviewer_tools_v6\\r3\\gate_all.py",
 "9": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\p12_source_29h\\intake_h.py",
 "10": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\ACCEPTANCE_PLAN_PRE06_20261225_r2.md",
 "11": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\read54.py",
 "12": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\pre06_54.py",
 "13": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\truths53.py",
 "14": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\try53.py",
 "15": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\gate54.py",
 "16": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\cut53.py",
 "17": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\p12_source_29h\\records\\intake_h.txt",
 "18": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\p12_source_29h\\paper_h.py",
 "19": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\p12_source_29h\\source_h.py",
 "20": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\p12_source_29h\\PLAN_SOURCE_29H.md",
 "21": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\p12_source_29h\\CLAIMS_PLAN_SOURCE_29H.txt",
 "22": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\p12_source_29h\\records\\gate_source_h.txt",
 "23": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\p12_source_29h\\records\\source_h.txt"
}.items()}
sources={
9: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\p12_source_29h\\intake_h.py","66b6a3157ecdc92e3e4cbc95dce9d63612b54063b5b6a411c7020252fa41f885"],
18: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\p12_source_29h\\paper_h.py","e21602f61370cbbde8328dec457f0ba630974467bd6f25ffe82253b1ccdb0f9b"],
19: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\p12_source_29h\\source_h.py","e3f12acdcd975843aa19cb4bf3eb6ad09f33b6ef8f5af3706c75e630c327953b"],
}
skills=["C:\\Users\\12254\\.codex\\skills\\research-core\\SKILL.md","C:\\Users\\12254\\.codex\\skills\\research-analysis\\SKILL.md"]
me,sha=sys.argv[1:]
checked(Path(__file__),me)
journal=here/'records'/'calls_h.json'
calls=json.loads(checked(journal,sha).decode('utf-8-sig'))
eq('Codex recorded exec_command shells + apply_patch add-file names',len(calls),30)
print('Scope: 29H only, through manual reading of the static report. No following referenced paths or looking up old logs.')
notes=defaultdict(list)
def add(p,token):
    p=str(Path(p))
    if token not in notes[p]:notes[p].append(token)
sensitive=re.compile(r'(?i)(?:^|[\s;|&])(?:rm|rmdir|rd|del|erase|mv|move|remove-item|clear-content|clear-item|set-content|move-item|rename-item|copy-item|robocopy|format-volume|kill|stop-process|start-process|taskkill|start-job|invoke-command|ssh|ssh\.exe|scp|sftp|curl|wget|invoke-webrequest|git\s+(?:push|clean|reset))(?:\s|$)|(?<!\d)>{1,2}(?![=&])')
hits=[]
extra=[]
scripts=[]
for n,row in enumerate(calls,1):
    if 'add' in row:
        print(n,'new files',row['add'])
        for name in row['add']:add(here.relative_to(t5)/name,f'{n} create')
        continue
    print(n,row['tag'],'exit observed=',row['exit'],'expected=0')
    for m,line in enumerate(row['cmd'].splitlines(),1):
        key=f'{n}:{m}'
        shell=re.sub(r"'[^']*'|\"[^\"]*\"",' Q ',line)
        for match in sensitive.finditer(shell):hits.append((key,match.group(0)))
        if 'Get-Content -LiteralPath' in line:
            add(line.partition('Get-Content -LiteralPath ')[2].split("'")[1],key+' read')
        elif line.startswith('Get-ChildItem '):
            add(line.split("'")[1],key+' nonrecursive named lookup')
        elif line.startswith('Get-FileHash '):
            for p in re.findall(r"'([^']+)'",line.partition(' | ')[0]):add(p,key+' sha')
        elif line.startswith('New-Item '):
            add(line.split("'")[1],key+' create')
        elif line.startswith('python '):
            p,out=re.findall(r"'([^']+)'",line)[:2]
            add(p,key+' execute')
            add(out,key+' raw output')
            name=Path(p).name
            scripts.append(name)
            if name=='intake_h.py':
                deps=range(1,9)
                for q in skills:add(q,key+' release')
            elif name=='paper_h.py':
                deps=[8,9,20]+[1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19]
                add(paths[8],key+' gate')
                add(paths[21],key+' new receipt')
            elif name=='source_h.py':
                deps=[1,2,4,5,6,9,10,11,12,13,14,15,16,20,21]
            else:
                deps=[]
                extra.append(key)
            for i in deps:add(paths[i],key+' bound')
        elif not line.startswith(('$ec=','Write-Output "exit ','exit $ec')):
            extra.append(key)
print('shell mutation or remote matches observed=',hits,'expected=[]')
print('unclassified command lines observed=',extra,'expected=[]')
print('direct scripts observed=',scripts,'expected= intake_h.py paper_h.py source_h.py')
for i,(p,d) in sources.items():
    code=checked(t5/p,d).decode('utf-8-sig')
    add(p,'audit source')
    for node in ast.walk(ast.parse(code)):
        if isinstance(node,ast.Call):
            name=getattr(node.func,'attr',getattr(node.func,'id',''))
            if name in ['run','Popen','system','call','check_call','check_output','exec','eval','unlink','rmtree','remove','rmdir','rename','replace','open','write_bytes','write_text','write']:
                print('inspect',Path(p).name,'L',node.lineno,code.splitlines()[node.lineno-1].strip())
sections={0:[1,2,3,4,5,6,7,8,9,17],1:[1,4,5,6,10,11,12,13,14,15,16,19,23],
          2:[5,10,11,12,13,14,15,16,19,23],3:[3,8,9,17,18,19,20,21,22,23]}
by_file={str(Path(p)):k for k,p in paths.items()}
table=here/'records'/'premises_h.tsv'
with table.open('x',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['分类','陈述','静核编号','路径','事件及动作'])
    for p,act in sorted(notes.items()):
        i=by_file.get(p)
        roles=[str(k) for k,v in sections.items() if i in v]
        if p in skills:roles=['0']
        w.writerow(['前提' if roles else '工具',','.join(roles),i or '',p,' | '.join(act)])
print('paths recorded',len(notes))
print('Outside this scan: local gate internals and library reads, pre-29H turns, files from scan and final reporting. Inventory entries for patches record names only.')
checked(journal,sha)
checked(Path(__file__),me)
print('END INVENTORY')
