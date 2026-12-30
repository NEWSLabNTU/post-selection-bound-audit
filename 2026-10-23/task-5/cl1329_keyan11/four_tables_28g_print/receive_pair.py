import json,math
MODELS=('AutoBot','NDPNet','Wayformer')
PAIRS=tuple(a+'-'+b for a in MODELS for b in MODELS if a!=b)
SCALES={'ten':10,'physical':3}
CONTROLS=('S-CG(F0)','S-N6')
ARMS=('S','CG(F0)','N6')
BASE=('E','H','rm1','rm3','rm7','rm15')
AXES=['le14','15-31','gt31','32-44','45-64','65+']
MAT='common_eligible_by_ndp_outer_layer_0_to_9'
def need(ok):
    if not ok:raise ValueError('closed')
def unique(pairs):
    d={}
    for k,v in pairs:
        need(k not in d)
        d[k]=v
    return d
def encode(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def decode(b):
    x=json.loads(b.decode('ascii'),object_pairs_hook=unique,parse_constant=lambda _:need(False))
    need(encode(x)==b)
    return x
def keys(x,names):
    need(type(x) is dict and set(x)==set(names))
def count(n,limit=5858):
    need(type(n) is int and 0<=n<=limit)
def size(x,n):
    need(type(x) is list and len(x)==n)
def vector(x,n):
    size(x,n)
    for k in x:count(k)
def real(x):
    need(type(x) is float and math.isfinite(x))
def statrow(x):
    keys(x,('point','A95','invalid_draws'))
    count(x['invalid_draws'],20000)
    if x['point'] is not None:real(x['point'])
    if x['A95'] is not None:
        size(x['A95'],2)
        for y in x['A95']:real(y)
        need(x['A95'][0]<=x['A95'][1])
    need((x['A95'] is None)==(x['point'] is None or x['invalid_draws']>0))
def block(x,labels,fn):
    keys(x,labels)
    for k in labels:fn(x[k])
def metric(x):block(x,('mm','fraction_E'),statrow)
def metrics(x):block(x,BASE,metric)
def panel(x):
    keys(x,('n','models','pairs'))
    count(x['n'])
    block(x['models'],MODELS,metrics)
    keys(x['pairs'],PAIRS)
    for y in x['pairs'].values():
        keys(y,('left_short_equal_long','delta','equal_budget'))
        vector(y['left_short_equal_long'],3)
        need(sum(y['left_short_equal_long'])==x['n'])
        metrics(y['delta'])
        block(y['equal_budget'],('left','right','delta'),metric)
def cube(x):
    size(x,6)
    for row in x:
        size(row,4)
        for v in row:vector(v,4)
def counts(x):
    keys(x,('objects','speed_mps','status','models','common',MAT))
    need(x['objects']==AXES and x['speed_mps']==['[0,0.5)','[0.5,5)','[5,inf)','missing'])
    need(x['status']==['all','eligible','no','unknown'])
    block(x['models'],MODELS,cube)
    cube(x['common'])
    size(x[MAT],6)
    for v in x[MAT]:vector(v,10)
def column(x):block(x,MODELS,lambda z:block(z,ARMS,statrow))
def control(x):block(x,CONTROLS,statrow)
def fields(scale):
    return ('high_minus_low','low','high') if scale=='ten' else ('high_minus_low',)
def check_scale(scale,a,b,filtered):
    width=SCALES[scale]
    need(type(a) is dict and type(b) is dict)
    why=b.get('missing')
    if why in ('empty-target','missing-speed','no-certified-layers'):
        if why=='missing-speed':
            keys(b,('missing','windows'))
            count(b['windows'])
        else:keys(b,('missing',))
        need(a==b)
        if why=='missing-speed':count(a['windows'])
        return
    w=b['weight_counts']
    vector(w,width)
    active={str(i) for i,k in enumerate(w) if k>0}
    need(bool(active))
    if why=='positive-weight-strata':
        keys(b,('missing','weight_counts','index_low_high'))
        keys(a,('missing','by_layer'))
        need(a['missing']==why)
    else:
        keys(b,('weight_counts','by_model','equal'))
        block(b['by_model'],MODELS,control)
        control(b['equal'])
        keys(a,('by_layer','standardized_high_minus_low'))
        column(a['standardized_high_minus_low'])
    keys(a['by_layer'],active)
    gaps=[]
    for k in sorted(active,key=int):
        row=a['by_layer'][k]
        lo,hi=row['low_n'],row['high_n']
        count(lo)
        count(hi)
        need(lo+hi<=w[int(k)])
        if min(lo,hi)==0:gaps.append([int(k),lo,hi])
        cols=() if filtered and min(lo,hi)<5 else fields(scale)
        keys(row,('low_n','high_n')+cols)
        for c in cols:column(row[c])
    if gaps:
        need(why=='positive-weight-strata' and encode(b['index_low_high'])==encode(gaps))
    else:need(why is None)
def additional(x,filtered):
    keys(x,('table1','table2_children','table3_arms','table3_4'))
    counts(x['table1'])
    block(x['table2_children'],AXES[3:],panel)
    a,b=x['table3_arms'],x['table3_4']
    keys(a,SCALES)
    keys(b,('ten','physical','descriptive_only'))
    keys(b['descriptive_only'],CONTROLS)
    for z in b['descriptive_only'].values():need(z is None or type(z) is bool)
    for scale in SCALES:check_scale(scale,a[scale],b[scale],filtered)
def locations(x):
    return [[s,int(k)] for s in SCALES for k,r in sorted(x['table3_arms'][s].get('by_layer',{}).items())
            if min(r['low_n'],r['high_n'])<5]
def notice(x):
    # The report has field names and categorical reasons only. Never include a hidden statistic.
    gaps=[]
    def visit(node,path):
        if type(node) is not dict:return
        if 'missing' in node:
            gaps.append([path+'.missing',node['missing']])
            if node['missing']=='positive-weight-strata':
                for part in (['standardized_high_minus_low'] if path.startswith('table3_arms.') else ['by_model','equal']):
                    gaps.append([path+'.'+part,node['missing']])
        for name,v in node.items():
            here=path+'.'+name
            if v is None:
                why='null-as-stored'
                if name=='point':why='point-null'
                if name=='A95':why='point-null' if node['point'] is None else 'invalid-draws'
                if path.endswith('descriptive_only'):why='descriptive-null'
                gaps.append([here,why])
            elif type(v) is dict:visit(v,here)
    for name in ('table3_arms','table3_4'):visit(x[name],name)
    hidden=locations(x)
    return dict(missing=sorted(gaps),not_defined=['table3_arms.physical.by_layer.*.low','table3_arms.physical.by_layer.*.high','table3_4.ten.by_layer','table3_4.physical.by_layer'],suppressed=hidden,suppressed_count=len(hidden))
def check_filtered(note,x):
    additional(x,True)
    visible=notice(x)
    keys(note,visible)
    for k in ('suppressed','suppressed_count','not_defined'):need(encode(note[k])==encode(visible[k]))
    # Only null field tags may survive from suppressed rows, never their values or invalid draw counts.
    allowed=set()
    for s,k in visible['suppressed']:
        for col in fields(s):
            for model in MODELS:
                for arm in ARMS:
                    base='table3_arms.%s.by_layer.%s.%s.%s.%s.'%(s,k,col,model,arm)
                    allowed.add((base+'point','point-null'))
                    for why in ('invalid-draws','point-null'):allowed.add((base+'A95',why))
    need(type(note['missing']) is list)
    for pair in note['missing']:
        size(pair,2)
        need(all(type(v) is str for v in pair))
    need(len({p[0] for p in note['missing']})==len(note['missing']))
    need([p for p in note['missing'] if tuple(p) not in allowed]==visible['missing'])
def project(ob,ab):
    panel(decode(ob))
    extra=decode(ab)
    additional(extra,False)
    meta=notice(extra)
    for s,k in meta['suppressed']:
        rows=extra['table3_arms'][s]['by_layer']
        rows[str(k)]={n:rows[str(k)][n] for n in ('low_n','high_n')}
    check_filtered(meta,extra)
    return b'\n'.join([encode(meta),ob,encode(extra)])+b'\n'
import datetime,hashlib,os,re,stat,subprocess,sys
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[1]
BOX=T/'cl_mainline_coord_resume_20261226/takeover/private_print28g_01'
REQUEST=D/'print_pair.sh'
PIN='346957f2738e13696f113991ba58f53bd2a8fd967df65986a4085541f71efc40'
WRAP='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
HOST='10.4.42.241'
NAMES=('missing_first.json','overall.json','additional.json')
def sha(b):return hashlib.sha256(b).hexdigest()
def ordinary(p,directory=False):
    v=p.lstat()
    need(not (getattr(v,'st_file_attributes',0)&stat.FILE_ATTRIBUTE_REPARSE_POINT))
    need(not p.is_symlink() and p.resolve(strict=True)==p)
    if directory:need(stat.S_ISDIR(v.st_mode))
    else:need(stat.S_ISREG(v.st_mode) and v.st_nlink==1)
def regular(p):
    ordinary(p)
    return p.read_bytes()
def private(folder):
    ordinary(folder,True)
    need(os.name=='nt')
    tool=Path(os.environ['SystemRoot'])/'System32/WindowsPowerShell/v1.0/powershell.exe'
    code="""
$ErrorActionPreference='Stop'
$a=Get-Acl -LiteralPath $env:PRINT28G_CHECK_DIR
$id=[System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value
$ok=$false
foreach($rule in $a.GetAccessRules($true,$true,[System.Security.Principal.SecurityIdentifier])){
  if ($rule.AccessControlType.ToString() -eq 'Allow') {
    if ($rule.IdentityReference.Value -ne $id){exit 4}
    if (([int]$rule.InheritanceFlags -band 3) -eq 3 -and ([int]$rule.PropagationFlags -eq 0)){$ok=$true}
  }
}
if (-not $ok){exit 5}
exit 0
"""
    proc=subprocess.run([str(tool),'-NoProfile','-NonInteractive','-Command',code],
                         stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                         env=dict(os.environ,PRINT28G_CHECK_DIR=str(folder)))
    need(proc.returncode==0 and not proc.stdout and not proc.stderr)
def receive(raw,request,load):
    need(raw.returncode==0 and raw.stderr==b'' and sha(request)==PIN)
    saved=load('request.txt')
    need(saved==request or saved==request.replace(b'\n',b'\r\n'))
    so,se=load('stdout.txt'),load('stderr.txt')
    need(se==b'' and so.isascii() and b'\r' not in so)
    need(raw.stdout.replace(b'\r\n',b'\n')==so+b'\n[ssh_log] #1 host=10.4.42.241 rc=0\n')
    m=json.loads(load('meta.json'),object_pairs_hook=unique)
    keys(m,'host n rc request_sha256 stdout_sha256 stderr_sha256 start end'.split())
    need(m['host']==HOST and type(m['n']) is int and m['n']==1 and type(m['rc']) is int and m['rc']==0)
    need((m['request_sha256'],m['stdout_sha256'],m['stderr_sha256'])==(PIN,sha(so),sha(se)))
    a,z=[datetime.datetime.fromisoformat(m[k]) for k in ('start','end')]
    need(a.tzinfo is not None and z.tzinfo is not None and a<=z)
    note,ob,ab,last=so.split(b'\n')
    need(last==b'')
    panel(decode(ob))
    check_filtered(decode(note),decode(ab))
    return note,ob,ab
def write_new(path,b):
    with path.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    need(regular(path)==b)
def one():
    need(sys.argv[1:]==['PRINT28G',PIN])
    wrapper=BOX/'ssh_log.py'
    log=BOX/'ssh_log'
    job=log/'0001_10.4.42.241'
    delivery=BOX/'delivery'
    private(BOX)
    request=regular(REQUEST)
    need(sha(request)==PIN and sha(regular(wrapper))==WRAP)
    need(not os.path.lexists(log) and not os.path.lexists(delivery))
    delivery.mkdir()
    private(delivery)
    need(not os.path.lexists(log))
    proc=subprocess.run([sys.executable,'-IB','-X','utf8',str(wrapper),HOST,'--script',str(REQUEST),'--timeout','120'],
                        cwd=BOX,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    private(BOX)
    private(log)
    private(job)
    payload=receive(proc,request,lambda k:regular(job/k))
    need(regular(REQUEST)==request and sha(regular(wrapper))==WRAP)
    private(delivery)
    for name,b in zip(NAMES,payload):write_new(delivery/name,b)
    need(set(p.name for p in delivery.iterdir())==set(NAMES))
    private(delivery)
def main():
    try:one()
    except BaseException:
        print('PRINT28G HOLD')
        return 1
    print('PRINT28G OK')
    return 0
if __name__=='__main__':sys.exit(main())
