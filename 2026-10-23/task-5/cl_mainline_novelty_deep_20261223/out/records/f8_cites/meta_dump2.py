import sys,os,re
root=sys.argv[1]
for k in sys.argv[2:]:
    try: s=open(os.path.join(root,k,'meta.json'),encoding='utf-8').read()
    except Exception as e: print(k,'NOFILE'); continue
    vals=re.findall(r'"citation_(title|author|date|publication_date|arxiv_id|doi)"\s*,\s*"((?:[^"\\]|\\.)*)"',s) or re.findall(r'"citation_(title|author|date|publication_date|arxiv_id|doi)"\s*:\s*\[?\s*"((?:[^"\\]|\\.)*)"',s)
    d={}
    for a,b in vals: d.setdefault(a,b)
    print(k,'|',d.get('arxiv_id',d.get('doi','')),'|',d.get('title','')[:125],'|',d.get('author','')[:35],'|',d.get('date',d.get('publication_date',''))[:10])
