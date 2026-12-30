"""Pre-dispatch and same-issue receipt checks only. Never sends a command."""
from pathlib import Path
import ast,datetime,hashlib,json,re,sys
D=Path(__file__).resolve().parent
T=Path.cwd()
A=T/'cl_mainline_coord_resume_20261226/takeover'
B=T/'cl131_post_seed2_tools/phase_b/ssh_log'
ORDER='b26f6ee319734dfcc19023b23a02346df6cd9422f547c8ebbc5e8f7ed46f9330'
REC='2dcb5cfc4abc9abcac2c90d57aa796d7bab0470f76c0f533310b776502d6afea'
HOST='10.4.42.241'
def sha(data):return hashlib.sha256(data).hexdigest()
def ck(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(k)
def check_frame(meta,q,out,err,n,req,ref):
    if not (q==req.replace(b'\n',b'\r\n') and meta['request_sha256']==sha(req)):return 'request'
    if not (meta['n']==n and meta['host']==HOST and type(meta['rc']) is int and meta['rc']==0 and
            not err and meta['stdout_sha256']==sha(out) and meta['stderr_sha256']==sha(err) and
            datetime.datetime.fromisoformat(meta['end'])>=datetime.datetime.fromisoformat(meta['start'])):return 'streams'
    lines=out.decode('ascii').splitlines()
    if not (len(lines)>1 and all(re.fullmatch(r'\d+, [^,]+, \d+, \d+',g) for g in lines[:-1])):return 'overview'
    d=json.loads(lines[-1])
    if set(d)!=set(ref)|{'uid','free_bytes','free_inodes','home_dev','home_ino'}:return 'keys'
    if not all(type(d[k]) is int and d[k]>=0 for k in ('uid','free_bytes','free_inodes','home_dev','home_ino')):return 'attributes'
    for k,v in ref.items():
        if type(d[k])!=type(v) or d[k]!=v:return k
    return 'OK'
def main(phase,own,pin):
    script=Path(__file__)
    p=D/'PLAN_ENV.tsv'
    ck('script',sha(script.read_bytes()),own)
    ck('plan',sha(p.read_bytes()),pin)
    r=(A/'CLAIMS_CG_DEV_ENV_ONCE_29O_r4.txt').read_bytes()
    ck('r4 claims',sha(r),REC)
    lines=r.decode('utf-8-sig').splitlines()
    ck('r4 binding',[lines[1],lines[-2],lines[-1]],['draft sha256 after fill: '+ORDER,'flags: 0','RESULT: PASS'])
    b=(A/'CG_DEV_ENV_ONCE_29O_r4.md').read_bytes()
    ck('r4',sha(b),ORDER)
    decl=b.decode('utf8').split('xxxclaims'.replace('xxx',chr(96)*3))[1].split(chr(96)*3)[0].strip().splitlines()
    ck('rows',len(decl),29)
    m={}
    for line in decl:
        i,kind,*args=line.split(' | ')
        row=next(z for z in lines if z.startswith(i+' '))
        if kind=='plan':
            ck(i,row,i+' PLAN '+args[0])
            continue
        rel,h=args
        ck(i+' receipt',row.endswith(' expected '+h+' | observed '+h+' | MATCH'),True)
        if i in ('C4201','C6619','C6621','C6622','C6623','C6609'):
            print(i,'adjacent r4 only, no unrelated log, parallel job or obsolete draft reopened')
            continue
        if phase=='pre' or i in ('C3895','C6474','C6573','C6618'):
            m[i]=(T/rel[3:]).read_bytes()
            ck(i+' '+kind,sha(m[i]),h)
    req=m['C6474']
    ck('length',len(req),1829)
    ck('line ends',b'\r' not in req,True)
    ck('device first',req.splitlines()[2].startswith(b'nvidia-smi --query-gpu='),True)
    ck('original package baseline paired',sha(m['C6573']).encode() in m['C6618'] and
       m['C6618'].decode('utf-8-sig').splitlines()[0]=='exit=0',True)
    get=lambda tag:next(x.split('observed ')[1].split()[0] for x in m['C6573'].decode('utf-8-sig').splitlines() if x.startswith(tag))
    ref=dict(absent=True,host='newslab-server-241',status='OBSERVE_ONLY',packages=int(get('packages observed')),
             python_sha256=get('exe hash '),version_sha256=get('version_sha256 '),catalog_sha256=get('catalog_sha256 '))
    ck('env package reference',ref['packages'],166)
    ck('catalog LF differs',ref['catalog_sha256']!=get('no_lf_sha256 '),True)
    if phase=='pre':
        # Inspect the original wrapper constants, do not import or trigger it.
        regex={node.targets[0].id:node.value.args[0].value for node in ast.parse(m['C3895']).body
               if isinstance(node,ast.Assign) and getattr(node.targets[0],'id','') in ('RM','DENY')}
        ck('deny and rm',[(k,re.search(regex[k],req.decode()) is None) for k in ('DENY','RM')],
                         [('DENY',True),('RM',True)])
        ck('program review',b'station script length observed 1829 expected 1829' in m['C6611'],True)
        ck('synthetic gate',m['C6557'].decode('utf-8-sig').splitlines()[0],'exit=0')
        n=1+sum(x.is_dir() for x in B.iterdir())
        ck('number after exclusive handover',n,12849)
        ck('unused log slot',(B/(str(n)+'_'+HOST)).exists(),False)
        q=req.replace(b'\n',b'\r\n')
        d=dict(ref,uid=111,free_bytes=888,free_inodes=444,home_dev=1,home_ino=2)
        def test(tag,want,*,body=d,rc=0,record=q,err=b''):
            out=b'0, fictional GPU, 1024, 600\n'+json.dumps(body).encode()+b'\n'
            at='2000-01-01T00:00:00+08:00'
            meta=dict(host=HOST,n=n,rc=rc,request_sha256=sha(req),stdout_sha256=sha(out),
                      stderr_sha256=sha(err),start=at,end=at)
            ck('mock '+tag,check_frame(meta,record,out,err,n,req,ref),want)
        test('match','OK')
        test('request','request',record=q+b'x')
        test('rc','streams',rc=1)
        test('stderr','streams',err=b'x')
        for k,v in (('status','OTHER'),('absent',False),('packages',165),('python_sha256','1'*64),
                    ('version_sha256','2'*64),('catalog_sha256',get('no_lf_sha256 '))):
            test(k,k,body=dict(d,**{k:v}))
    else:
        n=int(phase)
        ck('assigned number',n,12849)
        root=B/(str(n)+'_'+HOST)
        meta,q,out,err=[(root/f).read_bytes() for f in ('meta.json','request.txt','stdout.txt','stderr.txt')]
        for k,x in (('meta',meta),('local request',q),('stdout',out),('stderr',err)):print(k,sha(x),len(x))
        frame=json.loads(meta)
        print('meta',frame)
        ck('actual receipt',check_frame(frame,q,out,err,n,req,ref),'OK')
        d=json.loads(out.splitlines()[-1])
        for k,v in ref.items():ck(k,d[k],v)
    ck('script.after',sha(script.read_bytes()),own)
    ck('plan.after',sha(p.read_bytes()),pin)
    print('PASS',phase)
if __name__=='__main__':main(*sys.argv[1:])
