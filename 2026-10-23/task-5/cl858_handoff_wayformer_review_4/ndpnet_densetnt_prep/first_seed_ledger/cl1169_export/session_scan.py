from pathlib import Path
import json,re,hashlib,collections
from copier import sha
o=Path(__file__).resolve().parent
t=o.parents[3]
session=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-02-30-01a26fb6-563a-7ef3-ba9b-254c24511ea7.jsonl'
print('CODEX source',session.name,'starting CL1169 through last complete input at scan time')
danger=re.compile(r'(?i)(?<![\w.-])(?:rm|del|erase|kill|pkill|killall|sudo|rmdir|reboot|shutdown|systemctl|remove-item|move-item|stop-process|git\s+(?:push|reset|clean)|unlink|rmtree|truncate|drop\s+table)\b')
start=False
tokens=set()
for n,line in enumerate(session.open(encoding='utf8'),1):
    try:a=json.loads(line)
    except ValueError:continue
    if a.get('type')!='response_item':continue
    p=a['payload']
    if p.get('role')=='user' and p['type']=='message':
        state=p['content'][0].get('text','')
        if 'e76ee0ef34319a2' in state:start=True
        if start and 'environment_context' not in state:
            print('USER',n,a['timestamp'],state[:540].replace('\n',' '))
    if not start or p['type'] not in ('function_call','custom_tool_call'):continue
    data=p.get('input',p.get('arguments',''))
    if p['name']=='sleep':continue
    tokens.update(re.findall(r'[\w.-]+\.(?:md|sh|py|ps1|tsv|json|txt|bin|sqlite)\b',data,re.I))
    print('TOOL CALL',n,a['timestamp'],p['name'],hashlib.sha256(data.encode()).hexdigest(),data[:114].replace('\n',' '))
    for i,l in enumerate(data.splitlines(),1):
        if danger.search(l):print('LEXICAL',n,i,danger.findall(l),l[:130])
assert start
print('CUTOFF',n,'literal and interpolated references (includes script source)',sorted(tokens))
mapping={}
for p in sorted((o/'records').glob('*.txt')):
    if p.name.startswith(('session','gate','report')):continue
    for num,host in re.findall(r'\[ssh_log\] #(\d+) host=10\.4\.42\.(24[13]) rc=',p.read_text('utf-8-sig',errors='replace')):
        mapping[int(num),host]=p.name
calls=[json.loads(x) for x in (o/'relay_pc/calls.jsonl').read_bytes().splitlines()]
for c in calls:mapping[c['n'],c['host'][-3:]]=c['script']
removed={}
for p in sorted((o/'records').glob('cleanup_0?_a.json')):
    for j in json.loads(p.read_bytes())['items']:removed[Path(j['path'])]=j
print('SSH root cl131_post_seed2_tools/phase_b/ssh_log. Each line gives role, request and output line ranges and hash, wrapper timestamps and rc.')
counts=collections.Counter()
for (n,host),ref in sorted(mapping.items()):
    d=t/'cl131_post_seed2_tools/phase_b/ssh_log'/('%04d_10.4.42.%s'%(n,host))
    m=json.loads((d/'meta.json').read_bytes())
    assert m['host']==('10.4.42.'+host)
    counts[(host,m['rc'])]+=1
    role='premise 1-4'
    if 'monitor' in ref or 'progress' in ref:role='context'
    print('SSH',role,d.name,ref,m['start'],m['end'],m['rc'])
    for key in ('request','stdout','stderr','meta'):
        path=d/(key+('.json' if key=='meta' else '.txt'))
        if not path.exists():
            j=removed[path]
            assert key in ('request','stdout')
            expected='1..4'
            print(key,expected,'PC bulk released',j['size'],j['sha'],m[key+'_sha256'])
            continue
        data=path.read_bytes()
        normalized=data.replace(b'\r\n',b'\n') if key=='request' else data
        digest=hashlib.sha256(normalized).hexdigest()
        if key!='meta':assert digest==m[key+'_sha256'],str(path)
        print(key,('1..'+str(len(data.splitlines()))) if data else 'empty',len(data),digest)
        if key=='request':
            for i,l in enumerate(data.decode('utf8').splitlines(),1):
                if danger.search(l):print('REMOTE_LEXICAL',n,i,danger.findall(l))
print('SUMMARY',counts,'calls',len(mapping),'relay attempts',len(calls))
print('PC generated metadata summary: per-call JSON and .fetch.sh recorded via calls.jsonl, TRANSPORT.tsv and matching SSH requests; local fixture results in test_x*.txt')
for p in sorted(list(o.glob('*'))+list((o/'records').glob('*'))):
    if not p.is_file() or p.name.startswith(('session','gate','DELIVERY','CLAIMS')):continue
    role='tooling' if p.suffix in ('.sh','.py','.ps1','.md') else ('context' if 'monitor' in p.name or 'progress' in p.name else 'premise 1-4')
    print('PC',role,p.relative_to(o),p.stat().st_size,sha(p))
print('No process memory, other sessions, or system-wide events scanned. Final PC-only gate and disclosure after cutoff.')
