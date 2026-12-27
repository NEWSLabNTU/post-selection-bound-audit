from pathlib import Path
import hashlib,json,re
src=Path('C:/Users/12254/.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl')
raw=src.read_bytes().splitlines()
print('Codex',src.name,833,len(raw),'tool requests only, words include regex literals, no model text/results or variable expansion')
pat=r'(?<![\w.])(?:rm|mv|del|rmdir|remove-item|move-item|unlink|shutil\.rmtree|sudo|kill|pkill|killall|reboot|shutdown|git\s+(?:push|reset|clean)|ssh|scp|rsync|ssh142\.py|ssh_log\.py|Set-Content|Out-File|Tee-Object|WriteAllText|apply_patch|write_text|write_bytes|rename|replace|net39)(?![\w.])'
for n,row in enumerate(raw[832:],833):
 e=json.loads(row)
 p=e.get('payload',{})
 if e.get('type')!='response_item' or p.get('type') not in ('custom_tool_call','function_call'):continue
 s=p.get('input',p.get('arguments',''))
 role='tool' if re.search('scan39|audit39',s) else 'premise 1,2' if re.search('739|probe|net39|pc_source|d39|32013|STEP1|a118|index241',s) else 'context'
 refs=sorted(set(re.findall(r'[\w$./\\*-]+\.(?:py|jsonl?|txt|md|sh|diff|tsv|b64)\b',s,re.I)))
 print(n,role,p.get('name'),hashlib.sha256(s.encode()).hexdigest()[:12],re.findall(pat,s,re.I),refs)
q=Path(__file__).resolve().parent
for name in ['probe118_39.sh','probe243_39.sh','probe241_39.sh','index241_39.sh']:
 print(name,'premise 1' if '118' in name else 'premise 2','verb search',re.findall(pat,(q/name).read_text(),re.I))
