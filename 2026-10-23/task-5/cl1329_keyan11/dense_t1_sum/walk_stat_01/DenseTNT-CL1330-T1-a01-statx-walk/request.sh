set -eu
umask 077
ulimit -c 0
/usr/bin/python3 -IB - <<'PY'
"""Pure projection + pinned 241 reader for the owner's status export of 2026-12-22 (research 11).
Derived from sumx2.py (85056621, run once as ssh_log #10485): same helpers, host checks, directory and file checks,
fingerprint check of the F0-29 main table, receipt and identity checks, output frame; new field list.
Reads exactly four files: joint.json and the three seed.json. Nothing else. No execution on import.
Status only, no readings: the projection status, the bounded failure labels (stage, category), the donor-sequence
equality flag and the draw count. Labels follow the producers' bounded vocabulary (writers._LABEL and
projection_sign.category_of); any other text is held by field name."""
import hashlib
import json
import math
import os
import re
import stat
import sys

ATTEMPT = 'DenseTNT-CL1330-T1-a01'
ID = ATTEMPT + '-statx-r1'
ROOT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
READER = '78866555db3ed03a274c9d764f8568fbc6a3ae27151df719868270f8ea91d658'
SCOPE = 'T1 original input only. A04 noise and curves separated under T1-T4. No such reads here.'
SEEDS = ('20261006','20261007','20261008')
GROUPS = SEEDS + ('joint',)
FIELDS = ('C_eval','N6','S','W1','W2','W4')
STATUS = ('complete','failed')
LABEL = re.compile(r'[a-z][a-z0-9_:]{0,63}|unexpected_[A-Za-z][A-Za-z0-9_]{0,39}')
STAGE = re.compile(r'[a-z][a-z0-9_]{0,31}')
DRAWS = 10**7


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


def points(raw,expected):
    need(len(raw)==1939 and sha(raw)==pin(expected,'points24'),'points24')
    p=parse(raw,'points24')
    need(canon(p)==raw and set(p)=={s+'.'+k for s in GROUPS for k in FIELDS},'points24')
    for k in p:
        pin(p[k],k)
    return p


def views(doc,fp):
    # Unchanged from sumx2.py: identity, three passing gates, and the 24 F0-29 points against the main-table
    # fingerprints. Used here only to authenticate joint.json; nothing of it is returned.
    need(doc.get('model')=='DenseTNT' and doc.get('scope')==SCOPE and doc.get('status')=='joint','identity')
    need(canon(doc.get('passing'))==canon(list(map(int,SEEDS))) and doc.get('n_passing')==3 and
         len(doc['gates'])==3 and all(g['pass'] is True for g in doc['gates']) and
         set(doc['per_seed'])==set(SEEDS),'passing')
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


def label(x,k):
    need(type(x) is str and LABEL.fullmatch(x),k)
    return x


def failure(x,k):
    # A failure record of the producers: dict(stage=..., category=...) or absent/None.
    if x is None:
        return None
    need(type(x) is dict and set(x)=={'stage','category'},k)
    need(type(x['stage']) is str and STAGE.fullmatch(x['stage']),k)
    return dict(stage=x['stage'],category=label(x['category'],k))


def joint_status(j):
    # joint.json extension.projection: projected.site() returns either PJ.build(...) (status, analysis_status, ...)
    # or, if it raised, dict(status='failed', failure=dict(stage='reading', category=...)).
    e=j.get('extension')
    need(type(e) is dict,'extension')
    p=e.get('projection')
    need(type(p) is dict,'projection')
    st=p.get('status')
    need(type(st) is str and st in STATUS,'projection.status')
    a=p.get('analysis_status')
    analysis=None
    if a is not None:
        need(type(a) is dict and set(a)==set(SEEDS),'projection.analysis_status')
        analysis={}
        for s in SEEDS:
            x=a[s]
            k='projection.analysis_status.'+s
            need(type(x) is dict and set(x)=={'status','category'} and type(x['status']) is str and
                 x['status'] in STATUS,k)
            analysis[s]=dict(status=x['status'],category=None if x['category'] is None else label(x['category'],k))
    return dict(status=st,analysis_status=analysis,failure=failure(p.get('failure'),'projection.failure'))


def seed_status(doc,s):
    # seed.json projection: projected.seed() -> status, failure (None when complete), donor_sequence.
    k=s+'.projection'
    x=doc.get('projection')
    need(type(x) is dict,k)
    st=x.get('status')
    need(type(st) is str and st in STATUS,k+'.status')
    seq=x.get('donor_sequence')
    need(type(seq) is dict and 'equal' in seq and 'draws' in seq and type(seq['equal']) is bool,k+'.donor_sequence')
    draws=None if seq['draws'] is None else count(seq['draws'],k+'.donor_sequence',DRAWS)
    return dict(status=st,failure=failure(x.get('failure'),k+'.failure'),
                donor_sequence=dict(equal=seq['equal'],draws=draws))


