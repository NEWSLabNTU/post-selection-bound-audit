from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import ast,re
path='cl1329_keyan11/b2_1226/b2_item4b_01.py'
src='\n'.join(read(T/path,'b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683'))
tree=ast.parse(src)
for n in tree.body:
    if isinstance(n,ast.Assign):
        names=[x.id for x in n.targets if isinstance(x,ast.Name)]
        if any(x in ('TEN','ALL','CAND','PARAM_ARMS','MS','LAYER_Q','SPEED_CELLS') for x in names):
            print(n.lineno,n.end_lineno,ast.get_source_segment(src,n))
for i,s in enumerate(src.splitlines()[:130],1):
    if re.search(r'(?i)(donor|menu|utilit|column|parameter|fit|proxy|nonzero|upper|H_C|random|tercile|gating|fallback|greedy)',s) and not re.search(r'(?i)(dense|mtr|[a-f0-9]{32}|/mnt/|/home/)',s):
        print('definition',i,s.strip())
nodes=list(ast.walk(tree))
for t in ('first_donor','build_matrix','matrix_digest','draw_means','strict_band','rand_m','utilities','terciles','static_names','pick_by_util'):
    called=[n.lineno for n in nodes if isinstance(n,ast.Call) and getattr(n.func,'id',getattr(n.func,'attr',''))==t and not 739<=n.lineno<=822]
    print('call',t,'observed',sorted(called),'expected source positions only')
for name in ('B_S','D_I','H_C','first_donor','greedy','donor','pre_gate','pred_amp','sact','nact','cgact'):
    print('exact token',name,'observed',[i for i,s in enumerate(src.splitlines(),1) if re.search(r'(?<!\w)'+name+r'(?!\w)',s) and not 739<=i<=822],'expected literal matches only, absence does not exclude aliases')
print('RESULT: PASS')
