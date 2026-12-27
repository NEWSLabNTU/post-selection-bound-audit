"""PC custody only. Never opens a network connection or calls a station entry.
Use the original 142 operator for the unique send. Real authority, revocation,
clock, exclusive handoff and unspent status require independent confirmation.
"""
import datetime as dt, hashlib, io, json, os, re, sys, time, zipfile
from pathlib import Path, PurePosixPath
D=Path(__file__).resolve().parent
P=D.parent
T=P.parents[3]
O=T/'cl_mainline_operations_20261222'
M=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/mig142_pc_r1'
B=M/'install_pc01'
R=T/'cl471_wayformer_training/remote'
ISSUE='WF142_SOFTWARE_ONLY'
I=D/('issue_'+ISSUE)
ROOT='/tmp3/thsxw_wf/wf1206'
IP='10.2.15.142'
ARCHIVE='e648a7b79d0c2b09f11f9c52e7b47cd99c6d4bcb95c198117c52e7177ce3cde9'
MANIFEST='3d39728eb41c36303f3964e6fd73fc0d33d08cb1d12327733b9bb6f1840fbe7d'
PROPOSAL='7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'
PROGRAM='9959461f5185acfe02c528d3892adf00f41b50bbaab6299d7983f9a9977f6744'
RENDER='dc4eb5300eb33cd2f3ef55ba4fd0e773a91cf30b2cd3ce40556d84e97bbb000e'
SSH='03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d'
HISTORY='a2371c6536def745cf2267deb98cfa298a273f8803a6f37a56b77bcb7e1c7833'
def need(ok,msg):
    if not ok: raise ValueError(msg)
def H(b):return hashlib.sha256(b).hexdigest()
def pack(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def pin(x):
    need(type(x) is str and re.fullmatch('[0-9a-f]{64}',x) and x!='0'*64,'pin')
    return x
def read(p):
    need(p.is_file() and p.resolve(strict=True)==p and not p.is_symlink(),'path')
    return p.read_bytes()
def exact(p,h):
    b=read(p)
    need(H(b)==pin(h),'pin '+p.name)
    return b
def write(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b),'write')
        f.flush();os.fsync(f.fileno())
    need(read(p)==b,'readback')
def instant(s):
    x=dt.datetime.fromisoformat(s)
    need(x.isoformat(timespec='seconds')==s and s.endswith('+08:00'),'time')
    return int(x.timestamp())*10**9
def logs(n,request,sha,meta):
    need(type(n) is int and n>0,'number')
    d=R/'ssh142_log'/('%04d_%s'%(n,IP))
    mbytes=exact(d/'meta.json',meta)
    m=json.loads(mbytes)
    need(mbytes.replace(b'\r\n',b'\n')==json.dumps(m,indent=1).encode('ascii'),'metadata format')
    need(read(d/'request.txt') in (request,request.replace(b'\n',b'\r\n')),'request')
    out=exact(d/'stdout.txt',sha)
    need(read(d/'stderr.txt')==b'','stderr')
    need(pack(m)==pack(dict(n=n,host=IP,start=m['start'],end=m['end'],rc=0,request_sha256=H(request),
                             stdout_sha256=sha,stderr_sha256=H(b''))),'SSH result')
    need(instant(m['start'])<=instant(m['end']),'SSH chronology')
    return out,m
def verify():
    target=json.loads(exact(P/'install01/FUTURE_INVENTORY.proposal.json',PROPOSAL))
    names=json.loads(exact(P/'ORIGINS142.json','fbccba660ec7513097f100ced1a753321970d7644c31276b2dffcdee1d90fc10'))
    exact(M/'records/receive_admin142_01.txt','71c360af3af16fc82da09ae171e723d819ca55faf9b748d334e62e98d78b8c6e')
    wrapper=exact(R/'ssh142.py',SSH)
    exact(R/'known_hosts_142','c2899cd6df9496d780e8c91f740d4ee85efb7cb357d60ac305a2e39df9d7ad6e')
    hist=exact(M/'admin13_142_missing02.sh','af783e8ffe7a845c51fbb0164650510b54438e8fed7ee50e8000635308cc8d1b')
    raw,m=logs(3263,hist,HISTORY,'aeaaa7514954c6319233e83dd2aba2c03bcc03b58b65c4422fb8ec9a4ca1c0fb')
    need(('expected UNOPENED single name '+ROOT+' observed ABSENT') in raw.decode().splitlines(),'historical root')
    code=exact(B/'r2/put142.py',PROGRAM)
    lib=exact(B/'r2/render142.py',RENDER)
    archive=exact(B/'CODE29.zip',ARCHIVE)
    table=exact(B/'FILES29.tsv',MANIFEST)
    site=target['142']
    need(site['host']=='arm-a100' and site['root']==ROOT and site['sources']==target['241']['peer']['sources'],'peer')
    sources={}
    total=0
    rows={}
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        for line in table.decode('utf8').splitlines():
            h,size,name,path=line.split('\t')
            key=PurePosixPath(name)
            need(str(key)==name and '..' not in key.parts and str(key.parent) in ('code','code/wfledger') and name not in rows,'member')
            need(names[name]==dict(t5_relative=path,sha256=h) and (T/path).resolve(strict=True).is_relative_to(T),'origin')
            b=exact(T/path,h)
            need(len(b)==int(size) and z.read(name)==b,'archive')
            rows[name]=h
            total+=len(b)
            if key.suffix=='.py':sources[name[5:]]=h
        need(set(z.namelist())==set(rows)==set(names) and len(rows)==len(z.namelist())==29,'membership')
    need(len(sources)==24 and sources==site['sources'] and total==208174,'24 source')
    need(site['models']==dict(path=ROOT+'/code/models.review.json',sha256=rows['code/models.review.json']),'model references')
    print('PC',ISSUE,'desk',H(read(Path(__file__).resolve())),'archive 29 sources 24 bytes',total,
          'absent at',m['end'],'PC issue absent',not os.path.lexists(I))
    return code,archive,table,lib,wrapper
