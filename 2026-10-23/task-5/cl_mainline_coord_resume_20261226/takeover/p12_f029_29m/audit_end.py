"""Appendix to the interim audit, account for all finished shell records through external wait."""
from pathlib import Path
import re,json
d=Path(__file__).resolve().parent
R=d/'records'
after=(R/'commands_end.jsonl').read_text(encoding='utf-8').splitlines()
first=(R/'commands_stage.jsonl').read_text(encoding='utf-8').splitlines()
A=[json.loads(l) for l in after if l.strip()]
B={json.loads(l)['id']:json.loads(l)['command'] for l in first if l.strip()}
print('original count observed',len(B),'expected',52)
if len(B)!=52:raise ValueError('original')
got={x['id']:x['command'] for x in A if x['id'] in B}
print('original retained observed',got==B,'expected',True)
if got!=B:raise ValueError('source')
print('source commandExecution, current turn, through external wait',len(A))
pat=re.compile(r'(?i)(?<![\w-])(rm|rmdir|mv|del|erase|remove-item|move-item|clear-content|set-content|out-file|copy-item|start-process|stop-process|taskkill|kill|sudo|ssh|scp|unlink|rmtree|chmod|chown|new-item|write_text|write_bytes|subprocess\.run)\b|(?:\*?>{1,2})(?![=])')
def scan(ident,body):
    for n,line in enumerate(body.splitlines(),1):
        if pat.search(line):print(ident,n,'|',line)
with (R/'register_end.txt').open('x',encoding='utf-8') as reg:
    for n,c in enumerate(A,1):
        s=c['command']
        if c['id'] in B:continue
        scan('command'+str(n),s)
        role='前提 2' if 'bf2061973cf8f66458ca895577304359cfd018927bef5562c5a48c3fd8b88e7b' in s and 'run_full_r2.ps1' in s else '工具'
        print(n,role,c['id'],c.get('exitCode'),s,file=reg)
    for name in ['audit_stage.py','review_stage.py','audit_diag.py','audit_r2/diff_audit.py','audit_r2/audit_stage_r2.py','audit_end.py','review.py']:
        print('工具',name,file=reg)
        scan(name,(d/name).read_text(encoding='utf-8'))
    print('前提 0 HANDOFF_F029_STAGE_29M.md CLAIMS_HANDOFF_F029_STAGE_29M.txt records/gate_stage.txt',file=reg)
    print('前提 1 2 阶段底单 records/register.txt 及其手补 records/stage_more.txt，原子端及核验 r2/records/full.txt r2/records/run_full.txt',file=reg)
    print('工具 本扫描及其命令底单、扫描记录与补登记，收尾文稿、相邻回执、文证双脚本及记录，后续限上述材料和原来具名程序摘要核对、文证与回读。无远端、未触现场。',file=reg)

