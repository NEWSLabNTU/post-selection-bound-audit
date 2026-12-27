import json,sys,os
sys.stdout.reconfigure(encoding='utf-8')
for k in sys.argv[1:]:
    p='fulltext/'+k+'/meta.json'
    if not os.path.exists(p): print(k,'| NO META'); continue
    m=json.load(open(p,encoding='utf-8'))
    s=json.dumps(m,ensure_ascii=False)
    def find(o,names,out):
        if isinstance(o,dict):
            for a,b in o.items():
                if a in names and isinstance(b,(str,list)): out.append((a,str(b)[:140]))
                find(b,names,out)
        elif isinstance(o,list):
            for b in o: find(b,names,out)
    out=[]; find(m,{'citation_title','citation_author','url','citation_doi','citation_arxiv_id','doi','citation_date','citation_publication_date','citation_journal_title','citation_conference_title'},out)
    seen=set(); print(k,'|',[x for x in out if not(x[0] in seen or seen.add(x[0]))])
