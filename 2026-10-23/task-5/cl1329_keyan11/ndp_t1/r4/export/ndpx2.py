"""NDPNet T1 first-read export: pure projection + pinned 241 reader (research 11, 2026-12-23).
Derived from DenseTNT sumx2.py (850566214bef...): same helpers, host checks, directory and file checks and output
frame.  Field list = the sumx2 list (F0-29 identity points, gates, delta, F0-36-weight6, seed summary E H Hdel Hdelall
Hcomb H_nat model_minus_CV and top_5pct_H_share, controls first K2 K7, joint projection) + the 19 fields of
SUPP_FIRST_READ_FIELDS_WOMD_20261222.md section C (alignment_raw_* and alignment_abstain_*, seven each; R2,
R2_above_09, holdout_R2, interaction_rms, W) + the five endpoint aggregates written by fde33 (E_FDE H_FDE Hdel_FDE
W4_FDE W2_FDE; per seed and pooled; point, band, support).
Changes from sumx2:
  * identity points: instead of a separately pinned fingerprint file, the accepted main table itself, read from the
    original side's journal record 'primary' (t1_site.Consumers.primary), whose digest is pinned by the caller from
    the T1 receipt.  B, N6_S0, S_S0, W1, W2, W4 of every group must equal the F0-29 view points C_eval, N6, S, W1,
    W2, W4 of restricted_summary.json and joint.json at full precision (paper1309.COLUMNS);
  * the endpoint aggregates are optional files: absent or failed is recorded, never a hold (dispatch section 5:
    "出错只记缺"); a joint that carries any list longer than three is a hold;
  * the acted flags stay in the private files and are never opened (ANSWER_KEYAN11_ACTED_FLAGS_20261222.md,
    c2d3279f, row 23); the output may hold no list longer than three, so no per-window or per-draw value can leave;
  * the attempt is an argument: the formal number, or a rehearsal number for a status-only run on a rehearsal root.
Reads only: journal/primary, restricted/restricted_summary.json, restricted/joint.json, the three
restricted/<seed>/seed.json, restricted/endpoint_aggregates/<seed>.json and joint.json (those four only if present).
No execution on import.
Version 2 of ndpx.py (ef3f4fa5): its first synthetic run (test_ndpx_01_run01.txt) held every complete endpoint seed
file, because a seed cell carries se_mm and no band (fde33: the band of 2,000 means is only on the pooled cell).
fde_cells now takes the shape per level; nothing else changed."""
import hashlib
import json
import math
import os
import re
import stat
import sys

FORMAL = 'NDPNet-CL1330-T1-a01'
REHEARSAL = re.compile('NDPNet-T1-REHEARSAL-r[0-9]{2}')
SCOPE = 'T1 original input only. A04 noise and curves separated under T1-T4. No such reads here.'
SEEDS = ('20261006','20261007','20261008')
GROUPS = SEEDS + ('joint',)
FIELDS = ('C_eval','N6','S','W1','W2','W4')
PRIMARY = dict(C_eval='B', N6='N6_S0', S='S_S0', W1='W1', W2='W2', W4='W4')   # paper1309.COLUMNS, view -> row
MAIN = ('B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3')                     # accept30.FIELDS, row order
VIEW = 'F0-36-weight6'
EXTRA = ('C|F0','CG|F0','Sdonor|F0','N1|F0','N2|F0','N3|F0','N4|F0','N5|F0','N6-1se','M1','M2')
ROWS = FIELDS + ('W3',) + tuple(k+' minus C_eval' for k in EXTRA)
GRADES = ('A','B','C','D','E')
STATS = ('E','H','Hdel','Hdelall','Hcomb','H_nat','model_minus_CV')
PARTS = ('D','U1','U32','Uall','U1_minus_D','U32_minus_U1','Uall_minus_U32')
FIRST_READ = tuple('alignment_'+a+'_'+k for a in ('raw','abstain') for k in PARTS) + (
    'R2','R2_above_09','holdout_R2','interaction_rms','W')
