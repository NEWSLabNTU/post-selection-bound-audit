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

raise SystemExit(run(b'{"20261006.C_eval":"990b8b23e4ac1776da0be5065e4c37bbfaae2cec8535b513f3253389e39ff7c8","20261006.N6":"ab642d91f4dc22e3525b77c434f17905ce2f07a9a3aac4a190814f3aff9596cc","20261006.S":"55154e327eccd051a7354da9222f523db04c02c80bcc3a859d80c55a624628fc","20261006.W1":"3013d59142296b3c90bb2dc3ed8b941a8a644e81421452b02292b65249ef9337","20261006.W2":"040c1ae792012ae7e822aa6a3dd90630052d3b9a26c19fcb3c239b2eb1c23ce4","20261006.W4":"2c0bdaf700968fd4b6ac11586a700b98630420b7052063de6546ebf8bbd75852","20261007.C_eval":"bc4df58548c610f3f7949f1cd51536d6d9204c3fb937a2489f663c5d2d22ed64","20261007.N6":"74a4bb427fcd57c5541ae78048681fb7d5c02648787478cfb808a186010af40d","20261007.S":"307e5fa211886b8b5bdbea9d58075805e40f3c73aea3eb3bb3c933e902be4aac","20261007.W1":"9d4afed2e04f2b2a4f95de305c9d65e7c65947c25809a9e9b7875618dec6e354","20261007.W2":"b886afae2cbd5d70999f87ce63b3c6dc9d9f26129918583fc5d68c0cf0f91c9a","20261007.W4":"dbd5a0fa786c8b192ced1808c4aa14a7d6e907af0911eca48a6ebc9353c55d97","20261008.C_eval":"69570e805943fddcef2008409b392db4df150e374c0e650a76e263f84ed48d45","20261008.N6":"5663f45b057548813b0cc7148b60be7108e3717638162e749ef9a6c31ed3d79b","20261008.S":"65d8b1e0c108660c2350a2d1bc43c973e5cdda2b8fc77a497eacfead3afa4a32","20261008.W1":"09489aacd37da18a9df992fce43518cabed0336a7982ff10eb1676944a980799","20261008.W2":"05501a82bde936e6295c8f0d608a18e31d7f290b871d87a0bc3e5b70577bdcc9","20261008.W4":"4e4d60107eb61ea6bf31b66acf36cf7a142310c9fe7a4ebd304f1f7d91a09f80","joint.C_eval":"35459a9672fb93a5ad9d5e883f83c725b719dde009a6f18d16c3b5b57a4d5564","joint.N6":"94c6c335726e5e5589049ccec995d6d6d6b60182b79ffd5b7f606a10bd55083c","joint.S":"30fc606bfd395c93a3b7fb8c5e81b2a4973b6a3b0d736f21e3d322c7389af083","joint.W1":"5eec48d496715e7fb00932ce201837b49645dd616416b4d5e762c290bf6f1332","joint.W2":"5acb6512fa0f377ac16f0551d19b0d480e94836f3e316708d96d1f701f8178f8","joint.W4":"aa979f02799b9e81d1fe91faa219ee2b576dee3962e37cd027314f80f9504072"}','e058aa84742932488e4e02b99809ce34d10c8e7d030052beaaafb95726adbaf2','cbc883d0c4e77aa2fb686c663922b222deb80443c1a33ff2c6d02e1acdb66060','5f458e4980b17bda427457faffeacd909cf45c92c73bd350f4f352f25f6b23d8'))
PY
