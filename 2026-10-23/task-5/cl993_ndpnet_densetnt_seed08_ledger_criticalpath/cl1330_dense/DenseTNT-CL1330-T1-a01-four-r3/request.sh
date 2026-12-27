set -eu
umask 077
ulimit -c 0
/usr/bin/python3 -IB - <<'PY'
"""Pure projection + pinned 241 reader. No execution on import."""
import hashlib
import json
import math
import os
import re
import stat
import sys

ATTEMPT = 'DenseTNT-CL1330-T1-a01'
ID = ATTEMPT + '-four-r3'
ROOT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
READER = '78866555db3ed03a274c9d764f8568fbc6a3ae27151df719868270f8ea91d658'
SCOPE = 'T1 original input only. A04 noise and curves separated under T1-T4. No such reads here.'
SEEDS = ('20261006','20261007','20261008')
GROUPS = SEEDS + ('joint',)
FIELDS = ('C_eval','N6','S','W1','W2','W4')
PAIRS = ((SEEDS[0], SEEDS[1]),(SEEDS[0], SEEDS[2]),(SEEDS[1], SEEDS[2]))
PL = tuple(m+'_'+p for m in ('swap','native') for p in ('donor','sign','rot'))
HE = ('H_over_E','Hcomb_over_E')
EXTRA = ('C|F0','CG|F0','Sdonor|F0','N1|F0','N2|F0','N3|F0','N4|F0','N5|F0','N6-1se','M1','M2')
ARMS = {'N6|F0':'W4','S|F0':'W1',**{k:k+' minus C_eval' for k in EXTRA}}
MEAN = 'scenario-equal mean'
BOTH = {
    'rank_replaceable':(1,'Spearman of H_w between seeds, replaceable windows (L_w >= 1) [main]','Spearman (average ranks, scene-equal, one computation)'),
    'rank_all':(1,'Spearman of H_w between seeds, all windows','Spearman (average ranks, scene-equal, one computation)'),
    'rank_within':(2,'within-window Spearman of D_w(.) over the 31*L_w swaps',MEAN),
    'excluded':(2,'excluded scenes (fewer than two cells or exact constant on either side)','count'),
    'same':(4,'1: replaceable windows whose oracle swaps are the same action (both non-abstain)','windows'),
    'both_abstain':(4,'1: replaceable windows where both seeds abstain','windows')}
DIRECT = {
    'mean':(3,'oracle-action transfer: scenario-equal mean of D^(dst)_w(a*_src), all windows (zero extension)',MEAN),
    'H':(3,'H-bar of the destination seed',MEAN),
    'ratio':(3,'ratio: transfer mean / H-bar of the destination seed','ratio of means')}
PARTS = {'out':'swap-out term alpha_dst(o*)','in':'swap-in term beta_dst(i*)','interaction':'interaction residual e_dst(o*, i*)'}
CLASSES = {'win':'>m','tie':'within','loss':'<-m'}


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


def points(raw,expected):
    need(len(raw)==1939 and sha(raw)==pin(expected,'points24'),'points24')
    p=parse(raw,'points24')
    need(canon(p)==raw and set(p)=={s+'.'+k for s in GROUPS for k in FIELDS},'points24')
    for k in p:
        pin(p[k],k)
    return p


def views(doc,fp):
    need(doc.get('model')=='DenseTNT' and doc.get('scope')==SCOPE and doc.get('status')=='joint','identity')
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
            token=ATTEMPT+'|F0-29|mm|'+key+'|'+float(x).hex()
            need(sha(token.encode('ascii'))==fp[key],key)
        out[s]=v
    return out


