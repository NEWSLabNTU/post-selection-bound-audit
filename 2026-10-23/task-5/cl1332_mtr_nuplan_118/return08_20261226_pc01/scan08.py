"""Limited audit of this turn's own Codex tool calls and current receipt inventory."""
from pathlib import Path
import hashlib,ast,json,re
here=Path(__file__).resolve().parent
source=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
pattern=r'(?i)(?:^|[;&| \x60\n])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
def sha(b):return hashlib.sha256(b).hexdigest()
files=[
 "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_NUPLAN_RETURN_20261226.txt",
 "cl_mainline_coord_resume_20261226/takeover/DISPATCH_NUPLAN_RETURN_20261226.md",
 "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_NUPLAN08_WF_AND_SCIENCE_20261226.txt",
 "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN08_WF_AND_SCIENCE_20261226.md",
 "cl1332_mtr_nuplan_118/return26_codex02/REPORT_NUPLAN_RETURN_20261226_r2.md",
 "cl1346_mtr_nuplan08_release_20261225/RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md",
 "cl1332_mtr_nuplan_118/exec/score_gates/watch_after08.sh",
 "cl1332_mtr_nuplan_118/exec/score_gates/remote/look_after08.sh",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26145203.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26151217.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26153231.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26155245.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26161258.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26163319.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26165332.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26171346.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26173400.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26175415.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26181429.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26183443.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26185457.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26191510.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26193524.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26195538.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26201552.txt",
 "cl1332_mtr_nuplan_118/return08_20261226_pc01/collect08.py",
 "cl1332_mtr_nuplan_118/return08_20261226_pc01/SCOPE08.md",
 "cl1332_mtr_nuplan_118/return08_20261226_pc01/records/collect01.txt"
]
with (here/'records/scan01.txt').open('x',encoding='utf8') as out:
    def log(*a):print(*a,file=out)
    log('tool',source,'UTC from 2026-12-26T12:22 through local scan start')
    log('scan',pattern)
    calls=matches=0
    with source.open('rb') as f:
        for raw in f:
            if b'"response_item"' not in raw[:180] or (b'function_call"' not in raw[:250] and b'tool_call"' not in raw[:250]):continue
            m=json.loads(raw)
            if m['timestamp']<'2026-12-26T12:22:00':continue
            a=m['payload']
            if a.get('type') not in ('custom_tool_call','function_call'):continue
            text=str(a.get('input',a.get('arguments','')))
            t=text.split('String.raw')[0]
            hits=re.findall(pattern,t)
            calls+=1
            matches+=len(hits)
            log(m.get('ordinal'),m['timestamp'],a['name'],sha(text.encode()),'lexical',hits,'heads',re.findall(r'\b(?:Get|Test|New|Select|Where|ForEach|Format)-[a-zA-Z]+',t))
    log('calls',calls,'matches',matches,'not OS tracing; JS helper expansion and file edits checked separately')
    for j,p in enumerate(files,1):
        role='premise step0' if j<=4 else 'background prior receipt' if j<=6 else 'premise next observation' if j<=8 else 'premise same job' if j<=25 else 'tool/scope' if j<=27 else 'premise event list'
        log('C%02d'%j,role,p)
    for p in (here/'collect08.py',here/'scan08.py'):
        data=p.read_bytes()
        log('tool',p.name,sha(data),[(n.lineno,ast.unparse(n.func)) for n in ast.walk(ast.parse(data)) if isinstance(n,ast.Call) and ast.unparse(n.func).split('.')[-1] in ('open','read_bytes','write','mkdir','unlink','remove','rmdir','system','run','Popen','rename','replace','exec','eval','glob')])
    log('write new records/scan01.txt; no command or job issued to a host by these scripts')
