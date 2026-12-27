# -*- coding: utf-8 -*-
"""List papers that were only seen as abstracts or could not be opened: merges the finders' lists, drops wrong downloads
and papers another finder did open, removes duplicates. Output: records/main/unread_list.md and unread.json"""
import io,json,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf-8')
import cards
R=cards.ROOT; M=os.path.join(R,'records','main')
m=json.load(io.open(os.path.join(R,'records','merged.json'),encoding='utf-8'))
nt=lambda s: re.sub(r'[^a-z0-9]','',(s or '').lower())
def nid(s):
    s=(s or '').lower(); a=re.search(r'\d{4}\.\d{4,5}',s); d=re.search(r'10\.\d{4,9}/[^\s;,()]+',s)
    return a.group(0) if a and not d else (d.group(0) if d else '')
op_id=set(); op_t=set()
for p in m['papers'].values():
    if p['opened_by']:
        op_t.add(nt(p['title'])[:45]); op_id|={nid(i) for i in p['ids'] if nid(i)}
for c in cards.load(): op_t.add(nt(c['id_']['title'])[:45]); op_id.add(nid(c['id_'].get('id')))
op_id|={nid(e['id']) for e in json.load(io.open(os.path.join(M,'extra_opened.json'),encoding='utf-8'))}; op_id.discard('')
BAD=re.compile(r'wrong|unrelated|not re-?read here|already in round|round-1|round 1|different paper|overwritten|ignored|fetched again|lead id|stored under|title not (captured|recorded)|not resolved|news article|secondary summary only',re.I)
KEEP=re.compile(open(os.path.join(M,'unread_keep.txt'),encoding='utf-8').read().strip() if os.path.exists(os.path.join(M,'unread_keep.txt')) else r'(?!)')
seen={}; drop=[]
for a in m['abstract_only']:
    t=(a.get('title') or '').strip(); i=(a.get('id') or '').strip(); w=(a.get('why') or '').strip(); k=nid(i) or nt(t)[:45]
    if not KEEP.search(i+' '+t):
        if BAD.search(w) or BAD.search(t): drop.append(('bad',i,t)); continue
        if (nid(i) and nid(i) in op_id) or (len(nt(t))>25 and nt(t)[:45] in op_t): drop.append(('opened',i,t)); continue
    j=next((x for x in seen if x==k or (len(nt(t))>30 and nt(seen[x]['title'])[:40]==nt(t)[:40])),None)
    if j is None: seen[k]={'id':i,'title':t,'why':w}
def st(w):
    w=w.lower()
    if re.search(r'body saved|pdf saved|saved,|scan(ned)? |unreadable|keyword|only the title',w): return '有存档，正文未读或不可读'
    if re.search(r'abstract',w): return '只读过摘要'
    return '未能访问'
DROP=re.compile('|'.join(l.strip() for l in io.open(os.path.join(M,'unread_drop.txt'),encoding='utf-8') if l.strip()))
hit={k:v['title'] for k,v in seen.items() if DROP.search(v['title'])}; print('listed in 3.1 or 3.2, or duplicate:',len(hit))
for k in hit: del seen[k]
seen['2401.10313']={'id':'arXiv:2401.10313','title':'Hacking Predictors Means Hacking Cars: Using Sensitivity Analysis to Identify Trajectory Prediction Vulnerabilities for Autonomous Driving Security','why':'body saved, not read'}
L=[]
for v in seen.values(): v['state']=st(v['why'])
for s_ in ('只读过摘要','有存档，正文未读或不可读','未能访问'):
    x=[v for v in seen.values() if v['state']==s_]; L.append('**%s（%d 项）**\n'%(s_,len(x)))
    for v in sorted(x,key=lambda v:v['title'].lower()): L.append('- %s；%s'%(re.sub(r'\s+',' ',v['title']).replace('|','/'),v['id'].split(' (key')[0]))
    L.append('')
io.open(os.path.join(M,'unread_list.md'),'w',encoding='utf-8',newline='\n').write('\n'.join(L))
json.dump(list(seen.values()),io.open(os.path.join(M,'unread.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(len(m['abstract_only']),'kept',len(seen),'dropped',len(drop))
if '-d' in sys.argv:
    for d in drop: print(d)
