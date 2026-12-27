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

raise SystemExit(run(b'{"20261006.C_eval":"5265b84e6f3fce32d9c3cb95d7b02428c5378391958600be1fa0deefff369fcd","20261006.N6":"2ede6735926692139370fb22f12324e0970bb97c00381c6dffc081134464bc4d","20261006.S":"fcc7b4250495ddac3a16dc5dcbfb7ff9ebd115493d37bc0d6aefe4ddafeea1ef","20261006.W1":"bb69cbd8dcd3630cfb2e91f050e8a6613209c450e581c54796ce565e8ceaa9f9","20261006.W2":"e499765f45b7e65a48a75d2f176b5d623ce5d92366c25a5e9a756fde6b539b25","20261006.W4":"bdbb5812f6055d8feaf89a27d6805ca9d5ad8085ea130b94fe5cd2d27580118b","20261007.C_eval":"84435f928693cc0d30fe004168997e24ac609c81589b1350d638d66aaeb6a17a","20261007.N6":"c5099591b8ca44bdb26c0bf3c69826d2e53f144a34a27abbeb91e7366183eb11","20261007.S":"87e74dc54851039f5b9f8a5646b9fc48f664b6509bb7b39284e6066d8fafadc0","20261007.W1":"2d1ae930d5323d44bd9a5d7951cb6ac83c27a82a0f43ffcad8a80d20aef517ad","20261007.W2":"0d20cbbba26bd87d3ae663ae6592a64c4b60e457a1fea7b3fe8f5db3e12a3288","20261007.W4":"f477164cef2cb74e2d9e01296154c19b251de9522e1b00ae6b9fd5b5d2881a57","20261008.C_eval":"92b3981c5b9514016a206721a26aee6568ff8bc08537a14d89f8636e8283cc0e","20261008.N6":"0ad4d73fe1f7eb4d2ae10f7af283c81f7d45ce9590d05b7c8ea8c469105bbd9d","20261008.S":"f66ff675e284a55b47edfe4cbd7b30ccc7b80c82a6c191cd06499297306869db","20261008.W1":"aec25a51dbbc7052bd0e6cc3189e3ceadda7bdc977196db374e588ce572996c7","20261008.W2":"fcfbda4c3c61f73ee7839d369f266d02e8d1851fed31c4f6097db96c64a55aa1","20261008.W4":"365c51271a3a9930b1bd32d148ed5de52d8a2df2c7621a30ec16825e04d9a500","joint.C_eval":"55620888b6050ee3b63b76687631b82cb170cac030512027dc4f5f48c421ca13","joint.N6":"4dccfce86a30c151fafb3c4ac9195d2175333ea759fd31ebb5a547456f60ae9e","joint.S":"0f4832e1df31da8552e17743aa06439de53e8a9dbba6fcb1107c4fa1f2a6d320","joint.W1":"267c18ff9e1448b21617f94613a1d749f2401fb8ea29dedf761138999da6d48a","joint.W2":"ac5e6fbb5daa127291af83fdbd31d1400e6411647713e127b7868d592d313334","joint.W4":"361573ccdf97a97fa7ebbb6aaf1404f1a34beeb4f79bc7bdd0781fb2e229b443"}','2b6e2977d6e643e00db2a450920e2a8f3d61c82bb186ba15b28ba32c52871489','ac3b9dd9cece469186b69db9de65cc80fccdeea085e8baf12573ebc0e66c2226','d17a4e437b3213a242879a264981c097a7472424351a9f9fa311fd85c075bbac'))
PY