def project(read, fp, cfg):
    pin(cfg,'config')
    j=parse(read('restricted/joint.json'),'joint')
    views(j,fp)
    need(type(j.get('receipts')) is dict and set(j['receipts'])==set(SEEDS),'receipts')
    seeds={}
    for i,s in enumerate(SEEDS):
        b=read('restricted/'+s+'/seed.json')
        need(sha(b)==pin(j['receipts'][s],s+'.seed_sha256'),s+'.seed_sha256')
        doc=parse(b,s+'.seed')
        need(doc.get('model')=='DenseTNT' and doc.get('scope')=='T1' and type(doc.get('seed')) is int and
             doc['seed']==int(s) and doc.get('binding')==cfg and type(doc.get('gate')) is dict and
             doc['gate'].get('pass') is True,s+'.identity')
        need(canon(doc['gate'])==canon(j['gates'][i]),'gates.'+s)
        seeds[s]=seed_status(doc,s)
    return dict(joint=joint_status(j),seeds=seeds)


ALLOWED = ('restricted/joint.json',) + tuple('restricted/'+s+'/seed.json' for s in SEEDS)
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
        need(len(out)<=16384,'size')
    except Hold as e:
        field=e.args[0]
    except Exception:
        pass
    else:
        sys.stdout.buffer.write(b'STAT '+out+b'\n')
        return 0
    sys.stdout.buffer.write(b'HOLD '+field.encode('ascii')+b'\n')
    return 1

raise SystemExit(run(b'{"20261006.C_eval":"990b8b23e4ac1776da0be5065e4c37bbfaae2cec8535b513f3253389e39ff7c8","20261006.N6":"ab642d91f4dc22e3525b77c434f17905ce2f07a9a3aac4a190814f3aff9596cc","20261006.S":"55154e327eccd051a7354da9222f523db04c02c80bcc3a859d80c55a624628fc","20261006.W1":"3013d59142296b3c90bb2dc3ed8b941a8a644e81421452b02292b65249ef9337","20261006.W2":"040c1ae792012ae7e822aa6a3dd90630052d3b9a26c19fcb3c239b2eb1c23ce4","20261006.W4":"2c0bdaf700968fd4b6ac11586a700b98630420b7052063de6546ebf8bbd75852","20261007.C_eval":"bc4df58548c610f3f7949f1cd51536d6d9204c3fb937a2489f663c5d2d22ed64","20261007.N6":"74a4bb427fcd57c5541ae78048681fb7d5c02648787478cfb808a186010af40d","20261007.S":"307e5fa211886b8b5bdbea9d58075805e40f3c73aea3eb3bb3c933e902be4aac","20261007.W1":"9d4afed2e04f2b2a4f95de305c9d65e7c65947c25809a9e9b7875618dec6e354","20261007.W2":"b886afae2cbd5d70999f87ce63b3c6dc9d9f26129918583fc5d68c0cf0f91c9a","20261007.W4":"dbd5a0fa786c8b192ced1808c4aa14a7d6e907af0911eca48a6ebc9353c55d97","20261008.C_eval":"69570e805943fddcef2008409b392db4df150e374c0e650a76e263f84ed48d45","20261008.N6":"5663f45b057548813b0cc7148b60be7108e3717638162e749ef9a6c31ed3d79b","20261008.S":"65d8b1e0c108660c2350a2d1bc43c973e5cdda2b8fc77a497eacfead3afa4a32","20261008.W1":"09489aacd37da18a9df992fce43518cabed0336a7982ff10eb1676944a980799","20261008.W2":"05501a82bde936e6295c8f0d608a18e31d7f290b871d87a0bc3e5b70577bdcc9","20261008.W4":"4e4d60107eb61ea6bf31b66acf36cf7a142310c9fe7a4ebd304f1f7d91a09f80","joint.C_eval":"35459a9672fb93a5ad9d5e883f83c725b719dde009a6f18d16c3b5b57a4d5564","joint.N6":"94c6c335726e5e5589049ccec995d6d6d6b60182b79ffd5b7f606a10bd55083c","joint.S":"30fc606bfd395c93a3b7fb8c5e81b2a4973b6a3b0d736f21e3d322c7389af083","joint.W1":"5eec48d496715e7fb00932ce201837b49645dd616416b4d5e762c290bf6f1332","joint.W2":"5acb6512fa0f377ac16f0551d19b0d480e94836f3e316708d96d1f701f8178f8","joint.W4":"aa979f02799b9e81d1fe91faa219ee2b576dee3962e37cd027314f80f9504072"}','e058aa84742932488e4e02b99809ce34d10c8e7d030052beaaafb95726adbaf2','cbc883d0c4e77aa2fb686c663922b222deb80443c1a33ff2c6d02e1acdb66060','57c6d9ac236f40421ee192ca0b46e0c3226a286c9c98f1cc087e21f9a12b429c'))
PY
