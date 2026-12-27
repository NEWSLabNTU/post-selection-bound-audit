"""Codex session call ledger; input is the current session only. Do not expose message or tool outputs."""
from pathlib import Path
import json,re,hashlib,os
tid='01a26a9e-04c4-7343-b2c4-dd5d75cf25e4'
src=Path.home()/'.codex/sessions/2026/12/12'/('rollout-2026-12-12T22-17-50-'+tid+'.jsonl')
here=Path(__file__).resolve().parent
raw=src.read_bytes()
print('SOURCE',src,'bytes',len(raw),'sha256',hashlib.sha256(raw).hexdigest())
rx=re.compile(r'(?i)(?:^|[\s;|&])(?:rm|rmdir|del|erase|move|mv|remove-item|move-item|clear-content|truncate|ssh|scp|rsync|git\s+(?:reset|push|clean)|stop-process|taskkill|invoke-command|start-process|curl|wget)\b|\.unlink\(|\.rmtree\(|\.remove\(|\*\*\* (?:Delete|Move) File:')
count=hits=0
for i,b in enumerate(raw.splitlines(),1):
    x=json.loads(b)
    if x.get('type')!='response_item':continue
    z=x['payload']
    if z['type'] not in ('function_call','custom_tool_call','web_search_call','local_shell_call'):continue
    name=z.get('name',z['type'])
    cmd=z.get('input') or z.get('arguments') or ''
    found=rx.findall(cmd)
    hits+=len(found);count+=1
    print(i,name,'SHA',hashlib.sha256(cmd.encode()).hexdigest(),'observed',found,'expected destructive commands 0','start',repr(cmd[:125]))
print('TOTAL calls',count,'hits',hits,'through line',i,'scope: calls as submitted, including patch literals, not outputs or private messages. No shell alias expansion or subprocess trace.')
print('Inventory from Codex calls + audit SOURCE and EXPECT lines. Named paths in UNREAD are strings, no filesystem probe.')
for l in (here/'records/audit.txt').read_text(encoding='utf-8-sig').splitlines():
    if l.startswith('SOURCE '):
        name=l.split()[1]
        group={'DIS':'0','C01':'A/B','C02':'0/C','C04':'A/B','C05':'A1','C07':'B','C08':'B','C09':'A3','C10':'B','C14':'A/B','M':'A/B','R':'A/B','A':'A/B','P':'A2/A4','PS':'A1','AM':'A1','noiseReg':'A4','NA':'A4','cost':'A2','joint_main':'A1','arms':'A1','readings':'A1/A4/A5/A6/B','step1a':'A1/A5/B','release':'A3','preflight':'A2','scoring':'A2','seed_main':'A2/A3','wrappers':'A2','noise':'A2/A3/A4','receipts':'A2','RR':'0','C18':'0','base':'A2','pred':'A2','ndp':'A2','dense':'A2','nms':'A2','common':'A3','items18':'A2','item12':'A1','IS':'A1'}
        print('premise '+group[name] if name in group else 'context',l)
print('Context includes the in-scope sha-only dependency inventory in records/audit.txt, indexed by its contract or R1 tag. No substantive inference from hash-only inputs.')
print('Tooling: research-core/SKILL.md, cl635_skills_release_active/ENVIRONMENT.md, cl958_reviewer_tools_v6/r3/{README_v6.md,commit_gate.py,review_rules.py}, current rollout, Python, PowerShell, functions.exec + apply_patch, review_out scripts, records, plan, review draft. Dispatch receipt adjacent to DIS supports 0.')
print('Listed for navigation: dispatch directory, CL436 governing and womdr code, CL275, CL337, v6 r3, R1 receipt names. Root AGENTS.md existence probe during initial dispatch intake. No evidence taken from directory listings.')
