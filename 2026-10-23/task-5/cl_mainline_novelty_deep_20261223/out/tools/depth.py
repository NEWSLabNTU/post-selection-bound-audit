"""How many opened papers the finders marked as only partly read (rounds 2 and 3 recorded read_depth; round 1 did not)."""
import json,sys,collections,os
sys.stdout.reconfigure(encoding='utf-8')
B='C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/872c300e-77fd-4ac5-8c01-f3f32c6c5c7e/subagents/workflows'
M=json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'records','merged.json'),encoding='utf-8'))
k2p={k:i for i,p in M['papers'].items() for k in p['keys']}
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cards
carded={k2p.get(c['key'],c['key']) for c in cards.load()}
d={}
for w in ('wf_d9c50734-08c','wf_e9f85919-573','wf_a492d50a-e69'):
    r=collections.Counter()
    for l in open(B+'/'+w+'/journal.jsonl',encoding='utf-8'):
        v=json.loads(l).get('result') or {}
        if not isinstance(v,dict): continue
        for o in v.get('opened',[]):
            x=o.get('read_depth'); r[x]+=1
            p=k2p.get(o.get('key'))
            if p: d.setdefault(p,set()).add(x)
    print(w,dict(r))
un=[p for p in d if p not in carded]
c=collections.Counter()
for p in un:
    s=d[p]
    c['experiments' if 'experiments_read' in s else ('not recorded' if s=={None} else 'partial only')]+=1
print('papers',len(d),'uncarded',len(un),dict(c))
