import json,os,sys
root=sys.argv[1]
want=sys.argv[2:]
for k in want:
    p=os.path.join(root,k,'meta.json')
    try: m=json.load(open(p,encoding='utf-8'))
    except Exception as e: print(k,'ERR',e); continue
    s=json.dumps(m,ensure_ascii=False)
    def find(o,key,out):
        if isinstance(o,dict):
            for a,b in o.items():
                if a==key: out.append(b)
                find(b,key,out)
        elif isinstance(o,list):
            for b in o: find(b,key,out)
    t=[];a=[];d=[]
    find(m,'citation_title',t);find(m,'citation_author',a);find(m,'citation_date',d)
    f=lambda x:(x[0][0] if isinstance(x[0],list) and x[0] else x[0]) if x else ''
    print(k,'|',str(f(t))[:130],'|',str(f(a))[:40],'|',str(f(d))[:10])