def ratios(doc):
    out={}
    for k in PL:
        cell=doc.get('placebos',{}).get(k)
        if cell is None:
            out[k]=None
            continue
        pair=cell['support']
        need(type(pair) is list and len(pair)==2 and count(pair[0],k)<=count(pair[1],k),k)
        state=cell['state']
        need(state in ('suppressed','defined','zero denominator'),k)
        q=dict(support=list(pair),empty_pool=count(cell['empty_pool'],k),state=state)
        if min(pair)<=4 or state=='suppressed':
            need(state=='suppressed',k)
        else:
            q.update(point=optional(cell.get('point'),k),interval=band(cell.get('interval'),k),
                     undefined_draws=count(cell['undefined_draws'],k,20000))
            need(not q['undefined_draws'] or q['interval'] is None,k)
        out[k]=q
    for k in HE:
        cell=doc.get('summary',{}).get(k)
        if cell is None:
            out[k]=None
            continue
        q={'n':count(cell['n'],k)}
        if q['n']>4:
            q.update(value=optional(cell.get('value'),k),ci95=band(cell.get('ci95'),k))
        out[k]=q
    return out


def pooled(j):
    result={}
    for k in PL+HE:
        c=j.get('mean_of_ratios',{}).get(k)
        if c is None:
            result[k]=None
        elif c.get('state')=='incomplete':
            result[k]={'state':'incomplete'}
        else:
            q=dict(point=optional(c.get('point'),k),band=band(c.get('band'),k),
                   undefined=count(c['undefined'],k,2000 if k in HE else 20000))
            need(not q['undefined'] or q['band'] is None,k)
            result[k]=q
    return result


def arms(view):
    out={}
    for label,key in ARMS.items():
        c=view.get(key)
        if c is None:
            out[label]=None
            continue
        q=dict(point=optional(c.get('point'),key),A95=band(c.get('A95'),key),
               undefined=count(c['undefined'],key,20000))
        need(not q['undefined'] or q['A95'] is None,key)
        out[label]=q
    return out


def find(rows,direction,spec,key):
    table,item,kind=spec
    cells=[r for r in rows if (r['table'],r['direction'],r['item'],r['stat'])==
           (table,direction,item,kind)]
    need(len(cells)<=1,key)
    if not cells:
        return None
    r=cells[0]
    n=count(r['n_scenes'],key)
    if n<=4 or r.get('suppressed_small_cell') is True:
        return dict(suppressed=True)
    val=r.get('value')
    if kind in ('count','windows') and val is not None:
        count(val,key,n)
    v=optional(val,key)
    if key!='mean':
        return v
    q={'value':v}
    for tag,src in [('P95','primary95'),('P9875','nominal9875')]:
        lo,hi=r.get(src+'_low'),r.get(src+'_high')
        q[tag]=None if lo is None and hi is None else band([lo,hi],key)
    return q


def cross(j):
    ext=j['extension']
    need(canon(ext['passing'])==canon(list(map(int,SEEDS))) and
         canon(ext.get('reference_seed'))==b'20261007','extension.passing')
    missing=ext['missing_pairs']
    pairs=ext['pairs']
    keys=[a+'-'+b for a,b in PAIRS]
    need(type(missing) is list and missing==[k for k in keys if k not in pairs] and
         set(pairs)<=set(keys),'missing_pairs')
    m=number(ext['m_mm'],'m_mm')
    need(m>=0,'m_mm')
    shared,directions,details,targets={},{},{},{}
    for a,b in PAIRS:
        key=a+'-'+b
        if key in missing:
            continue
        p=pairs[key]
        need(p['source']==int(a) and p['target']==int(b),'pair.identity')
        r=p['cl168']['tables']
        z=p['cl176']['tables']
        shared[key]={k:find(r,'both',spec,k) for k,spec in BOTH.items()}
        for src,dst in ((a,b),(b,a)):
            direction=src+' -> '+dst
            name=src+'>'+dst
            directions[name]={k:find(r,direction,spec,k) for k,spec in DIRECT.items()}
            terms={k:find(z,direction,(2,t,MEAN),k) for k,t in PARTS.items()}
            for k,cls in CLASSES.items():
                item='2: transfer gain class %s (m = %r; within = [-m, m])'%(cls,m)
                terms[k]=find(r,direction,(4,item,'windows'),k)
            details[name]=terms
    for dst in SEEDS:
        entry=ext['ordinary'].get(dst,{})
        t=entry.get('T')
        if t is None or not all(src+'>'+dst in directions and type(entry.get('Q_'+src)) is dict
                                for src in SEEDS if src!=dst):
            targets[dst]=None
        else:
            targets[dst]=dict(point=optional(t.get('point'),'T'),A98=band(t.get('A98'),'T'))
    return (dict(directions=directions,T=targets,missing_pairs=missing),
            dict(shared=shared,directions=details))


