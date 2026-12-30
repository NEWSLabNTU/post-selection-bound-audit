from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    import urllib.request,urllib.error
    from datetime import datetime,timezone
    url='https://api.anaconda.org/release/conda-forge/python/3.10.22'
    pkg='linux-64/python-3.10.22-h267e890_0_cpython.conda'
    dist='https://conda.anaconda.org/conda-forge/'+pkg
    meta=Z/'conda_forge_3_10_22.json'
    target=Z/pkg.split('/')[1]
    class Stay(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,req,fp,code,msg,headers,newurl):
            return None
    def fetch(endpoint,dest,limit):
        log('GET',endpoint,datetime.now(timezone.utc).isoformat(),'expected direct public HTTPS, no body')
        req=urllib.request.Request(endpoint,headers={'Accept-Encoding':'identity','User-Agent':'Python-urllib/3.9'},method='GET')
        op=urllib.request.build_opener(Stay)
        try:
            with op.open(req,timeout=60) as r:
                eq('transport code',r.status,200)
                eq('URL',r.geturl(),endpoint)
                b=r.read(limit+1)
                log('response',datetime.now(timezone.utc).isoformat(),'bytes',len(b),'SHA',sha(b))
                for attr in ('Content-Length','Content-Type','Content-Encoding','ETag','Last-Modified','Date'):
                    log('HTTP header',attr,r.headers.get(attr))
                put(dest,b)
                eq('bounded',0<len(b)<=limit,True)
                return b
        except urllib.error.HTTPError as e:
            log('HTTP event',e.code,e.reason,'expected 200')
            put(Z/(dest.name+'.http_error'),e.read(1048576))
            raise
    def identify(d):
        if type(d) is not dict or type(d.get('distributions')) is not list:raise ValueError('release')
        rows=[x for x in d['distributions'] if x.get('basename')==pkg]
        if len(rows)!=1:raise ValueError('single distribution')
        row=rows[0]
        h=row.get('sha256')
        if not (type(h) is str and re.fullmatch('[a-f0-9]{64}',h) and len(set(h))>1):raise ValueError('release SHA')
        if 'main' not in row.get('labels',[]):raise ValueError('label')
        return h
    def test():
        good=dict(distributions=[dict(basename=pkg,sha256=sha(b'fixture'),labels=['main'])])
        eq('positive declaration',identify(good),sha(b'fixture'))
        for key,value,why in [('basename','other.conda','single distribution'),('labels',['other'],'label'),('sha256','?','release SHA')]:
            alt=json.loads(json.dumps(good))
            alt['distributions'][0][key]=value
            error=None
            try:identify(alt)
            except ValueError as e:error=str(e)
            eq('one-field negative '+key,error,why)
    eq('plan and authority stage',sys.argv[2] in ('fixture','meta','archive'),True)
    pair(H/'DIRECT_30E.md','a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7','40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d')
    pair(W/'PLAN_CF_FETCH.md',sys.argv[3],sys.argv[4])
    if sys.argv[2]=='fixture':
        test()
    elif sys.argv[2]=='meta':
        eq('offline fixture',pin(Z/'get_fixture.txt',sys.argv[5]).decode().splitlines()[-1],'RESULT: PASS')
        b=fetch(url,meta,8388608)
        d=json.loads(b)
        log('raw release keys',list(d))
        log('public record version',d.get('version'))
        for row in d.get('distributions',[]):
            if row.get('basename','').startswith('linux-64/'):
                log('linux-64 public record',json.dumps(row,sort_keys=True,ensure_ascii=True))
    else:
        eq('offline fixture',pin(Z/'get_fixture.txt',sys.argv[5]).decode().splitlines()[-1],'RESULT: PASS')
        record=pin(meta,sys.argv[6])
        h=identify(json.loads(record))
        eq('distribution SHA from official release',h,sys.argv[7])
        archive=fetch(dist,target,100*1024*1024)
        eq('archive versus official release',sha(archive),h)
    log('SCOPE',sys.argv[2],'fixed URL only, no upload, execution, deployment or site access.')
with (Z/('get_'+sys.argv[2]+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