POLICIES = ('R_swap','H_cv_zero','H_cv','G_direct','G_direct_forced','P_del','G_rank')
K2 = ('boundary','boundary_abs','order_mean','order_absolute_mean','order_max')
K7 = ('hindsight','S')
K7COLS = ('J0-JR','J0-JO','JO-JR','JD-JR','JD-JO')
METRICS = ('L','K')
FDE = ('E_FDE','H_FDE','Hdel_FDE','W4_FDE','W2_FDE')
FOLDER = 'endpoint_aggregates'


class Hold(Exception):
    pass


def need(ok, field):
    if not ok:
        raise Hold(field)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def canon(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=True, allow_nan=False,
                      separators=(',',':')).encode('ascii')


def pin(x, field):
    need(type(x) is str and re.fullmatch('[a-f0-9]{64}',x) and int(x,16)>0, field)
    return x


def parse(b, field):
    def unique(pairs):
        obj = dict(pairs)
        need(len(obj)==len(pairs),field)
        return obj
    def stop(_):
        raise Hold(field)
    try:
        obj=json.loads(b.decode('utf8'),object_pairs_hook=unique,parse_constant=stop)
    except Hold:
        raise
    except Exception:
        raise Hold(field) from None
    need(type(obj) is dict,field)
    return obj


def number(x,k):
    need(type(x) in (float,int) and -sys.float_info.max<=x<=sys.float_info.max and math.isfinite(x),k)
    return x


def count(x,k,limit=5858):
    need(type(x) is int and 0<=x<=limit,k)
    return x


def optional(x,k):
    return None if x is None else number(x,k)


def band(x,k):
    if x is None:
        return None
    need(type(x) is list and len(x)==2 and number(x[0],k)<=number(x[1],k),k)
    return [x[0],x[1]]


def text(x,k):
    if x is None:
        return None
    need(type(x) is str and 0<len(x)<=2000,k)
    return x


def word(x,k):
    need(type(x) is str and re.fullmatch('[A-Za-z0-9_]{1,64}',x),k)
    return x


def short(x, k='output'):
    # No list longer than three anywhere in the output: no per-window, per-action or per-draw values leave.
    if type(x) is dict:
        for v in x.values():
            short(v,k)
    elif type(x) is list:
        need(len(x)<=3,k)
        for v in x:
            short(v,k)
    return x


def primary(raw, expected, attempt):
    # The accepted main table, as the original side committed it before the supplement (t1_site.Consumers.primary).
    need(sha(raw)==pin(expected,'primary'),'primary')
    rec=parse(raw,'primary')
    need(set(rec)=={'attempt','session','previous','stage','body'} and rec['attempt']==attempt and
         rec['stage']=='primary','primary')
    body=rec['body']
    need(type(body) is dict and set(body)=={'pin','passing','rows'} and body['passing']==list(map(int,SEEDS)),
         'primary')
    rows=body['rows']
    need(type(rows) is list and len(rows)==8*len(GROUPS),'primary')
    points={}
    for i,g in enumerate(GROUPS):
        block=rows[8*i:8*i+8]
        members=[int(g)] if g!='joint' else list(map(int,SEEDS))
        for row,k in zip(block,MAIN):
            need(type(row) is list and len(row)==13 and row[0]=='NDPNet' and row[2:4]==['F0-29','mm'] and
                 row[4]==('seed' if g!='joint' else 'joint') and row[5]==members and row[7]==k,'primary.'+g)
        values={row[7]:row[8] for row in block}
        for view,key in PRIMARY.items():
            points[g+'.'+view]=number(values[key],'primary.'+g+'.'+key)
    return points


def views(doc,points):
    # Identity, three passing gates, and the 24 F0-29 points equal to the accepted main table at full precision.
    need(doc.get('model')=='NDPNet' and doc.get('scope')==SCOPE and doc.get('status')=='joint','identity')
    need(canon(doc.get('passing'))==canon(list(map(int,SEEDS))) and doc.get('n_passing')==3 and
         len(doc['gates'])==3 and all(g['pass'] is True for g in doc['gates']) and
         set(doc['per_seed'])==set(SEEDS),'passing')
    out={}
    for s in GROUPS:
        item=doc if s=='joint' else doc['per_seed'][s]
        v=item.get('views',{}).get('F0-29')
        need(type(v) is dict,s+'.F0-29')
        for k in FIELDS:
            key=s+'.'+k
            cell=v.get(k)
            need(type(cell) is dict,key)
            x=number(cell.get('point'),key)
            need(float(x).hex()==float(points[key]).hex(),key)
        out[s]=v
    return out


