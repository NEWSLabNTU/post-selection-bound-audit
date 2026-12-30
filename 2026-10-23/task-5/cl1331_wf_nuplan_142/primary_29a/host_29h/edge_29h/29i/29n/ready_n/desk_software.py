"""Only for a subsequent, externally authenticated, single-use software release.
PC-only. The coordinator supplies authoritative original order and claims hashes,
observed validity, nonwithdrawal and exclusive slot. No authorization is minted.
This desk never invokes SSH or takes a slot. 'before' and 'receive' are for that
later release only, never for testing or checking whether the site is ready.
"""
from pathlib import Path
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from types import ModuleType
import json
import os
import re
import sys

D=Path(__file__).resolve().parent
LOCAL=D/'records'
SELF=D/'desk_software.py'
RENDER='df4000c7381f6b83ba97b221429eaf6c76c6630230eb4cdd7fa8ec6ba8584f52'
RAW='7490c6ba1b38106dd31fba80d3ae34ff82392f6ad348abcbcbd045db813fddbd'
BODY='26b1f6aeb42f0f6e941e43becc244f64130cc799bce9d53fa434e856995d091e'
TZ=timezone(timedelta(hours=8))


def need(ok,message):
    if not ok:
        raise ValueError(message)


def h(buf):
    return sha256(buf).hexdigest()


def renderer():
    path=D/'make_request.py'
    raw=path.read_bytes()
    need(path.resolve(strict=True)==path and h(raw)==RENDER,'renderer')
    m=ModuleType('p09_local_renderer')
    m.__file__=str(path)
    exec(compile(raw,'make_request.py','exec',dont_inherit=True),vars(m))
    return m


def origin(m,basename,order_sha,claims_sha):
    need(re.fullmatch(r'[A-Za-z0-9_-]+\.md',basename) and
         all(re.fullmatch(r'[0-9a-f]{64}',v) for v in (order_sha,claims_sha)),'origin')
    doc=m.DESK/basename
    receipt=doc.with_name('CLAIMS_'+doc.stem+'.txt')
    text=m.authority(doc,receipt,order_sha,claims_sha)
    check_scope(m,text,h(m.exact(SELF)))
    return dict(order=basename,order_sha256=order_sha,claims_sha256=claims_sha)


def check_scope(m,text,self_sha):
    public,sep,claims=text.partition('```claims')
    need(sep and re.search(r'^Action: (?:approve|run|launch|release)\b',public,re.M) and
         all(token in public for token in ('SOFTWARE_ONLY',m.SITE,m.NAME)),'scope')
    wanted={m.REQUEST:RAW,m.WRAPPER:m.SSH,SELF:self_sha,m.BASE/'SOFTWARE56.json':m.PLAN}
    for path,digest in wanted.items():
        rel='T5/'+path.relative_to(m.T5).as_posix()
        rows=[line.split(' | ') for line in claims.splitlines()
              if ' | sha | ' in line or ' | exec | ' in line]
        pins=[row[3] for row in rows if len(row)==4 and row[2].replace('\\','/')==rel]
        need(pins==[digest],'approved member')


def candidate(m):
    raw,body=m.render()
    need((h(raw),len(raw),body)==(RAW,512670,BODY) and
         m.exact(m.REQUEST,RAW)==raw,'unapproved version')
    return raw


def unused(directory):
    # Same numbering rule as original CL131. No record is opened here.
    names=[p.name for p in directory.iterdir() if p.is_dir()]
    n=len(names)+1
    need(not any(x.startswith(f'{n:04d}_') for x in names),'number occupied')
    return n


def stamp():
    return datetime.now(TZ).isoformat(timespec='seconds')


def write_new(m,path,obj):
    body=m.enc(obj)
    with path.open('xb') as f:
        need(f.write(body)==len(body),'short record')
        f.flush()
        os.fsync(f.fileno())
    need(m.exact(path,h(body))==body,'record reread')
    return h(body)


def before(m,release):
    need(not os.path.lexists(LOCAL/'sentinel.json') and
         not os.path.lexists(LOCAL/'accepted.json'),'already bound')
    candidate(m)
    n=unused(m.LOG)
    doc=dict(release,host=m.SITE,n=n,prepared=stamp(),request_sha256=RAW,packet_sha256=BODY)
    pin=write_new(m,LOCAL/'sentinel.json',doc)
    print('PC_PRECHECK_ONLY',n,pin)


def iso(value):
    parsed=datetime.fromisoformat(value)
    need(parsed.utcoffset()==timedelta(hours=8) and
         parsed.isoformat(timespec='seconds')==value,'timestamp')
    return parsed


def unique(items):
    data=dict(items)
    need(len(data)==len(items),'duplicate key')
    return data


def verify(m,release,sentinel,n,wrapper_rc,raw,logged,meta,so,se):
    pre=json.loads(sentinel,object_pairs_hook=unique)
    need(type(n) is int and n>0 and type(wrapper_rc) is int and wrapper_rc==0,'local exit')
    need(m.enc(dict(release,host=m.SITE,n=n,prepared=pre['prepared'],
                    request_sha256=RAW,packet_sha256=BODY))==sentinel,'precheck')
    info=json.loads(meta,object_pairs_hook=unique)
    need(set(info)=={'n','host','start','end','rc','request_sha256','stdout_sha256','stderr_sha256'}
         and type(info['n']) is int and info['n']==n and info['host']==m.SITE,'log origin')
    need(type(info['rc']) is int and info['rc']==0 and se==b'','remote exit')
    need(iso(pre['prepared'])<=iso(info['start'])<=iso(info['end']),'order of events')
    need(h(raw)==info['request_sha256']==RAW and
         logged in (raw,raw.replace(b'\n',b'\r\n')),'transcript')
    need(info['stderr_sha256']==h(se) and info['stdout_sha256']==h(so),'stream integrity')
    need(so==m.enc(dict(state='SOFTWARE_ONLY',count=56,packet_sha256=BODY)),'terminal')
    return dict(release,**info,wrapper_rc=wrapper_rc,state='SOFTWARE_ONLY',count=56,
                packet_sha256=BODY,precheck_sha256=h(sentinel),meta_sha256=h(meta),
                request_record_sha256=h(logged))


def receive(m,release,pre_sha,n,wrapper_rc):
    pre=m.exact(LOCAL/'sentinel.json',pre_sha)
    # Bind the number before any log path is constructed.
    saved=json.loads(pre,object_pairs_hook=unique)
    need(type(saved['n']) is int and saved['n']==n and n>0 and saved['host']==m.SITE and
         saved['request_sha256']==RAW and all(saved[k]==v for k,v in release.items()),'assigned log')
    folder=m.LOG/(f'{n:04d}_'+m.SITE)
    raw=m.exact(m.REQUEST,RAW)
    parts=[m.exact(folder/k) for k in ('request.txt','meta.json','stdout.txt','stderr.txt')]
    obj=verify(m,release,pre,n,wrapper_rc,raw,*parts)
    pin=write_new(m,LOCAL/'accepted.json',obj)
    print('PC_SOFTWARE_ONLY',n,pin)


if __name__=='__main__':
    mode,*args=sys.argv[1:]
    need((mode,len(args)) in (('before',3),('receive',6)),'syntax')
    module=renderer()
    approved=origin(module,*args[:3])
    if mode=='before':
        before(module,approved)
    else:
        receive(module,approved,args[3],int(args[4]),int(args[5]))
