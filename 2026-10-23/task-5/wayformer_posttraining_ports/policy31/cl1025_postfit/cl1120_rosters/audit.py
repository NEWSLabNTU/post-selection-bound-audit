from pathlib import Path
import json,re,hashlib
H=Path(__file__).resolve().parent
T=H.parents[3]
src=Path('C:/Users/12254/.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl')
sha=lambda b:hashlib.sha256(b).hexdigest()
snapshot=src.read_bytes().splitlines()
print('Codex own tool requests only',src.name,'through line',len(snapshot))
print('Lexical matches in requests include quoted examples and scanner patterns. No model text or tool results scanned. JS variables and wrapper defaults resolved by the separate SSH rows and manual scope notes.')
pattern=r'(?<![\w.])(?:rm|mv|del|rmdir|remove-item|move-item|unlink|shutil.rmtree|sudo|kill|pkill|killall|reboot|shutdown|git\s+(?:push|reset|clean)|ssh|scp|rsync|ssh142\.py|ssh_log\.py|Set-Content|Out-File|Tee-Object|WriteAllText|apply_patch)(?![\w.])'
for n,line in enumerate(snapshot,1):
    try:e=json.loads(line)
    except ValueError:print('partial',n);continue
    p=e.get('payload',{})
    if e.get('type')!='response_item' or p.get('type') not in ('custom_tool_call','function_call'):continue
    s=p.get('input',p.get('arguments',''))
    files=sorted(set(re.findall(r'[\w$./\\*-]+\.(?:py|jsonl?|txt|md|sh|diff)\b',s,re.I)))
    role='premise 1-3' if any(k in s for k in ['inputs.py','identity_r2','coverage.py','compare.py','load(\'ssh','records/e2','records/dev','CL1120_B_r2']) else 'tooling' if re.search('audit|patch|Get-FileHash|gate|tool|diagnostic|function|add\\W',s,re.I) else 'context'
    print(n,e['timestamp'],p.get('name'),role,sha(s.encode())[:16],'hits',re.findall(pattern,s,re.I),'literal refs',files)
for log,srcfile,statement in [(T/'cl471_wayformer_training/remote/ssh142_log/2829_10.2.15.142','read142.sh','1,3'),(T/'cl131_post_seed2_tools/phase_b/ssh_log/7366_10.4.42.241','read241.sh','2')]:
    m=json.loads((log/'meta.json').read_bytes())
    print('premise',statement,log,m['start'],m['end'],'rc',m['rc'])
    for name in ('request','stdout','stderr'):
        data=(log/(name+'.txt')).read_bytes()
        print(name,'lines',len(data.splitlines()),'raw disk',sha(data),'SSH',m[name+'_sha256'])
        if name=='request':data=data.replace(b'\r\n',b'\n')
        if sha(data)!=m[name+'_sha256']:raise ValueError(name)
        if name=='request':
            if data!=(H/srcfile).read_bytes():raise ValueError('sent')
            print('remote lexical hits',re.findall(pattern,data.decode(),re.I))
print('PC premise inventory, final report and gate excluded')
for p in sorted([*H.glob('*.py'),*H.glob('*.sh'),H/'PLAN.md',H/'wf_dev.txt',*H.glob('records/*')]):
    if p.name.startswith(('audit','gate')):continue
    role='tooling' if p.name in ['identity.py','diagnostic.py','diagnostic.txt','parser.diff','repair.txt','identity.txt','raw.txt'] else 'premise 2' if p.name in ['dev.txt','wf_dev.txt','read241.sh','e2.txt'] else 'premise 1,3' if p.name in ['read142.sh','identity_r2.py','identity_r2.txt','coverage.py','coverage.txt'] else 'premise 1-3'
    print(role,str(p.relative_to(H)),sha(p.read_bytes()))