def row(c,name,key):
    need(type(c) is dict,key)
    if name=='W3' and set(c)=={'status'}:
        need(c['status']=='pending',key)
        return {'status':'pending'}
    need({'point','A95','undefined'}<=set(c)<={'point','A95','undefined','state'},key)
    q=dict(point=optional(c['point'],key),A95=band(c['A95'],key),undefined=count(c['undefined'],key,20000),
           state=c.get('state'))
    need(not q['undefined'] or q['A95'] is None,key)
    need(q['state'] is None or (q['state'] in GRADES and name.startswith('W')),key)
    return q


def weight6(doc,base):
    out={}
    for s in GROUPS:
        item=doc if s=='joint' else doc['per_seed'][s]
        v=item.get('views',{}).get(VIEW)
        key=s+'.'+VIEW
        need(type(v) is dict and set(FIELDS)<=set(v)<=set(ROWS),key)
        out[s]={k:row(v[k],k,s+'.'+VIEW+'.'+k) for k in sorted(v)}
        a,b=base[s]['C_eval']['point'],v['C_eval']['point']
        need(type(a) is type(b) and float(a).hex()==float(b).hex(),s+'.C_eval.'+VIEW)
    return out


def gates(doc):
    out=[]
    for i,g in enumerate(doc['gates']):
        k='gates.'+SEEDS[i]
        need(type(g) is dict and type(g.get('pass')) is bool,k)
        out.append(dict(seed=SEEDS[i],point=optional(g.get('point'),k),low=optional(g.get('low'),k),
                        high=optional(g.get('high'),k),passed=g['pass']))
    return out


def stat_cell(c,key):
    if c is None:
        return None
    need(type(c) is dict and 'n' in c,key)
    n=count(c['n'],key)
    if set(c)=={'n'}:
        return {'n':n}
    need(n>4 and {'n','mean','ci95','median','q25','q75'}<=set(c),key)
    return dict(n=n,mean=optional(c['mean'],key),ci95=band(c['ci95'],key),median=optional(c['median'],key),
                q25=optional(c['q25'],key),q75=optional(c['q75'],key))


def summary(doc,s):
    st=doc.get('summary')
    need(type(st) is dict,s+'.summary')
    out={k:stat_cell(st.get(k),s+'.summary.'+k) for k in STATS+FIRST_READ}
    c=st.get('top_5pct_H_share')
    key=s+'.summary.top_5pct_H_share'
    if c is None:
        out['top_5pct_H_share']=None
    else:
        need(type(c) is dict and 'n' in c,key)
        n=count(c['n'],key)
        if set(c)=={'n'}:
            out['top_5pct_H_share']={'n':n}
        else:
            need(set(c)=={'n','top_scenarios','value','ci95'},key)
            out['top_5pct_H_share']=dict(n=n,top_scenarios=count(c['top_scenarios'],key,n),
                                         value=optional(c['value'],key),ci95=band(c['ci95'],key))
    return out


def mean_cell(c,key):
    need(type(c) is dict and {'n','mean_mm'}<=set(c),key)
    return dict(n=count(c['n'],key),mean=optional(c['mean_mm'],key))


