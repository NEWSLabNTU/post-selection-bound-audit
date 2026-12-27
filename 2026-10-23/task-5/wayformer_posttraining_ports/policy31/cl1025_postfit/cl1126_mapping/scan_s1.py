from pathlib import Path
import hashlib,json,re
H=Path(__file__).resolve().parent
T=H.parents[3]
src=Path('C:/Users/12254/.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl')
raw=src.read_bytes().splitlines()
print('Codex user turn',src.name,522,len(raw),'tool requests only. Includes literal regex patterns, excludes model text and tool results.')
pat=r'(?<![\w.])(?:rm|mv|del|rmdir|remove-item|move-item|unlink|shutil.rmtree|sudo|kill|pkill|killall|reboot|shutdown|git\s+(?:push|reset|clean)|ssh|scp|rsync|ssh142\.py|ssh_log\.py|Set-Content|Out-File|Tee-Object|WriteAllText|apply_patch)(?![\w.])'
for n,row in enumerate(raw[521:],522):
    e=json.loads(row)
    p=e.get('payload',{})
    if e.get('type')!='response_item' or p.get('type') not in ('custom_tool_call','function_call'):continue
    s=p.get('input',p.get('arguments',''))
    role='tool' if 'scan_s1.py' in s else 'premise 1-3' if re.search('verify_s1|read243_s1|7376|st_e_02|SUPP|root_evidence|ssh_log.py 10',s) else 'context'
    refs=sorted(set(re.findall(r'[\w$./\\*-]+\.(?:py|jsonl?|txt|md|sh|diff|tsv|b64)\b',s,re.I)))
    print(n,role,p.get('name'),hashlib.sha256(s.encode()).hexdigest()[:12],re.findall(pat,s,re.I),refs)
print('Resolved dependencies are listed in pre_s1.txt and result_s1.txt. Previous 2829 output is PC input only.')
L=T/'cl131_post_seed2_tools/phase_b/ssh_log/7376_10.4.42.243'
for name in ['request.txt','stdout.txt','stderr.txt','meta.json']:
    data=(L/name).read_bytes()
    print('premise 1-3',L/name,'lines',len(data.splitlines()),hashlib.sha256(data).hexdigest())
    if name=='request.txt':print('remote patterns',re.findall(pat,data.decode(),re.I))
for f in sorted([*H.glob('*s1*'),H/'PLAN_CL1127_S1.md',*H.glob('records/*s1*')]):
    if f.name.startswith('scan_s1'):continue
    print('premise 1-3',f.name,hashlib.sha256(f.read_bytes()).hexdigest())
for tag,count in [(' M2a ',20),(' M2b ',20),(' M2c ',20),('^FIELDS ',20),('^EXISTS ',20)]:
    found=len(re.findall(tag,(H/'records/result_s1.txt').read_text(encoding='utf-8-sig'),re.M))
    print(tag,'expected',count,'observed',found)
    if found!=count:raise ValueError(tag)
print('END')
