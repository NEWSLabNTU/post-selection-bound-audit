set -eu
umask 077
ulimit -c 0
/usr/bin/python3 -IB - <<'PY'
"""Pure projection + pinned 241 reader for the owner's summary export of 2026-12-22 (research 11).
Derived from cl1330_dense/four_pc01/four.py (024a49ef): same helpers, host checks, directory and file checks,
fingerprint check of the F0-29 main table and output frame; new field list. No execution on import.
Reads exactly five files: restricted_summary.json, joint.json and the three seed.json. Nothing else.
Version 2 of sumx.py (3d9d48b4): row() takes the row label separately from the hold field (the synthetic run of
version 1 held every W3 row because the label test saw the full field)."""
import hashlib
import json
import math
import os
import re
import stat
import sys

ATTEMPT = 'DenseTNT-CL1330-T1-a01'
ID = ATTEMPT + '-sumx-r1'
ROOT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
READER = '78866555db3ed03a274c9d764f8568fbc6a3ae27151df719868270f8ea91d658'
SCOPE = 'T1 original input only. A04 noise and curves separated under T1-T4. No such reads here.'
SEEDS = ('20261006','20261007','20261008')
GROUPS = SEEDS + ('joint',)
FIELDS = ('C_eval','N6','S','W1','W2','W4')
VIEW = 'F0-36-weight6'
EXTRA = ('C|F0','CG|F0','Sdonor|F0','N1|F0','N2|F0','N3|F0','N4|F0','N5|F0','N6-1se','M1','M2')
ROWS = FIELDS + ('W3',) + tuple(k+' minus C_eval' for k in EXTRA)
GRADES = ('A','B','C','D','E')
STATS = ('E','H','Hdel','Hdelall','Hcomb','H_nat','model_minus_CV')
POLICIES = ('R_swap','H_cv_zero','H_cv','G_direct','G_direct_forced','P_del','G_rank')
K2 = ('boundary','boundary_abs','order_mean','order_absolute_mean','order_max')
K7 = ('hindsight','S')
K7COLS = ('J0-JR','J0-JO','JO-JR','JD-JR','JD-JO')
METRICS = ('L','K')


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


def text(x,k):
    if x is None:
        return None
    need(type(x) is str and 0<len(x)<=2000,k)
    return x


def points(raw,expected):
    need(len(raw)==1939 and sha(raw)==pin(expected,'points24'),'points24')
    p=parse(raw,'points24')
    need(canon(p)==raw and set(p)=={s+'.'+k for s in GROUPS for k in FIELDS},'points24')
    for k in p:
        pin(p[k],k)
    return p


def views(doc,fp):
    # Unchanged from four.py: identity, three passing gates, and the 24 F0-29 points against the main-table fingerprints.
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


def row(c,name,key):
    # name: the row label (C_eval, W3, 'M1 minus C_eval', ...); key: the hold field reported on a mismatch.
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
    # All rows of F0-36-weight6 for the three seeds and the pooled view; C_eval equal to F0-29 at full precision.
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


def summary(doc,s):
    st=doc.get('summary')
    need(type(st) is dict,s+'.summary')
    out={}
    for k in STATS:
        c=st.get(k)
        key=s+'.summary.'+k
        if c is None:
            out[k]=None
            continue
        need(type(c) is dict and 'n' in c,key)
        n=count(c['n'],key)
        if set(c)=={'n'}:
            out[k]={'n':n}
            continue
        need(n>4 and {'n','mean','ci95','median','q25','q75'}<=set(c),key)
        out[k]=dict(n=n,mean=optional(c['mean'],key),ci95=band(c['ci95'],key),median=optional(c['median'],key),
                    q25=optional(c['q25'],key),q75=optional(c['q75'],key))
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


def project(read, fp, cfg):
    pin(cfg,'config')
    rs=parse(read('restricted/restricted_summary.json'),'restricted_summary')
    base_rs=views(rs,fp)
    j=parse(read('restricted/joint.json'),'joint')
    base_j=views(j,fp)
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
        need(doc.get('model')=='DenseTNT' and doc.get('scope')=='T1' and type(doc.get('seed')) is int and
             doc['seed']==int(s) and doc.get('binding')==cfg and type(doc.get('gate')) is dict and
             doc['gate'].get('pass') is True,s+'.identity')
        need(canon(doc['gate'])==canon(rs['gates'][i]),'gates.'+s)
        stats[s]=summary(doc,s)
        ctl[s]=controls(doc,s)
    return dict(restricted_summary=dict(gates=g,delta_mm=delta,weight6=w_rs),summary=stats,controls=ctl,
                projection=projection(j))


