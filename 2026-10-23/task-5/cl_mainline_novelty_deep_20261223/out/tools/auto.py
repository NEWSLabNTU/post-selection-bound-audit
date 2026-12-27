# auto.py [-m merged.json] KEY ... : for each candidate print the finder's claim and, next to it, the saved original at the line ranges the finder cited, so I can compare them.
import json,sys,os,re
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
R='.'; a=sys.argv[1:]; mf='records/merged.json'
if a[0]=='-m': mf=a[1]; a=a[2:]
CAP={'c2_fixed':700,'c4_same_info':700,'c5_purpose':1500,'result':1500}
if a[0]=='-s': 
    f=float(a[1]); a=a[2:]; CAP={k:int(v*f) for k,v in CAP.items()}
P=json.load(open(mf,encoding='utf-8'))['papers']
def text(k):
    p=f'fulltext/{k}/text.txt'
    if not os.path.exists(p): p=f'fulltext/{k}/html.txt'
    if not os.path.exists(p): p=f'fulltext/{k}/page.txt'
    return open(p,encoding='utf-8',errors='replace').read().replace('\x00','').split('\n') if os.path.exists(p) else []
def meta(k):
    try: m=json.load(open(f'fulltext/{k}/meta.json',encoding='utf-8'))
    except: return ''
    cm=m.get('citation_meta') or []
    d={}
    if isinstance(cm,dict): cm=list(cm.items())
    for c in cm:
        if isinstance(c,(list,tuple)): d.setdefault(c[0],[]).append(str(c[1]))
    return f"{(d.get('citation_title') or ['?'])[0]} | {(d.get('citation_author') or ['?'])[0]} | {(d.get('citation_date') or d.get('citation_publication_date') or ['?'])[0]}"
for k in a:
    c=None
    for p in P.values():
        for x in p['cands']:
            if x['key']==k: c=x; pp=p; break
        if c: break
    print('\n#####',k,'| META:',meta(k))
    L=text(k)
    if not meta(k).strip('? |'): print('HEAD:',' '.join(t.strip() for t in L[:14])[:300])
    if not c: print('no candidate record'); continue
    print('IN:',c['input_side'][:260]); print('OUT:',c['output_side'][:260])
    for f in ('c2_fixed','c4_same_info','c5_purpose','result'):
        t=c.get(f) or ''
        print(f'[{f}]',t[:420] if f!='result' else t[:700])
        rs=[]
        for m in re.finditer(r'(?<![\d.])(\d{2,5})\s*[-–]\s*(\d{2,5})(?![\d.%])',t):
            s,e=int(m.group(1)),int(m.group(2))
            if s<e and e<=len(L) and e-s<400 and not (1900<=s<=2030 and 1900<=e<=2030): rs.append((s,e))
        for m in re.finditer(r'(?:from|about|line|~)\s*(?:line\s*)?~?(\d{3,5})(?!\s*[-–\d.])',t):
            s=int(m.group(1)); 
            if s<len(L): rs.append((s,s+30))
        cap=CAP[f]; used=0; seen=[]
        for s,e in rs:
            if any(s>=x and e<=y for x,y in seen): continue
            seen.append((s,e))
            if used>=cap: break
            q=re.sub(r'\s+',' ',' '.join(L[s-1:e]))[:max(300,cap-used)]
            used+=len(q); print(f'   >{s}-{e}: {q}')
