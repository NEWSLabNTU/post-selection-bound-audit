"""PC-only intake of the one existing original CARD27 receipt and its actual outer exit."""
import ast, json, re, sys, traceback, hashlib
from datetime import datetime
from contextlib import redirect_stdout,redirect_stderr
from pathlib import Path
W=Path(__file__).resolve().parent
T=W.parents[1]
history=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
outer='call_e3dad38517ff4210a3cc3827c41054ff'
F=[
 "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_CARD27_118_20261227.txt",
 "cl_mainline_coord_resume_20261226/takeover/ORDER_CARD27_118_20261227.md",
 "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_CARDS_AND_NONLABEL_ID_20261227.txt",
 "cl_mainline_coord_resume_20261226/takeover/PREP_CARDS_AND_NONLABEL_ID_20261227.md",
 "cl_mainline_coord_resume_20261226/takeover/records/owner_cards_bytes27.json",
 "cl_mainline_coord_resume_20261226/takeover/records/note118_card27.json",
 "cl1332_mtr_nuplan_118/card27_118_pc01/RECEIPT_CARD27_118_PC_20261227.md",
 "cl1332_mtr_nuplan_118/card27_118_pc01/CLAIMS_RECEIPT_CARD27_118_PC_20261227.txt",
 "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
 "cl_mainline_coord_resume_20261226/takeover/records/audit_card118_pre_27.txt",
 "cl1332_mtr_nuplan_118/card27_118_pc01/order118_pc.py",
 "cl1332_mtr_nuplan_118/card27_118_pc01/records/order118_pc.txt",
 "cl1332_mtr_nuplan_118/card27_118_pc01/RECEIPT_CARD27_118_PC_20261227_r2.md",
 "cl1332_mtr_nuplan_118/card27_118_pc01/CLAIMS_RECEIPT_CARD27_118_PC_20261227_r2.txt",
 "cl1332_mtr_nuplan_118/card27_118_pc01/card27_118.sh",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py",
 "cl820_labdrive_loader/exec/transport.py",
 "cl776_server118_survey/exec/records/known_hosts_118_ed25519",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/card27_118_01.txt",
 "cl1332_mtr_nuplan_118/card27_118_pc01/readback_card27.py",
 "cl1332_mtr_nuplan_118/card27_118_pc01/records/readback_card27.txt",
 "cl1332_mtr_nuplan_118/card27_118_pc01/records/step0_118.txt",
 "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
 "cl958_reviewer_tools_v6/r3/gate_all.py"
]
def sha(data):return hashlib.sha256(data).hexdigest()
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b: raise ValueError(k)
def audit():
    print('PC only',datetime.now().astimezone().isoformat(), 'readback code',sha(Path(__file__).read_bytes()))
    print('source',history,'response_item tool calls from 2026-12-27T14:44:00Z through this scan; lexical, no OS trace')
    rx=r'(?i)(?:^|[;&| \x60\n])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
    print('pattern',rx)
    calls=hits=0
    result=[]
    with history.open('rb') as src:
        for i,line in enumerate(src,1):
            if b'"response_item"' not in line[:180]:continue
            m=json.loads(line)
            if m['timestamp']<'2026-12-27T14:44:00':continue
            a=m['payload']
            if a.get('type') in ('function_call','custom_tool_call'):
                text=str(a.get('input',a.get('arguments','')))
                cmd=text.split('String.raw')[0]
                found=re.findall(rx,cmd)
                hits+=len(found)
                calls+=1
                print('call',i,m['timestamp'],a['name'],sha(text.encode()),'hits',found,'heads',re.findall(r'\b(?:Get|Test|Select|Format|New|ForEach)-[a-zA-Z]+',cmd))
                if a.get('call_id')==outer:print('one wrapper call',outer,text)
            if a.get('type')=='custom_tool_call_output' and a.get('call_id')==outer:
                print('outer original',i,m['timestamp'],a['call_id'],sha(line))
                result.extend(json.loads(s['text']) for s in a['output'] if s.get('text','').startswith('{"chunk_id":'))
    print('function calls',calls,'lexical hits',hits,'JS helpers, edits and post-scan actions supplemented in delivery')
    eq('outer records for invocation',len(result),1)
    r=result[0]
    print('outer chunk',r.get('chunk_id'))
    eq('outer exit',r.get('exit_code'),0)
    raw=(T/F[18]).read_bytes()
    eq('C19 intake sha256',sha(raw),'2df25366476c44dc02cbf63d5ddfad04c0b83431631868a827f5f80769927df6')
    lines=raw.decode('utf-8').splitlines()
    for n,s in enumerate(lines,1):print('L'+str(n),s)
    eq('wrapper print vs receipt: LF normalization and final print newline',r['output'].replace('\r\n','\n'),raw.decode('utf-8').replace('\r\n','\n')+'\n')
    eq('original request',lines[1],'SCRIPT '+str(T/F[14]))
    eq('script pin',lines[2],'SCRIPT_SHA256 d783fe4ce609c38e5ba4f61a69d2303f192ab885cf392846baed28a92591cdd5')
    eq('PC brackets',[lines[0].split()[0],lines[-1].split()[0]],['PC_START','PC_END'])
    eq('PC end after start',datetime.fromisoformat(lines[-1].split()[1])>=datetime.fromisoformat(lines[0].split()[1]),True)
    eq('SSH exit',lines[-2],'SSH_EXIT 0')
    print('streams merged by original wrapper, full line record above. No independent stderr claim.')
    for j,f in enumerate(F,1):
        role=('premise 0 order and provenance' if j<=10 else 'PC tool' if j==11 else 'premise 0 correction' if j<=14 else 'premise 1 request and transport' if j<=18 else 'premise 1,2 result' if j==19 else 'audit tool' if j==20 else 'premise 1,2 and audit' if j==21 else 'premise 0 retained PC proof' if j<=23 else 'PC tool')
        print('C%02d'%j,role,f)
    for s in (T/F[1]).read_text(encoding='utf-8-sig').splitlines():
        if re.match(r'^C\d+ \| (sha|exec) \| T5',s):
            print('premise 0 ORDER binding',s.split(' | ')[0],s.split(' | ')[2])
    print('context for timestamp only cl958_reviewer_tools_v6/r3/commit_gate.py, tooling source',history)
    for p in (W/'order118_pc.py',Path(__file__)):
        code=p.read_bytes()
        print('tool',p.name,sha(code),[(n.lineno,ast.unparse(n.func)) for n in ast.walk(ast.parse(code)) if isinstance(n,ast.Call) and ast.unparse(n.func).split('.')[-1] in ('open','read_bytes','read_text','unlink','rmdir','remove','system','run','Popen','rename','exec','eval','glob')])
    print('remote receipt L1-L14. PC post-scan output', 'cl1332_mtr_nuplan_118/card27_118_pc01/RESULT_CARD27_118_20261227.md', 'cl1332_mtr_nuplan_118/card27_118_pc01/CLAIMS_RESULT_CARD27_118_20261227.txt')
if __name__=='__main__':
    with (W/'records/readback_card27.txt').open('x',encoding='utf-8') as out,redirect_stdout(out),redirect_stderr(out):
        try:audit()
        except Exception:
            traceback.print_exc()
            sys.exit(1)
