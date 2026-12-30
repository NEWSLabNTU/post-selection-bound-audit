"""Only this session's local CARD27 calls. No contact with a station."""
import ast, hashlib, json, re
from pathlib import Path
from datetime import datetime
here=Path(__file__).resolve().parent
t5=here.parents[1]
logfile=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
bound=[
 "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_CARDS_AND_NONLABEL_ID_20261227.txt",
 "cl_mainline_coord_resume_20261226/takeover/PREP_CARDS_AND_NONLABEL_ID_20261227.md",
 "cl_mainline_coord_resume_20261226/takeover/records/owner_cards_bytes27.json",
 "cl_mainline_coord_resume_20261226/takeover/records/roles_cards_bytes27.json",
 "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
 "cl_mainline_coord_resume_20261226/takeover/FOUR_ROLES_20261226_2030.md",
 "cl_mainline_coord_resume_20261226/takeover/CLAIMS_FOUR_ROLES_20261226_2030.txt",
 "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
 "cl1332_mtr_nuplan_118/card27_118_pc01/step0_118.py",
 "cl1332_mtr_nuplan_118/card27_118_pc01/records/step0_118.txt",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py",
 "cl820_labdrive_loader/exec/transport.py",
 "cl776_server118_survey/exec/records/known_hosts_118_ed25519",
 "cl1332_mtr_nuplan_118/exec/score_gates/look.sh",
 "cl_mainline_operations_20261222/MTR07_DEV_CHECK_A01_r2.md",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/remote/probe_118_01.sh",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/remote/admin07_118_once_01.sh",
 "cl1332_mtr_nuplan_118/card27_118_pc01/card27_118.sh",
 "cl958_reviewer_tools_v6/r3/gate_all.py",
 "cl1332_mtr_nuplan_118/card27_118_pc01/scan_card27.py",
 "cl1332_mtr_nuplan_118/card27_118_pc01/records/scan_card27.txt"
]
incidental=[
 "cl1332_mtr_nuplan_118/exec/score_gates/watch_after08.sh",
 "cl1332_mtr_nuplan_118/exec/score_gates/remote/k7pre_s08.sh",
 "cl1332_mtr_nuplan_118/exec/score_gates/remote/status_all.sh",
 "cl1346_mtr_nuplan08_release_20261225/RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/remote/probe_118_02.sh",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/remote/probe_118_03.sh",
 "cl635_skills_release_active/ENVIRONMENT.md",
 "cl958_reviewer_tools_v6/r3/README_v6.md",
 "C:/Users/12254/.codex/skills/research-core/SKILL.md",
 "C:/Users/12254/.codex/skills/research-analysis/SKILL.md"
]
rx=r'(?i)(?:^|[;&| \x60\n])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
def sha(data):
    return hashlib.sha256(data).hexdigest()
with (here/'records/scan_card27.txt').open('x',encoding='utf8') as out:
    def log(*args):
        print(*args,file=out)
    log('Codex tool input source',logfile,'from 2026-12-27T14:39:40Z to',datetime.now().astimezone().isoformat())
    log('lexical pattern',rx)
    calls=hits=0
    with logfile.open('rb') as f:
        for i,line in enumerate(f,1):
            if b'"response_item"' not in line[:180] or (b'function_call"' not in line[:250] and b'tool_call"' not in line[:250]):continue
            m=json.loads(line)
            if m['timestamp']<'2026-12-27T14:39:40': continue
            a=m['payload']
            if a.get('type') not in ('function_call','custom_tool_call'): continue
            full=str(a.get('input',a.get('arguments','')))
            cmd=full.split('String.raw')[0]
            seen=re.findall(rx,cmd)
            calls+=1
            hits+=len(seen)
            log('line',i,m['timestamp'],a['name'],sha(full.encode()),'lexical',seen,'heads',re.findall(r'\b(?:Get|Test|New|Select|Where|ForEach|Format)-[a-zA-Z]+',cmd))
    log('calls',calls,'matches',hits,'lexical only, helpers and file edits manually supplemented in delivery')
    for j,p in enumerate(bound,1):
        role=('premise 0 scope and role' if j<=8 else 'tool step0' if j==9 else 'premise 0 binding' if j==10 else 'premise 1 wrapper' if j<=15 else 'premise 2 work volumes and request' if j<=18 else 'tool gate or scan')
        log('C%02d'%j,role,p)
    for p in incidental:
        log('tool' if p.endswith(('SKILL.md','ENVIRONMENT.md','README_v6.md')) else 'context',p)
    for m in (here/'records/step0_118.txt').read_text(encoding='utf8').splitlines():
        if m.startswith('T5\\'):
            log('premise 0 SHA only',m.split(' observed ')[0])
    for name in ('step0_118.py','scan_card27.py'):
        buf=(here/name).read_bytes()
        log('PC tool',name,sha(buf),[(node.lineno,ast.unparse(node.func)) for node in ast.walk(ast.parse(buf)) if isinstance(node,ast.Call) and ast.unparse(node.func).split('.')[-1] in ('open','read_bytes','read_text','unlink','rmdir','remove','system','run','Popen','rename','replace','exec','eval','glob')])
    log('Request text for review only. No invocation.',(here/'card27_118.sh').read_text(encoding='utf8'))
    log('prior record-name filter in step0',bound[9],'no expected missing site receipt before dispatch')
    log('PC report and adjacent receipt to be produced after scan', 'cl1332_mtr_nuplan_118/card27_118_pc01/RECEIPT_CARD27_118_PC_20261227.md', 'cl1332_mtr_nuplan_118/card27_118_pc01/CLAIMS_RECEIPT_CARD27_118_PC_20261227.txt')
