from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[2]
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
    original=pin(Z/'raw_lexical_input.txt','f7297122644cc08ed8d5d9a6214c64287b6bfd5bc38ad56f4ff5837b0096efc0').decode('utf8').splitlines()
    pin(Z/'citation_tool_reason.txt','90d6941aae9009149d5dcd4cd09a5e6f9ff5494bcb8c05e67ef607f51a86d009')
    archived=original[4]+'\n'
    error=original[9]
    log('first output',error)
    a=r"""'receipt[\\'actions_sha256\\']'.replaceAll('\\','')"""
    b="\"receipt['actions_sha256']\""
    eq('quoted expression count',archived.count(a),1)
    fixed=archived.replace(a,b)
    for title,body in [('draft',archived),('new',fixed)]:
        eq(title+' indices',re.findall(r'\[(\d{4}),\d+,\d+,',body),list(map(str,range(9570,9625))))
    delta=''.join(difflib.unified_diff(archived.splitlines(True),fixed.splitlines(True),'citations_01.js','citations_02.js'))
    put(Z/'citations_01.js',archived.encode())
    put(Z/'citations_02.js',fixed.encode())
    put(Z/'citations.diff',delta.encode())
    log('old syntax fragment',a,'new syntax fragment',b)
    log('new syntax source follows')
    log(fixed)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