def controls(doc,s):
    c=doc.get('controls')
    need(type(c) is dict and type(c.get('first')) is dict,s+'.controls')
    first={}
    for k in POLICIES:
        x=c['first'].get(k)
        key=s+'.controls.first.'+k
        if x is None:
            first[k]=None
            continue
        q=mean_cell(x,key)
        need('acted' in x and 'rate' in x,key)
        q.update(acted=count(x['acted'],key,q['n']),rate=optional(x['rate'],key),
                 selected_mean=optional(x.get('selected_mean_mm'),key))
        need(q['rate'] is None or 0<=q['rate']<=1,key)
        first[k]=q
    k2=c.get('K2')
    need(type(k2) is dict and set(k2)==set(K2),s+'.controls.K2')
    k7=c.get('K7')
    need(type(k7) is dict and set(k7)==set(K7),s+'.controls.K7')
    seven={}
    for k in K7:
        x=k7[k]
        key=s+'.controls.K7.'+k
        need(type(x) is dict and {'n','selected','all_mm','selected_mm'}<=set(x),key)
        n=count(x['n'],key)
        cols={}
        for part in ('all_mm','selected_mm'):
            need(type(x[part]) is dict and set(x[part])==set(K7COLS),key)
            cols[part]={z:optional(x[part][z],key) for z in K7COLS}
        seven[k]=dict(n=n,selected=count(x['selected'],key,n),all=cols['all_mm'],selected_only=cols['selected_mm'])
    return dict(first=first,K2={k:mean_cell(k2[k],s+'.controls.K2.'+k) for k in K2},K7=seven)


def interval(iv,name):
    key='projection.site.intervals.'+name
    if iv is None:
        return None
    x=iv.get(name)
    if x is None:
        return None
    need(type(x) is dict,key)
    if x.get('suppressed_small_cell') is True:
        return {'suppressed':True}
    need({'valid','na','interval'}<=set(x),key)
    return dict(band=band(x['interval'],key),valid=count(x['valid'],key,20000),na=count(x['na'],key,20000))


def projection(j):
    p=j['extension'].get('projection')
    need(type(p) is dict,'projection')
    status=p.get('status')
    need(type(status) is str and re.fullmatch('[a-z_]{1,32}',status),'projection.status')
    if status!='complete':
        return {'status':status}
    site=p.get('site')
    need(type(site) is dict,'projection.site')
    mean=site.get('mean')
    iv=site.get('intervals')
    need(mean is None or type(mean.get('primary')) is dict,'projection.site.mean')
    need(iv is None or type(iv) is dict,'projection.site.intervals')
    out={'status':status}
    for name in METRICS:
        out[name]=dict(point=None if mean is None else optional(mean['primary'].get(name),'projection.site.mean.'+name),
                       band=interval(iv,name))
    support={}
    seeds=p.get('seeds')
    need(type(seeds) is dict,'projection.seeds')
    for s in SEEDS:
        x=seeds.get(s)
        need(type(x) is dict,'projection.seeds.'+s)
        if x.get('status')!='interpreted':
            support[s]=None
            continue
        sup=x.get('support')
        need(type(sup) is dict,'projection.support.'+s)
        support[s]=dict(L=count(sup['primary_L'],'projection.support.'+s),
                        K=count(sup['primary_Kp'],'projection.support.'+s))
    out['support']=support
    out['sentence_B_clause']=text(site.get('sentence_B_clause'),'projection.site.sentence')
    out['reading_text']=text(site.get('reading_text'),'projection.site.sentence')
    return out


def failure(f,key):
    if f is None:
        return None
    need(type(f) is dict and {'stage','category'}<=set(f)<={'stage','category','seeds'},key)
    out=dict(stage=word(f['stage'],key),category=word(f['category'],key))
    if 'seeds' in f:
        need(type(f['seeds']) is list and len(f['seeds'])<=3 and all(type(x) is int for x in f['seeds']),key)
        out['seeds']=list(f['seeds'])
    return out


def fde_cells(c,key,pooled=False):
    # fde33: a seed cell is point, se_mm, support, unit; a pooled cell is point, ci95 (2,000 means), support, unit.
    need(type(c) is dict and set(c)==set(FDE),key)
    spread='ci95' if pooled else 'se_mm'
    out={}
    for k in FDE:
        x=c[k]
        kk=key+'.'+k
        need(type(x) is dict and set(x)=={'point',spread,'support','unit'} and x['unit']=='mm',kk)
        out[k]=dict(point=optional(x['point'],kk),support=count(x['support'],kk))
        if pooled:
            out[k]['ci95']=band(x['ci95'],kk)
        else:
            out[k]['se']=optional(x['se_mm'],kk)
            need(out[k]['se'] is None or out[k]['se']>=0,kk)
    return out


