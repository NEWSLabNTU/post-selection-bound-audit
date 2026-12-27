import re
R='D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/'
page=open(R+'scratch_1224/cand/try/t2.md',encoding='utf-8').read().split('```claims')[0]
rows=[l for l in page.splitlines() if re.match(r'^\|\**[A-G]-\d\d',l)]
on=set()
for l in rows: on|=set(re.findall(r'[A-G]-\d\d',l.split('|')[1]))
t=[l.rstrip('\n').split('\t') for l in open(R+'first_read_s_donor/records/stops47/STOPS_FINAL.tsv',encoding='utf-8')]
h=t[0]; t=t[1:]
import collections
d=collections.defaultdict(list)
for r in t: d[r[h.index('entry')]].append(dict(zip(h,r)))
print('page rows',len(rows),'entries',len(on))
print(collections.Counter((r['reached'],r['depends_on'],e in on) for e,v in d.items() for r in v))
long=set(re.findall(r'^\|([A-G]-\d\d)\|',open(R+'first_read_s_donor/records/stops47/STOPS_LONG.md',encoding='utf-8').read(),re.M))
print('long not page',sorted(long-on),'page not long',sorted(on-long))
for e,v in sorted(d.items()):
    if e in on: continue
    dep={r['depends_on'] for r in v}
    if dep&{'LABEL','LEDGER','BOTH'}:
        x=v[0]; print(e,len(v),dep,{r['reached'] for r in v},x['file'],[r['line'] for r in v][:12],'|',x['text'][:110],'|',x['stops'],'|',x['main_state'],'|',x['label_free'][:80])
for e in ('E-16','B-21','D-16','F-54','E-19','D-22','E-36','D-19'):
    for r in d[e][:2]: print(e,r)
print(sorted(set(r['depends_on'] for v in d.values() for r in v)))