def project(read, fp, cfg):
    pin(cfg,'config')
    summary=parse(read('restricted/restricted_summary.json'),'restricted_summary')
    sv=views(summary,fp)
    j=parse(read('restricted/joint.json'),'joint')
    jv=views(j,fp)
    need(set(j['receipts'])==set(SEEDS),'receipts')
    group1={}
    for s in SEEDS:
        stage='closed-'+s
        c=parse(read('reader-journal/'+stage),stage)
        need(c.get('attempt')==ATTEMPT and c.get('grant')==READER and
             c.get('config')==cfg and c.get('stage')==stage,stage)
        b=read('restricted/'+s+'/seed.json')
        need(sha(b)==pin(c.get('body'),stage)==j['receipts'][s],s+'.seed_sha256')
        doc=parse(b,s+'.seed')
        need(doc['model']=='DenseTNT' and doc['scope']=='T1' and type(doc['seed']) is int and
             doc['seed']==int(s) and doc['binding']==cfg and doc['gate']['pass'] is True,s+'.identity')
        group1[s]=ratios(doc)
    group1['joint']=pooled(j)
    g2,g3=cross(j)
    g4={}
    for s in GROUPS:
        g4[s]=arms(sv[s])
        other=arms(jv[s])
        for k in ARMS:
            need(canon(g4[s][k])==canon(other[k]),s+'.'+k)
    return dict(ratios=group1,transfer=g2,diagnostics=g3,arms=g4)


ALLOWED = ('restricted/restricted_summary.json','restricted/joint.json') + tuple(
    x for s in SEEDS for x in ('reader-journal/closed-'+s,'restricted/'+s+'/seed.json'))
UID=1000090


def directory(st):
    need(stat.S_ISDIR(st.st_mode) and st.st_uid==UID and stat.S_IMODE(st.st_mode)==0o700,'directory')


def regular(st):
    need(stat.S_ISREG(st.st_mode) and st.st_uid==UID and st.st_nlink==1 and
         stat.S_IMODE(st.st_mode)==0o600 and st.st_size>0,'file')
    return st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns


def consume(fp,cfg):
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
        for name in ROOT.strip('/').split('/'):
            root=folder(name,root)
        directory(os.fstat(root))
        dirs['']=root
        seen=set()
        identities=set()
        def read(path):
            need(path in ALLOWED and path not in seen,'path')
            seen.add(path)
            parts=path.split('/')
            key=''
            for name in parts[:-1]:
                p=key+'/'+name
                if p not in dirs:
                    dirs[p]=folder(name,dirs[key])
                    directory(os.fstat(dirs[p]))
                key=p
            fd=dirs[key]
            name=parts[-1]
            journal=parts[0]=='reader-journal'
            if journal:
                # Marker metadata only. Never open or enumerate this directory.
                directory(os.lstat(name+'.done',dir_fd=fd))
            before=regular(os.lstat(name,dir_fd=fd))
            need(before[:2] not in identities,'file')
            identities.add(before[:2])
            limit=4096 if journal else 128*1024*1024
            need(before[2]<=limit,'size')
            h=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC,dir_fd=fd)
            with os.fdopen(h,'rb') as src:
                need(regular(os.fstat(h))==before,'file')
                b=src.read(before[2]+1)
                need(len(b)==before[2] and regular(os.fstat(h))==before==regular(os.lstat(name,dir_fd=fd)),'file')
            return b
        result=project(read,fp,cfg)
        need(seen==set(ALLOWED),'path')
        return result


