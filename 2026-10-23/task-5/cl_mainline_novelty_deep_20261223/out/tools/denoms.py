"""Counts per search scope: papers opened, papers that could make the comparison, papers that did (levels after my own check)."""
import io,json,os,re,sys,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf-8')
import cards
R=cards.ROOT; M=os.path.join(R,'records','main')
n=lambda s: re.sub(r'[^a-z0-9]','',(s or '').lower())[:50]
cs=cards.load(); K={c['key']:c for c in cs}; T={n(c['id_'].get('title')):c for c in cs}
ids={}
for c in cs:
    i=(c['id_'].get('id') or '').lower().replace('arxiv:','').replace('doi:','')
    if i: ids[i]=c
m=json.load(io.open(os.path.join(R,'records','merged.json'),encoding='utf-8'))
over=json.load(io.open(os.path.join(M,'level_override.json'),encoding='utf-8')) if os.path.exists(os.path.join(M,'level_override.json')) else {}
rows=[]; used=set()
def nid(s): return re.sub(r'v\d+$','',(s or '').lower().replace('arxiv:','').replace('doi:','').replace('https://doi.org/','').strip())
groups={}
for p in m['papers'].values():
    ob=p['opened_by']
    if not ob: continue
    c=next((K[k] for k in p['keys'] if k in K),None) or T.get(n(p['title'])) or next((ids[nid(i)] for i in p['ids'] if nid(i) in ids),None)
    gid=c['key'] if c else (nid(p['ids'][0]) or n(p['title']))
    g=groups.setdefault(gid,{'title':p['title'],'scope':[],'could':False,'lv':'none','keys':[],'c':c})
    g['keys']+=p['keys']; g['scope']+=[str(o.get('scope') or '?')[0] for o in ob]
    g['could']|=any(o.get('could_compare') for o in ob)
    lv=[x['level'] for x in p['cands']]+[o['level'] for o in ob]
    b=min(lv,key=lambda x:['A','B','C','D','none'].index(x)); g['lv']=min(g['lv'],b,key=lambda x:['A','B','C','D','none'].index(x))
for e in json.load(io.open(os.path.join(M,'extra_opened.json'),encoding='utf-8')):
    c=K.get(e['key']); gid=c['key'] if c else nid(e['id'])
    g=groups.setdefault(gid,{'title':e['key'],'scope':[],'could':False,'lv':'none','keys':[],'c':c})
    g['scope'].append(e['scope']); g['could']|=e['could_compare']; g['keys'].append(e['key'])
for c in cs:
    if c['key'] not in groups: groups[c['key']]={'title':c['id_']['title'],'scope':[c['scope']],'could':True,'lv':c['level'],'keys':[c['key']],'c':c}
out=collections.defaultdict(collections.Counter)
for gid,g in groups.items():
    c=g['c']; sc=c['scope'] if c else collections.Counter(g['scope']).most_common(1)[0][0]
    if sc not in '1234': sc='4'
    lv=c['level'] if c else ('C*' if g['lv'] in 'ABCD' and g['lv']!='none' else 'none')
    if any(k in over for k in g['keys']): lv=over[next(k for k in g['keys'] if k in over)]
    g['final']=lv; g['sc']=sc; out[sc]['opened']+=1
    if g['could'] or c: out[sc]['could']+=1
    out[sc][lv]+=1
tot=collections.Counter()
print('scope opened could A B C D C*')
for s in '1234':
    o=out[s]; tot.update(o); print(s,o['opened'],o['could'],o['A'],o['B'],o['C'],o['D'],o['C*'],'none',o['none'])
print('all',tot['opened'],tot['could'],tot['A'],tot['B'],tot['C'],tot['D'],tot['C*'],'none',tot['none'])
json.dump({s:dict(o) for s,o in out.items()},io.open(os.path.join(M,'denoms.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
if '-l' in sys.argv:
    for g in groups.values():
        if g['final']=='C*': print('C*',g['sc'],g['keys'][0],g['title'][:80],g['lv'])
