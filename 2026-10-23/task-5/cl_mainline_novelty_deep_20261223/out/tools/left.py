import json,sys,re
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
done=set(open('records/main/cards/done.txt').read().split())
mf=sys.argv[1]; lv=sys.argv[2]
P=json.load(open(mf,encoding='utf-8'))['papers']
rows=[]
for p in P.values():
    ks=[x['key'] for x in p['cands']]
    if not any(x['level']==lv for x in p['cands']) or set(ks)&done: continue
    if lv!='A' and any(x['level']=='A' for x in p['cands']): continue
    x=[x for x in p['cands'] if x['level']==lv][0]
    rows.append((x.get('field') or x.get('scope') or '',x['key'],(p.get('title') or x.get('title_first_author') or '')[:80]))
rows.sort(key=lambda r:(str(r[0]),r[1])); print(len(rows))
for r in rows: print(' | '.join(map(str,r))[:170])
