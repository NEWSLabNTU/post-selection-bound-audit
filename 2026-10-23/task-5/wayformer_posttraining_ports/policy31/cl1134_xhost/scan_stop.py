"""Inventory this Codex task's tool requests, without copying arguments or results."""
from pathlib import Path
import hashlib,json,re
src=Path('C:/Users/12254/.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl')
raw=src.read_bytes().splitlines()
print('Codex user turn',src.name,681,len(raw),'tool requests only. Includes literal regex patterns, excludes model text and tool results.')
pat=r'(?<![\w.])(?:rm|mv|del|rmdir|remove-item|move-item|unlink|shutil\.rmtree|sudo|kill|pkill|killall|reboot|shutdown|git\s+(?:push|reset|clean)|ssh|scp|rsync|ssh142\.py|ssh_log\.py|Set-Content|Out-File|Tee-Object|WriteAllText|apply_patch|write_text|write_bytes|rename|replace)(?![\w.])'
for n,row in enumerate(raw[680:],681):
    e=json.loads(row)
    p=e.get('payload',{})
    if e.get('type')!='response_item' or p.get('type') not in ('custom_tool_call','function_call'):continue
    s=p.get('input',p.get('arguments',''))
    role='tool' if re.search('scan_stop|diag_route|route_repair',s) else 'premise 1' if re.search('route_a02|DISPATCH|ssh_log|ssh142',s) else 'context'
    refs=sorted(set(re.findall(r'[\w$./\\*-]+\.(?:py|jsonl?|txt|md|sh|diff|tsv|b64)\b',s,re.I)))
    print(n,role,p.get('name'),hashlib.sha256(s.encode()).hexdigest()[:12],re.findall(pat,s,re.I),refs)
print('Resolved local route inventory records/route_sources_a02.tsv. No shell alias or JS expansions. See accompanying report for coverage.')
