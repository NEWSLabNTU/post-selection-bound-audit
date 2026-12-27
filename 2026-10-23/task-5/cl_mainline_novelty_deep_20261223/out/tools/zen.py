"""Query the public Zenodo API, print records, and append one line per query to the search log."""
import sys,json,re,time,io,os,urllib.request,urllib.parse
sys.stdout.reconfigure(encoding='utf-8')
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for q in sys.argv[1:]:
    u='https://zenodo.org/api/records?'+urllib.parse.urlencode({'q':q,'size':15,'sort':'bestmatch'})
    r=None
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'literature-check/1.0'}),timeout=40) as f: d=json.load(f); st=200
    except Exception as e: d={'hits':{'total':None,'hits':[]}}; st=str(e)
    h=d['hits']['hits']; print('==',q,'| hits',d['hits']['total'],st)
    for x in h: print('  ',x['id'],x['metadata'].get('publication_date'),x['metadata'].get('access_right'),x['metadata']['resource_type'].get('type'),'|',x['metadata']['title'][:120],'|',(x['metadata'].get('creators') or [{}])[0].get('name'))
    with io.open(os.path.join(R,'records','searchlog','main_zenodo.jsonl'),'a',encoding='utf-8') as f: f.write(json.dumps({'time':time.strftime('%Y-%m-%dT%H:%M:%S+08:00'),'who':'main_a','kind':'search','scope':'1','channel':'zenodo','query':q,'from':None,'to':None,'hits':d['hits']['total'],'returned':len(h),'status':st},ensure_ascii=False)+'\n')
    time.sleep(1)
