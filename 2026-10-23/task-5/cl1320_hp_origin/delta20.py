from pathlib import Path
import hashlib, json, re

def sha(x):
    return hashlib.sha256(x).hexdigest()

def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x != y:
        raise ValueError(k)

root=Path('cl131_post_seed2_tools/phase_b/ssh_log/9672_10.4.42.241')
meta=(root/'meta.json').read_bytes()
eq('meta',sha(meta),'a47d7a7ceb1c09c782613991d47ee756307f690f939a45587d243fbf244b297e')
m=json.loads(meta)
eq('rc',m['rc'],0)
raw=(root/'stdout.txt').read_bytes()
eq('stdout',sha(raw),m['stdout_sha256'])
eq('request LF',sha((root/'request.txt').read_text(encoding='utf8').encode()),m['request_sha256'])
eq('original',sha(Path('cl1318_hp_origin/admin18.sh').read_bytes()),m['request_sha256'])
lines=raw.decode('ascii').splitlines()
eq('identity',lines[2:4],['newslab-server-241','1000090'])
end=lines.index('END_COMPUTE')
print('time',lines[1],'compute',lines[5:end],'busy',end>5)
data=json.loads(lines[end+1])
prior=Path('cl1319_hp_origin/STATUS_CL1319_r2.md').read_bytes()
eq('C14',sha(prior),'7faad53ec7fa5144dd535605182ea1bb80d5ccf4acd8fe0b17d43a59bb9e9fc3')
check=Path('cl_mainline_review_1319_20261217/CHECK_1319.txt').read_bytes()
eq('C35',sha(check),'bb52f0f1ffd400534f5f286ec03d8d0fc90a228310b9faeba42e39f97c3e6450')
old,partial,wf,retained=[int(n.replace(',','')) for n in re.findall(r'\d{1,3}(?:,\d{3}){3}',prior.decode('utf-8-sig').splitlines()[22])[:4]]
banks,previous=map(int,re.search(r'Three Dense banks, bytes (\d+) residual vs stated HP\+WF overlap scenario (\d+)',check.decode('utf-8-sig')).groups())
eq('old retained less banks',retained-banks,previous)
now=data['ram']['MemAvailable']
diff=now-old
print('available',now,'delta',diff,'HP partial strict residual',partial+diff,'with WF',wf+diff,'with retained excess',retained+diff,'also all three new banks',previous+diff)
print('Only incremental future demand. Not a measured peak, effective allowance or activation.')
print('Observer spare FD',data['rlimits']['NOFILE'][0]-data['fd_used'])
for name,fs in data['filesystems'].items():
    print(name,'physical',fs['avail'],'own quota',fs['user_own'],fs['group_own'])
src=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
with src.open('rb') as stream:
    for line in stream:
        if b'"ordinal":' not in line or b'custom_tool_call' not in line:continue
        z=json.loads(line)
        if z.get('ordinal',0)<4403 or z.get('type')!='response_item' or z['payload'].get('type')!='custom_tool_call':continue
        q=z['payload'].get('input','')
        print('tool',z['ordinal'],sha(q.encode()),re.findall(r'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b',q))