ALLOWED = ('restricted/restricted_summary.json','restricted/joint.json') + tuple(
    'restricted/'+s+'/seed.json' for s in SEEDS)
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
            before=regular(os.lstat(name,dir_fd=fd))
            need(before[:2] not in identities,'file')
            identities.add(before[:2])
            need(before[2]<=128*1024*1024,'size')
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
        sys.stdout.buffer.write(b'SUMX '+out+b'\n')
        return 0
    sys.stdout.buffer.write(b'HOLD '+field.encode('ascii')+b'\n')
    return 1

raise SystemExit(run(b'{"20261006.C_eval":"5265b84e6f3fce32d9c3cb95d7b02428c5378391958600be1fa0deefff369fcd","20261006.N6":"2ede6735926692139370fb22f12324e0970bb97c00381c6dffc081134464bc4d","20261006.S":"fcc7b4250495ddac3a16dc5dcbfb7ff9ebd115493d37bc0d6aefe4ddafeea1ef","20261006.W1":"bb69cbd8dcd3630cfb2e91f050e8a6613209c450e581c54796ce565e8ceaa9f9","20261006.W2":"e499765f45b7e65a48a75d2f176b5d623ce5d92366c25a5e9a756fde6b539b25","20261006.W4":"bdbb5812f6055d8feaf89a27d6805ca9d5ad8085ea130b94fe5cd2d27580118b","20261007.C_eval":"84435f928693cc0d30fe004168997e24ac609c81589b1350d638d66aaeb6a17a","20261007.N6":"c5099591b8ca44bdb26c0bf3c69826d2e53f144a34a27abbeb91e7366183eb11","20261007.S":"87e74dc54851039f5b9f8a5646b9fc48f664b6509bb7b39284e6066d8fafadc0","20261007.W1":"2d1ae930d5323d44bd9a5d7951cb6ac83c27a82a0f43ffcad8a80d20aef517ad","20261007.W2":"0d20cbbba26bd87d3ae663ae6592a64c4b60e457a1fea7b3fe8f5db3e12a3288","20261007.W4":"f477164cef2cb74e2d9e01296154c19b251de9522e1b00ae6b9fd5b5d2881a57","20261008.C_eval":"92b3981c5b9514016a206721a26aee6568ff8bc08537a14d89f8636e8283cc0e","20261008.N6":"0ad4d73fe1f7eb4d2ae10f7af283c81f7d45ce9590d05b7c8ea8c469105bbd9d","20261008.S":"f66ff675e284a55b47edfe4cbd7b30ccc7b80c82a6c191cd06499297306869db","20261008.W1":"aec25a51dbbc7052bd0e6cc3189e3ceadda7bdc977196db374e588ce572996c7","20261008.W2":"fcfbda4c3c61f73ee7839d369f266d02e8d1851fed31c4f6097db96c64a55aa1","20261008.W4":"365c51271a3a9930b1bd32d148ed5de52d8a2df2c7621a30ec16825e04d9a500","joint.C_eval":"55620888b6050ee3b63b76687631b82cb170cac030512027dc4f5f48c421ca13","joint.N6":"4dccfce86a30c151fafb3c4ac9195d2175333ea759fd31ebb5a547456f60ae9e","joint.S":"0f4832e1df31da8552e17743aa06439de53e8a9dbba6fcb1107c4fa1f2a6d320","joint.W1":"267c18ff9e1448b21617f94613a1d749f2401fb8ea29dedf761138999da6d48a","joint.W2":"ac5e6fbb5daa127291af83fdbd31d1400e6411647713e127b7868d592d313334","joint.W4":"361573ccdf97a97fa7ebbb6aaf1404f1a34beeb4f79bc7bdd0781fb2e229b443"}','2b6e2977d6e643e00db2a450920e2a8f3d61c82bb186ba15b28ba32c52871489','ac3b9dd9cece469186b69db9de65cc80fccdeea085e8baf12573ebc0e66c2226','b1e49fee27458de150c18fedcf817f3b01e296f0439cb57add5b903df42d13b0'))
PY
