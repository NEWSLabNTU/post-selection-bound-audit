from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[5]
O=W.parent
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
    pin(W/'REASON_LINK06_R3.txt','1e711fb405628de99d3c26f13d93c51444ef05bcef39d137afb45d923e3dd412')
    pin(T/'cl958_reviewer_tools_v6/r3/gate_all.py','9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
    pin(T/'cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv','36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b')
    for name,h in [('link06.py','49f77acc8e01a0c559e1da3690b85dbc311c5989fcb9e987b42fcfd938977431'),('WORKER_LINK_06.in.json','ba4550f1e8399abd12d54be19f78e06a620712e1cbd0fee11a44701adc7bdad2'),('MAP_08_ADMIN.json','a2de390f40bf2bbd91f56ad162087f01b284ce7af157233f5d553013be41a402')]:
        pin(A/name,h)
    def diff(n,m,a,b):
        d=''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=R.name+'/'+n,tofile=W.name+'/'+m))
        log(d)
        put(Z/(m+'.diff'),d.encode())
        put(W/m,b.encode())
    n='accept_link06.py'
    old=pin(R/n,'a944b3525b0fdd45bcad280dd6113d188af9a56dcac40f69f096720b7e7eb84c').decode()
    lines=old.splitlines(True)
    eq('line 204',lines[203].strip(),'link.sys=api')
    added='            link.__file__ = argv[0]'+('\r\n' if lines[203].endswith('\r\n') else '\n')
    lines.insert(204,added)
    revised=''.join(lines)
    eq('remove fixture change',sha(revised.replace(added,'',1).encode()),sha(old.encode()))
    diff(n,n,old,revised)
    s=pin(R/'STOP_LINK06_R2.md','712ab06ff2032434bd455faa91e6937e918caa890e24d8e16b665f8f3dc0501d').decode()
    b=pin(R/'CLAIMS_STOP_LINK06_R2.txt','de4076516e74cdcf201cdeceafd5015c7b0246d7b6893a0db16d8d9faf780f30').decode('utf-8-sig').splitlines()
    head='## 1　唯一文证增量'
    eq('first refusal',b[-3:],['flags: 1','line 10: expectation without claim tag: '+head,'RESULT: REFUSE'])
    eq('heading',s.splitlines()[9],head)
    ref=' [C8887][C8888][C8889]'
    templ,count=re.subn(r'(?<=台北 )\d{4}-\d\d-\d\d \d\d:\d\d','{{NOW}}',s,count=1)
    eq('restore gate placeholder for new receipt',count,1)
    corrected=templ.replace(head,head+ref,1)
    eq('undo heading in prefilling template',sha(corrected.replace(head+ref,head,1).encode()),sha(templ.encode()))
    diff('STOP_LINK06_R2.md','STOP_LINK06_R3.md',templ,corrected)

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
