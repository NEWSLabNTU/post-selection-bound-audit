import json,re,hashlib,pathlib
src=pathlib.Path('C:/Users/12254/.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl')
rows=src.read_bytes().splitlines()
print(src,3531,len(rows),'tool requests only; literal names and command tokens; excludes results and variable expansion')
pat=r'(?<![\w.])(?:rm|mv|del|rmdir|remove-item|move-item|unlink|shutil\.rmtree|sudo|kill|pkill|killall|reboot|shutdown|git\s+(?:push|reset|clean)|ssh|scp|rsync|ssh142\.py|ssh_log\.py|Set-Content|Out-File|Tee-Object|WriteAllText|apply_patch|write_text|write_bytes|rename|replace|mkdir|probe|run6|add)(?![\w.])'
for n,line in enumerate(rows[3530:],3531):
 a=json.loads(line)
 v=a.get('payload',{})
 if a.get('type')!='response_item' or v.get('type') not in ['custom_tool_call','function_call']:continue
 s=v.get('input',v.get('arguments',''))
 role='tool' if re.search('scan6|gate66|hash|send9',s) else 'premise items 8-11' if re.search('142|mask|ledger|grid|census',s) else 'premise items 1-7' if re.search('241|blind|cl449|cp/|cf\\[',s) else 'background'
 print(n,role,v.get('name'),hashlib.sha256(s.encode()).hexdigest()[:12],re.findall(pat,s,re.I),sorted(set(re.findall(r'[\w$./\\*-]+\.(?:py|jsonl?|txt|md|sh|diff|tsv|b64)\b',s,re.I))))