def fde(raw_seeds, raw_joint):
    # Endpoint aggregates: recorded as absent or failed, never a hold, unless a present file breaks its own shape.
    out={}
    seen={}
    for s in SEEDS:
        key='fde.'+s
        raw=raw_seeds[s]
        if raw is None:
            out[s]={'status':'absent'}
            continue
        d=parse(raw,key)
        need(d.get('analysis')=='endpoint_aggregates' and d.get('seed')==int(s) and d.get('arm')=='F0-29' and
             d.get('unit')=='mm' and d.get('frame')==30,key)
        if d.get('status')!='complete':
            need(d.get('status')=='failed',key)
            out[s]=dict(status='failed',failure=failure(d.get('failure'),key))
            continue
        need(d.get('failure') is None,key)
        seen[s]=fde_cells(d.get('cells'),key)
        out[s]=dict(status='complete',windows=count(d.get('windows'),key),gate=word(d.get('gate'),key),cells=seen[s])
    key='fde.joint'
    if raw_joint is None:
        out['joint']={'status':'absent'}
        return out
    j=parse(raw_joint,key)
    short(j,key)
    need(j.get('analysis')=='endpoint_aggregates' and j.get('frame')==30,key)
    if j.get('status')!='complete':
        need(j.get('status')=='failed',key)
        out['joint']=dict(status='failed',failure=failure(j.get('failure'),key))
        return out
    need(j.get('failure') is None and j.get('passing')==list(map(int,SEEDS)) and type(j.get('seeds')) is dict and
         set(j['seeds'])==set(SEEDS),key)
    for s in SEEDS:
        need(s in seen and canon(fde_cells(j['seeds'][s].get('cells'),key+'.'+s))==canon(seen[s]),key+'.'+s)
    out['joint']=dict(status='complete',pooled=fde_cells(j.get('pooled'),key+'.pooled',pooled=True))
    return out


def project(read, expected_primary, cfg, attempt):
    pin(cfg,'config')
    points=primary(read('journal/primary'),expected_primary,attempt)
    rs=parse(read('restricted/restricted_summary.json'),'restricted_summary')
    base_rs=views(rs,points)
    j=parse(read('restricted/joint.json'),'joint')
    base_j=views(j,points)
    need(type(j.get('receipts')) is dict and set(j['receipts'])==set(SEEDS),'receipts')
    w_rs=weight6(rs,base_rs)
    w_j=weight6(j,base_j)
    for s in GROUPS:
        need(canon(w_rs[s])==canon(w_j[s]),s+'.'+VIEW)
    g=gates(rs)
    need(canon(g)==canon(gates(j)),'gates')
    delta=number(rs.get('delta_mm'),'delta_mm')
    need(canon(delta)==canon(j.get('delta_mm')),'delta_mm')
    stats,ctl={},{}
    for i,s in enumerate(SEEDS):
        b=read('restricted/'+s+'/seed.json')
        need(sha(b)==pin(j['receipts'][s],s+'.seed_sha256'),s+'.seed_sha256')
        doc=parse(b,s+'.seed')
        need(doc.get('model')=='NDPNet' and doc.get('scope')=='T1' and type(doc.get('seed')) is int and
             doc['seed']==int(s) and doc.get('binding')==cfg and type(doc.get('gate')) is dict and
             doc['gate'].get('pass') is True,s+'.identity')
        need(canon(doc['gate'])==canon(rs['gates'][i]),'gates.'+s)
        stats[s]=summary(doc,s)
        ctl[s]=controls(doc,s)
    ends=fde({s:read('restricted/'+FOLDER+'/'+s+'.json',optional=True) for s in SEEDS},
             read('restricted/'+FOLDER+'/joint.json',optional=True))
    return dict(restricted_summary=dict(gates=g,delta_mm=delta,weight6=w_rs),summary=stats,controls=ctl,
                projection=projection(j),endpoint=ends)


REQUIRED = ('journal/primary','restricted/restricted_summary.json','restricted/joint.json') + tuple(
    'restricted/'+s+'/seed.json' for s in SEEDS)
OPTIONAL = tuple('restricted/'+FOLDER+'/'+s+'.json' for s in SEEDS) + ('restricted/'+FOLDER+'/joint.json',)
UID=1000090