def ticket(grant):
    return dict(number=ISSUE,scope=ISSUE,program=PROGRAM,archive=ARCHIVE,
                manifest=MANIFEST,proposal=PROPOSAL,grant=pin(grant))
def approval(path,grant,proof,begin,end):
    p=Path(path).resolve(strict=True)
    need(p.parent==O and p.suffix=='.md','grant location')
    text=exact(p,grant).decode('utf8')
    lines=exact(p.with_name('CLAIMS_'+p.stem+'.txt'),proof).decode('utf8').splitlines()
    need('draft sha256 after fill: '+grant in lines and lines[-1]=='RESULT: PASS','approval receipt')
    for x in [ISSUE,ROOT,H(read(Path(__file__).resolve())),PROGRAM,RENDER,ARCHIVE,MANIFEST,PROPOSAL,SSH,HISTORY,begin,end]:
        need(x in text,'authority references')
    need(instant(begin)<instant(end),'window')
    return ticket(grant)
def render(t,kit):
    code,archive,table,lib,wrapper=kit
    need(pack(t)==pack(ticket(t['grant'])),'ticket')
    r={'__name__':'render142'}
    exec(compile(lib,'render142.py','exec'),r)
    b=r['render'](t,code,archive,table)
    w={'__name__':'ssh142','__file__':str(R/'ssh142.py')}
    exec(compile(wrapper,'ssh142.py','exec'),w)
    s=b.decode('ascii')
    need(not w['DENY'].search(s) and not w['RM'].findall(s),'wrapper')
    need(s.startswith('nvidia-smi --help >/dev/null || exit $?\n') and s.endswith('\nWF142_SOFTWARE\n'),'shell')
    need(re.findall("bytes.fromhex\\('([a-f0-9]+)'\\)",s)==[v.hex() for v in (pack(t),code,archive,table)],'embedded bytes')
    return b
def live(begin,end):
    need(instant(begin)<=time.time_ns()<instant(end),'issuance time')
def checked(b,t,begin,end,m):
    x=json.loads(b)
    need(b==pack(x)+b'\n' and type(x) is dict,'response')
    nums='dev ino uid files directories logical_bytes allocated_bytes available_before available_after started_ns completed_ns'.split()
    need(set(x)==set(nums+['ticket','reservation','host','root','status','done']),'fields')
    need(all(type(x[k]) is int and x[k]>=0 for k in nums) and min(x['ino'],x['uid'],x['allocated_bytes'])>0,'number types')
    need(pack(x['ticket'])==pack(ticket(t['grant']))==pack(t),'identity')
    need(x['host']=='arm-a100' and x['root']==ROOT and x['status']=='SOFTWARE_ONLY','stage')
    need((x['files'],x['directories'],x['logical_bytes'])==(29,4,208174) and x['allocated_bytes']%512==0,'accounting')
    need(instant(begin)<=instant(m['start'])<=instant(m['end'])<instant(end),'SSH window')
    need(instant(begin)<=x['started_ns']<=x['completed_ns']<instant(end),'station window')
    need(x['reservation']==H(pack(dict(ticket=t,started_ns=x['started_ns']))),'reservation')
    need(x['done']==H(pack({k:v for k,v in x.items() if k!='done'})),'done')
    return x
def prior(t,b):
    need(I.resolve(strict=True)==I and read(I/'ticket.json')==pack(t) and read(I/'request.sh')==b,'prepared request')
    need(not any(os.path.lexists(I/k) for k in ['accept.reserved','accepted.json']),'consumed')
def accept(t,b,begin,end,n,sha,meta):
    need(n>3264,'sequence')
    prior(t,b)
    write(I/'accept.reserved',pack(dict(n=n,stdout_sha256=pin(sha),meta_sha256=pin(meta),ticket_sha256=H(pack(t)))))
    raw,m=logs(n,b,sha,meta)
    x=checked(raw,t,begin,end,m)
    receipt=pack(dict(result=x,ssh_meta=meta,n=n,stdout_sha256=sha,request_sha256=H(b),start=m['start'],end=m['end'],exit_code=m['rc']))
    write(I/'accepted.json',receipt)
    print('software accepted',n,H(receipt),x['reservation'],x['done'],m['start'],m['end'])
def main(a):
    need(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and __debug__,'interpreter')
    kit=verify()
    if a==['verify']:return
    op,*rest=a
    need((op in ('review','prepare','check') and len(rest)==5) or (op=='accept' and len(rest)==8),'operation')
    path,grant,proof,begin,end=rest[:5]
    t=approval(path,grant,proof,begin,end)
    b=render(t,kit)
    print('ticket',H(pack(t)),'request',H(b),'bytes',len(b),'window',begin,end)
    if op=='accept':
        accept(t,b,begin,end,int(rest[5]),rest[6],rest[7])
        return
    if op=='check':
        prior(t,b)
        live(begin,end)
        return
    need(not os.path.lexists(I),'existing reservation')
    if op=='review':return
    live(begin,end)
    I.mkdir()
    write(I/'ticket.json',pack(t))
    write(I/'request.sh',b)
    prior(t,b)
    print('reserved PC once, no network action')
if __name__=='__main__':main(sys.argv[1:])