def run(raw,expected,cfg,binding):
    field='schema'
    try:
        data=consume(points(raw,expected),cfg)
        out=canon(dict(extraction=ID,attempt=ATTEMPT,binding=binding,groups=data))
        need(len(out)<=262144,'size')
    except Hold as e:
        field=e.args[0]
    except Exception:
        pass
    else:
        sys.stdout.buffer.write(b'FOUR '+out+b'\n')
        return 0
    sys.stdout.buffer.write(b'HOLD '+field.encode('ascii')+b'\n')
    return 1

raise SystemExit(run(b'{"20261006.C_eval":"5265b84e6f3fce32d9c3cb95d7b02428c5378391958600be1fa0deefff369fcd","20261006.N6":"2ede6735926692139370fb22f12324e0970bb97c00381c6dffc081134464bc4d","20261006.S":"fcc7b4250495ddac3a16dc5dcbfb7ff9ebd115493d37bc0d6aefe4ddafeea1ef","20261006.W1":"bb69cbd8dcd3630cfb2e91f050e8a6613209c450e581c54796ce565e8ceaa9f9","20261006.W2":"e499765f45b7e65a48a75d2f176b5d623ce5d92366c25a5e9a756fde6b539b25","20261006.W4":"bdbb5812f6055d8feaf89a27d6805ca9d5ad8085ea130b94fe5cd2d27580118b","20261007.C_eval":"84435f928693cc0d30fe004168997e24ac609c81589b1350d638d66aaeb6a17a","20261007.N6":"c5099591b8ca44bdb26c0bf3c69826d2e53f144a34a27abbeb91e7366183eb11","20261007.S":"87e74dc54851039f5b9f8a5646b9fc48f664b6509bb7b39284e6066d8fafadc0","20261007.W1":"2d1ae930d5323d44bd9a5d7951cb6ac83c27a82a0f43ffcad8a80d20aef517ad","20261007.W2":"0d20cbbba26bd87d3ae663ae6592a64c4b60e457a1fea7b3fe8f5db3e12a3288","20261007.W4":"f477164cef2cb74e2d9e01296154c19b251de9522e1b00ae6b9fd5b5d2881a57","20261008.C_eval":"92b3981c5b9514016a206721a26aee6568ff8bc08537a14d89f8636e8283cc0e","20261008.N6":"0ad4d73fe1f7eb4d2ae10f7af283c81f7d45ce9590d05b7c8ea8c469105bbd9d","20261008.S":"f66ff675e284a55b47edfe4cbd7b30ccc7b80c82a6c191cd06499297306869db","20261008.W1":"aec25a51dbbc7052bd0e6cc3189e3ceadda7bdc977196db374e588ce572996c7","20261008.W2":"fcfbda4c3c61f73ee7839d369f266d02e8d1851fed31c4f6097db96c64a55aa1","20261008.W4":"365c51271a3a9930b1bd32d148ed5de52d8a2df2c7621a30ec16825e04d9a500","joint.C_eval":"55620888b6050ee3b63b76687631b82cb170cac030512027dc4f5f48c421ca13","joint.N6":"4dccfce86a30c151fafb3c4ac9195d2175333ea759fd31ebb5a547456f60ae9e","joint.S":"0f4832e1df31da8552e17743aa06439de53e8a9dbba6fcb1107c4fa1f2a6d320","joint.W1":"267c18ff9e1448b21617f94613a1d749f2401fb8ea29dedf761138999da6d48a","joint.W2":"ac5e6fbb5daa127291af83fdbd31d1400e6411647713e127b7868d592d313334","joint.W4":"361573ccdf97a97fa7ebbb6aaf1404f1a34beeb4f79bc7bdd0781fb2e229b443"}','2b6e2977d6e643e00db2a450920e2a8f3d61c82bb186ba15b28ba32c52871489','ac3b9dd9cece469186b69db9de65cc80fccdeea085e8baf12573ebc0e66c2226','7dbcdbb0322a94b46c9af4513cc1df42d2877030d7ba52d6df7a7ac9499c24a1'))
PY
