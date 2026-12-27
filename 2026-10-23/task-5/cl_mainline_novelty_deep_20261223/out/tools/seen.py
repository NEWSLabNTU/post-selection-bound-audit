# seen.py ID_OR_TITLE_PART ...  -> tells whether a paper was already opened in round 1 (key, best level). Read-only.
import json,sys,os,re
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
m=json.load(open(os.path.join(R,'records','merged.json'),encoding='utf-8'))['papers']
for q in sys.argv[1:]:
    n=re.sub(r'(?i)^arxiv:','',q).lower(); hit=0
    for k,p in m.items():
        s=(str(p.get('title'))+' '+' '.join(map(str,p.get('ids') or []))+' '+' '.join(map(str,p.get('keys') or []))).lower()
        if n in s:
            lv=sorted({str(o.get('level')) for o in p['opened_by']}|{str(c.get('level')) for c in p['cands']})
            print('SEEN',q,'|',p['title'][:90],'|',p.get('ids'),'| keys',p.get('keys'),'| claimed',lv); hit+=1
            if hit>=5: break
    if not hit: print('NEW ',q)
