# ev.py  KEY[:a-b[,c-d...]] ...   print identity (from saved page/meta) and line ranges of saved text; -w N wraps long lines at N chars
import sys,json,os,re
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
W=260
args=sys.argv[1:]
if args and args[0]=='-w': W=int(args[1]); args=args[2:]
for a in args:
    k,_,rs=a.partition(':')
    d=os.path.join('fulltext',k)
    m={}
    try: m=json.load(open(os.path.join(d,'meta.json'),encoding='utf-8'))
    except Exception as e: print('NO META',k,e)
    cm=m.get('citation_meta') or {}
    def g(x):
        if isinstance(cm,dict): v=cm.get(x)
        else: v=[(c[1] if isinstance(c,(list,tuple)) else c.get('content')) for c in cm if (c[0] if isinstance(c,(list,tuple)) else c.get('name'))==x] or None
        return v if not isinstance(v,list) else '; '.join(map(str,v[:2]))
    print('=====',k,'|',g('citation_title'),'|',g('citation_author'),'|',g('citation_date') or g('citation_publication_date') or g('citation_online_date'),'|',m.get('arxiv') or m.get('url') or m.get('page') or '')
    p=os.path.join(d,'text.txt')
    if not os.path.exists(p): print('NO TEXT'); continue
    L=open(p,encoding='utf-8',errors='replace').read().replace('\x00','').split('\n')
    if not rs: rs='1-14'
    for r in rs.split(','):
        s,_,e=r.partition('-'); s=int(s); e=int(e or s)
        print('--',s,e,'of',len(L))
        out=[]
        for i in range(s-1,min(e,len(L))):
            t=re.sub(r'\s+',' ',L[i]).strip()
            if t: out.append(t if len(t)<=W else t[:W]+'…')
        print(' / '.join(out) if False else '\n'.join(out))
