"""Count this session's finder agents and the tools they called, from the harness transcripts of my three workflow runs."""
import json,sys,glob,os,collections
sys.stdout.reconfigure(encoding='utf-8')
B='C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/872c300e-77fd-4ac5-8c01-f3f32c6c5c7e/subagents/workflows'
T=collections.Counter()
for w in ('wf_d9c50734-08c','wf_e9f85919-573','wf_a492d50a-e69'):
    fs=glob.glob(B+'/'+w+'/agent-*.jsonl'); c=collections.Counter(); t=[]
    for f in fs:
        seen=set()
        for l in open(f,encoding='utf-8'):
            try: r=json.loads(l)
            except Exception: continue
            if r.get('timestamp'): t.append(r['timestamp'])
            m=r.get('message') or {}
            if isinstance(m.get('content'),list):
                for x in m['content']:
                    if isinstance(x,dict) and x.get('type')=='tool_use' and x['id'] not in seen: seen.add(x['id']); c[x['name']]+=1
    T.update(c); print(w,'agents',len(fs),'calls',sum(c.values()),dict(c),min(t),max(t))
print('all',sum(T.values()),dict(T))
