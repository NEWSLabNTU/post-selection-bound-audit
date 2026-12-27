"""CL1051 only. Inventory of submissions, plus reviewed files and role map."""
from pathlib import Path
import json,hashlib,re
src=Path.home()/'.codex/sessions/2026/12/12/rollout-2026-12-12T22-17-50-01a26a9e-04c4-7343-b2c4-dd5d75cf25e4.jsonl'
here=Path(__file__).resolve().parent
raw=src.read_bytes()
print('TOOL',src,'prefix bytes',len(raw),'sha256',hashlib.sha256(raw).hexdigest())
rx=re.compile(r'(?i)(?:^|[\s;|&])(?:rm|rmdir|del|erase|move|mv|remove-item|move-item|clear-content|truncate|ssh|scp|rsync|git\s+(?:reset|push|clean)|stop-process|taskkill|invoke-command|start-process|curl|wget)\s+|\.unlink\(|\.rmtree\(|\.remove\(|\*\*\* (?:Delete|Move) File:')
start=hits=count=0
for i,b in enumerate(raw.splitlines(),1):
    x=json.loads(b)
    z=x.get('payload',{})
    if not start and (z.get('type')=='user_message' or z.get('role')=='user') and 'new review' in str(z) and '12cde327a93ae7b087bcf45c875b9a71' in str(z):
        start=i
    if not start or x.get('type')!='response_item' or z['type'] not in ('function_call','custom_tool_call','web_search_call','local_shell_call'):continue
    name=z.get('name',z['type'])
    cmd=z.get('input') or z.get('arguments') or ''
    found=rx.findall(cmd)
    hits+=len(found);count+=1
    print(i,name,'SHA',hashlib.sha256(cmd.encode()).hexdigest(),'observed',found,'expected destructive commands 0','start',repr(cmd[:145]))
print('TOTAL calls',count,'hits',hits,'lines',start,i,'scope: calls as submitted, including patch literals, not tool outputs. No alias expansion or subprocess trace.')
for l in (here/'records/review.txt').read_text(encoding='utf-8-sig').splitlines():
    if l.startswith('SRC '):
        k=l.split()[1]
        role='0' if k.startswith(('receipt','DIS','C0','C1')) else 'A'
        if k in ('D','P','H','items18','scoring','arms','step1a'):role='B'
        if k in ('M','R','A','C01','C06','C10','C16','readings'):role='A/B'
        if k in ('B458','CONSULTATION_DECISIONS','SCIENTIFIC_SOURCES'):role='B/C'
        print('premise '+role,l)
print('Context navigation: CL1051, contract_r3, analysis_spec, governing/projection_sign, womdr, v6 r3. Context tool example CL1047 review_out/scan.py. Tools: own session, PowerShell, python -B, functions.exec, apply_patch, review_out scripts, plan, records, opinion, cl958_reviewer_tools_v6/r3/{commit_gate.py,review_rules.py}, research-core guidance in session.')
print('Significant inputs are indexed above. Outputs and dynamic local helper expansions require manual supplement. No server evidence requested.')