def directory(st):
    need(stat.S_ISDIR(st.st_mode) and st.st_uid==UID and stat.S_IMODE(st.st_mode)==0o700,'directory')


def regular(st):
    need(stat.S_ISREG(st.st_mode) and st.st_uid==UID and st.st_nlink==1 and
         stat.S_IMODE(st.st_mode)==0o600 and st.st_size>0,'file')
    return st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns


def consume(expected_primary,cfg,attempt):
    import pwd,socket
    need(__debug__ and sys.flags.isolated and sys.dont_write_bytecode and
         socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==UID and
         pwd.getpwuid(UID).pw_name=='thsxw','host')
    from contextlib import ExitStack
    with ExitStack() as stack:
        flags=os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY|os.O_CLOEXEC
        dirs={}
        def folder(name,fd):
            handle=os.open(name,flags,dir_fd=fd)
            stack.callback(os.close,handle)
            return handle
        root=folder('/',None)
        for name in ('/home/thsxw/cl1330_ndp_t1_'+attempt).strip('/').split('/'):
            root=folder(name,root)
        directory(os.fstat(root))
        dirs['']=root
        seen=set()
        identities=set()
        def read(path,optional=False):
            need(path in (OPTIONAL if optional else REQUIRED) and path not in seen,'path')
            seen.add(path)
            parts=path.split('/')
            key=''
            for name in parts[:-1]:
                p=key+'/'+name
                if p not in dirs:
                    try:
                        dirs[p]=folder(name,dirs[key])
                    except FileNotFoundError:
                        need(optional,'directory')
                        return None
                    directory(os.fstat(dirs[p]))
                key=p
            fd=dirs[key]
            name=parts[-1]
            try:
                before=regular(os.lstat(name,dir_fd=fd))
            except FileNotFoundError:
                need(optional,'file')
                return None
            need(before[:2] not in identities,'file')
            identities.add(before[:2])
            need(before[2]<=128*1024*1024,'size')
            h=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC,dir_fd=fd)
            with os.fdopen(h,'rb') as src:
                need(regular(os.fstat(h))==before,'file')
                b=src.read(before[2]+1)
                need(len(b)==before[2] and regular(os.fstat(h))==before==regular(os.lstat(name,dir_fd=fd)),'file')
            return b
        result=project(read,expected_primary,cfg,attempt)
        need(seen==set(REQUIRED+OPTIONAL),'path')
        return result


def frame(attempt,binding,data):
    out=canon(dict(extraction=attempt+'-ndpx-r1',attempt=attempt,binding=binding,groups=short(data)))
    need(len(out)<=262144,'size')
    return out


def run(attempt,expected_primary,cfg,binding,sink=None):
    """Formal: prints 'NDPX <json>' on stdout.  Rehearsal (sink = a path inside the rehearsal root): writes the json
    there and prints only 'NDPX_STATUS <bytes> <sha256>', so the synthetic-truth numbers are neither shown nor sent."""
    field='schema'
    try:
        need(attempt==FORMAL or REHEARSAL.fullmatch(attempt),'attempt')
        need((sink is None)==(attempt==FORMAL),'mode')
        out=frame(attempt,binding,consume(expected_primary,cfg,attempt))
    except Hold as e:
        field=e.args[0]
    except Exception:
        pass
    else:
        if sink is None:
            sys.stdout.buffer.write(b'NDPX '+out+b'\n')
        else:
            fd=os.open(sink,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
            with os.fdopen(fd,'wb') as f:
                f.write(out)
            sys.stdout.buffer.write(('NDPX_STATUS %d %s\n'%(len(out),sha(out))).encode('ascii'))
        return 0
    sys.stdout.buffer.write(b'HOLD '+field.encode('ascii')+b'\n')
    return 1


if __name__=='__main__':
    # python -I -B ndpx.py <attempt> <primary record sha256> <config sha256> <binding text> [<sink path>]
    a=sys.argv[1:]
    need(len(a) in (4,5),'usage')
    sys.exit(run(a[0],a[1],a[2],a[3],a[4] if len(a)==5 else None))
