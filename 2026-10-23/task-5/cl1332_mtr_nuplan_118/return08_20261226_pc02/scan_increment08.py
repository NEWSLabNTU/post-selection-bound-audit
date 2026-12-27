"""Local Codex call inventory and lexical destructive-action scan for this handoff only."""
import ast,hashlib,json,re
from pathlib import Path
here=Path(__file__).resolve().parent
source=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
files=[
 "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_NUPLAN_RETURN_20261226.txt",
 "cl_mainline_coord_resume_20261226/takeover/DISPATCH_NUPLAN_RETURN_20261226.md",
 "cl1332_mtr_nuplan_118/return08_20261226_pc01/CLAIMS_HANDOFF_MTR_NUPLAN08_CAUSE_20261226.txt",
 "cl1332_mtr_nuplan_118/return08_20261226_pc01/HANDOFF_MTR_NUPLAN08_CAUSE_20261226.md",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26203606.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26205620.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26211635.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26213648.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26215702.txt",
 "cl1332_mtr_nuplan_118/return08_20261226_pc02/records/after_26201552.txt",
 "cl1332_mtr_nuplan_118/return08_20261226_pc02/records/after_26203606.txt",
 "cl1332_mtr_nuplan_118/return08_20261226_pc02/records/after_26205620.txt",
 "cl1332_mtr_nuplan_118/return08_20261226_pc02/records/after_26211635.txt",
 "cl1332_mtr_nuplan_118/return08_20261226_pc02/records/after_26213648.txt",
 "cl1332_mtr_nuplan_118/return08_20261226_pc02/increment08.py",
 "cl1332_mtr_nuplan_118/return08_20261226_pc02/SCOPE_INCREMENT08.md",
 "cl1332_mtr_nuplan_118/return08_20261226_pc01/collect08.py",
 "cl1332_mtr_nuplan_118/return08_20261226_pc01/scan08.py",
 "cl1332_mtr_nuplan_118/return08_20261226_pc02/scan_increment08.py",
 "cl1332_mtr_nuplan_118/return08_20261226_pc02/records/scan01.txt"
]
pattern=r'(?i)(?:^|[;&| \x60\n])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
def digest(b):
    return hashlib.sha256(b).hexdigest()
with (here/'records/scan01.txt').open('x',encoding='utf8') as out:
    def log(*a):
        print(*a,file=out)
    log('tool',source,'UTC 2026-12-26T12:29:00 through scan invocation, function and custom_tool calls only')
    log('scan',pattern)
    calls=matches=0
    with source.open('rb') as f:
        for line_no,raw in enumerate(f,1):
            if b'"response_item"' not in raw[:180] or (b'function_call"' not in raw[:250] and b'tool_call"' not in raw[:250]):continue
            m=json.loads(raw)
            if m['timestamp']<'2026-12-26T12:29:00': continue
            a=m['payload']
            if a.get('type') not in ('custom_tool_call','function_call'):continue
            full=str(a.get('input',a.get('arguments','')))
            cmd=full.split('String.raw')[0]
            hits=re.findall(pattern,cmd)
            calls+=1
            matches+=len(hits)
            log('line',line_no,m['timestamp'],a['name'],digest(full.encode()),'lexical',hits,'heads',re.findall(r'\b(?:Get|Test|New|Select|Where|ForEach|Format)-[a-zA-Z]+',cmd))
    log('calls',calls,'matches',matches,'lexical only; no expansion of JS helpers or script bodies; manual supplement in report')
    for j,p in enumerate(files,1):
        purpose=('premise step0' if j<=2 else 'premise step0 and prior slice 00-07' if j<=4 else 'premise new receipts 1 and 2' if j<=9 else 'premise local intake records 1 and 2' if j<=14 else 'tool and scope' if j<=16 else 'background prior code' if j<=18 else 'tool and audit')
        log('C%02d'%j,purpose,p)
    for p in (here/'increment08.py',here/'scan_increment08.py'):
        data=p.read_bytes()
        log('tool',p.name,digest(data),[(n.lineno,ast.unparse(n.func)) for n in ast.walk(ast.parse(data)) if isinstance(n,ast.Call) and ast.unparse(n.func).split('.')[-1] in ('open','read_bytes','write','mkdir','unlink','remove','rmdir','system','run','Popen','rename','replace','exec','eval','glob')])
    log('No commands addressed to hosts by these two scripts. Output limited to new local records.')
