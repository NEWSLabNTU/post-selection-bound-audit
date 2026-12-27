from pathlib import Path
import hashlib,json,re
H=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl')
raw=src.read_bytes().splitlines()
print('Codex request scan',src.name,339,len(raw),'tool inputs only. Literal hits include quoted source code and regexes.')
pat=r'(?<![\w.])(?:rm|mv|del|rmdir|remove-item|move-item|unlink|shutil.rmtree|sudo|kill|pkill|killall|reboot|shutdown|git\s+(?:push|reset|clean)|ssh|scp|rsync|ssh142\.py|ssh_log\.py|Set-Content|Out-File|Tee-Object|WriteAllText|apply_patch)(?![\w.])'
for n,row in enumerate(raw[338:],339):
    e=json.loads(row)
    p=e.get('payload',{})
    if e.get('type')!='response_item' or p.get('type') not in ('custom_tool_call','function_call'):continue
    s=p.get('input',p.get('arguments',''))
    role='tool' if re.search('repair|diag.py|scan.py|audit.py',s) else 'premise 1-2' if re.search('step0_r2|make_frozen|receipt_inventory_v2|DISPATCH|launch_preconditions',s) else 'context'
    refs=sorted(set(re.findall(r'[\w$./\\*-]+\.(?:py|jsonl?|txt|md|sh|diff|tsv|b64)\b',s,re.I)))
    print(n,role,p.get('name'),hashlib.sha256(s.encode()).hexdigest()[:12],re.findall(pat,s,re.I),refs)
print('Dynamic receipt source names, archive members and hashes follow in root_evidence.tsv and step0_r2.txt. Earlier SSH record 2829 is a PC input.')
for f in sorted([*H.glob('*.py'),*H.glob('*.md'),*H.glob('records/*')]):
    if f.name.startswith('scan.'):continue
    print('premise 1-2' if f.name in ['root_evidence.tsv','step0_r2.txt','step0_r2.py','PLAN.md','pre.txt'] else 'tool',f.name,hashlib.sha256(f.read_bytes()).hexdigest())
