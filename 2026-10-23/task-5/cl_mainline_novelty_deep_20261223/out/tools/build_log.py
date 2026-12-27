# -*- coding: utf-8 -*-
"""Build SEARCH_LOG_NOVELTY_DEEP_20261223.json.
Index searches, citation steps and page fetches come from records/searchlog/*.jsonl (written by tools/lit.py at call time).
Web searches come from the harness transcripts of this session and of my three workflow runs, so the query text is exact."""
import io,json,os,re,sys,glob,collections,datetime
sys.stdout.reconfigure(encoding='utf-8')
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S='C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/872c300e-77fd-4ac5-8c01-f3f32c6c5c7e'
API={'openalex':'api.openalex.org','arxiv':'export.arxiv.org','crossref':'api.crossref.org','s2':'api.semanticscholar.org','s2-graph':'api.semanticscholar.org','zenodo':'zenodo.org','europepmc':'www.ebi.ac.uk'}
def local(ts): return (datetime.datetime.fromisoformat(ts[:19])+datetime.timedelta(hours=8)).isoformat()+'+08:00'
recs=[]; fetch=collections.Counter(); bad=collections.OrderedDict()
for p in sorted(glob.glob(os.path.join(R,'records','searchlog','*.jsonl'))):
    n=os.path.basename(p)
    if n=='main_web.jsonl': continue
    for l in io.open(p,encoding='utf-8'):
        r=json.loads(l); st=str(r['status']); ok=st in('200','ok')
        if r['kind']=='open':
            fetch[(r['channel'],st)]+=1
            if not ok: bad.setdefault((r['channel'],st),[]).append(r['query'])
            continue
        host=API.get(r['channel'],r['channel'])
        recs.append({'time':r['time'],'by':r['who'],'type':'keyword_search' if r['kind']=='search' else 'citation_step','scope':r.get('scope'),
          'query':r['query'],'channel':r['channel'],'date_range':{'from':r.get('from'),'to':r.get('to')},'hits':r['hits'] if ok else None,'returned':r.get('returned') if ok else None,
          'status':st,'refused_sites':[] if ok else ['%s (%s)'%(host,st)],**({'filter':r['match']} if r.get('match') else {})})
def web(path,who):
    q={}; out=[]
    for l in io.open(path,encoding='utf-8'):
        try: r=json.loads(l)
        except ValueError: continue
        c=(r.get('message') or {}).get('content')
        if not isinstance(c,list): continue
        for x in c:
            if not isinstance(x,dict): continue
            if x.get('type')=='tool_use' and x.get('name')=='WebSearch' and x['id'] not in q: q[x['id']]=(r.get('timestamp') or '',x['input'])
            if x.get('type')=='tool_result' and x.get('tool_use_id') in q:
                t,i=q[x['tool_use_id']]
                if i is None: continue
                q[x['tool_use_id']]=(t,None); s=json.dumps(x.get('content'),ensure_ascii=False); err=bool(x.get('is_error'))
                n=len(set(re.findall(r'https?://[^\s"\\)\]>]+',s)))
                out.append({'time':local(t) if t else None,'by':who,'type':'web_search','scope':None,'query':i.get('query'),'channel':'WebSearch(%s)'%i.get('mode','standard'),
                  'date_range':{'from':None,'to':None},'hits':None,'returned':None if err else n,'status':'error' if err else 'ok','refused_sites':[]})
    for t,i in q.values():
        if i is not None: out.append({'time':local(t) if t else None,'by':who,'type':'web_search','scope':None,'query':i.get('query'),'channel':'WebSearch(%s)'%i.get('mode','standard'),'date_range':{'from':None,'to':None},'hits':None,'returned':None,'status':'no result recorded (stopped)','refused_sites':[]})
    return out
main=[w for w in web(S+'.jsonl','main')]
sub=[]
for w,rd in (('wf_d9c50734-08c','r1'),('wf_e9f85919-573','r2'),('wf_a492d50a-e69','r3')):
    for f in sorted(glob.glob(S+'/subagents/workflows/'+w+'/agent-*.jsonl')):
        t=io.open(f,encoding='utf-8').read(); c=collections.Counter(re.findall(r'--who ([a-z0-9_]+)',t)); sub+=web(f,(c.most_common(1)[0][0] if c else rd+'_'+os.path.basename(f)[6:14]))
recs+=main+sub
extra=os.path.join(R,'records','searchlog_manual.json')
if os.path.exists(extra): recs+=json.load(io.open(extra,encoding='utf-8'))
recs.sort(key=lambda r:r['time'] or ''); 
for n,r in enumerate(recs,1): r['n']=n
recs=[{'n':r['n'],**{k:v for k,v in r.items() if k!='n'}} for r in recs]
M=json.load(io.open(os.path.join(R,'records','merged.json'),encoding='utf-8'))
ref=[{'site':c,'status':s,'times':len(u),'urls':sorted(set(u))} for (c,s),u in bad.items()]
out={'title':'SEARCH_LOG_NOVELTY_DEEP_20261223','dispatch':'DISPATCH_NOVELTY_DEEP_20261223.md','dispatch_sha256':'c551345b728c78bf8c461a53c0fc28aaa7027c7d30b87f5b65df808f2e376daa',
 'field_notes':{'date_range':'from/to 为空表示没有限定日期；最近八周的检索 by = main_recent8w，日期范围写明','hits':'接口报告的总命中数；为空表示接口没有回答，或该渠道不报告总数（网页检索）。没有回答不等于零命中',
  'returned':'本次实际返回的条数；网页检索为结果里不同链接的个数','scope':'派发件第 4 节的检索范围；引文图谱一步为范围 5；6e 是十三篇的身份检索，recent8w 是最近八周；网页检索没有逐条标范围','refused_sites':'这一条检索里拒绝回答的站点；打开页面时被拒的站点在末尾的 refused_sites','by':'main 开头的是主会话，其余是子代理的代号'},
 'counts':dict(collections.Counter(r['type'] for r in recs)),'page_fetches':{'total':sum(fetch.values()),'ok':sum(v for (c,s),v in fetch.items() if s=='200')},
 'records':recs,'refused_sites':ref,'refused_site_notes_by_subagents':sorted({a[1] for a in M['refused'] if not a[1].startswith('No ')})}
o=sys.argv[1] if len(sys.argv)>1 else os.path.join(R,'records','main','draft_log.json')
io.open(o,'w',encoding='utf-8',newline='\n').write(json.dumps(out,ensure_ascii=False,indent=1))
print(len(recs),out['counts'],out['page_fetches'],'refused hosts',len({c for c,s in bad}),'main web',len(main),'sub web',len(sub),os.path.getsize(o),o)
print(collections.Counter(r['status'] for r in recs if r['type']=='web_search'))
