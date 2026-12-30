"""Read the retained administration only after one real on_shift return.
Predefined issue, request and ordinal; unrecorded fields remain unknown.
No remote operation. No collector. No observation. No printing private log bytes.
"""
from pathlib import Path
import datetime,sys,json,hashlib,re,stat,traceback
D=Path(__file__).resolve().parent
O=D.parents[2]
def sha(b):return hashlib.sha256(b).hexdigest()
def at():return datetime.datetime.now().astimezone().isoformat()
def source():
    return sha(Path(__file__).read_bytes())
def exists(path):
    try:s=path.lstat()
    except FileNotFoundError:return False
    if not stat.S_ISREG(s.st_mode) or s.st_nlink!=1:raise ValueError('not a plain file')
    return True
def main():
    if source()!=sys.argv[1] or sha((O/'custody_o.py').read_bytes())!='9ab63a5cd959a02bfe53b51bde48b7f648ac83f4e69ee9f598c37ac3da375514':
        raise ValueError('program')
    sys.path.insert(0,str(O))
    import custody_o as x
    p=x.p;j=x.j
    u=p.s.owner()
    with p.chain(u) as (base,seq):
        support=base.with_name(base.name+'_support')
        safe=support/'control_r4'
        origin=safe/'records'
        rec=origin/'resume'
        with p.held(support,u),p.held(safe,u),p.held(origin,u),p.held(rec,u):
            p.write(rec/'admission.pre',p.jsonb(dict(at=at(),before=source(),role='retained submission administrative records',
                plan='Original gate and grant, issue 2, approved request bytes, full registration, wait and signed wrapper metadata, truly recorded fields only. No second call or work access.')),u)
            items=[]
            def compare(key,seen,want):
                ok=type(seen)==type(want) and seen==want
                items.append(dict(key=key,observed=seen,expected=want,same=ok))
                return ok
            try:
                prog='4b206177e458148ada7e87f45feba541aafcfcbc7e48b1c546e1f2c2467eacab'
                grant='81bf0e9501bbdd6714e5318fac73eb287397810269828217b165e7a444407fcf'
                def get(r,n):return x.read(r,u,n)
                v=json.loads(get(safe,'verified.json'))
                cmd=get(safe,'reviewed_command.sh')
                raw=json.loads(get(rec,'driver.post'))
                seen={k:exists(base/k) for k in ('issued2.json','registration2.json','CONTROL_AND_RUN.sh','wait2.json',
                    'outer2.out','outer2.err','retained2.json','unresolved2.json')}
                tb=raw['stderr']
                error=next((w for w in ('outer-exit','inner-exit','stderr-review','registration','prepared','retained','occupied',
                   'bytes','program','request','slot-time','binding','role','term','index','sequence','number','metadata',
                   'stream-pin','stderr','clock','output','syntax','administrative','marker','unknown')
                    if tb.rstrip().endswith(': '+w)),'unclassified')
                loc=[int(n) for n in re.findall(r', line ([0-9]+), in ',tb)]
                f=compare('driver',raw['after'],prog)&compare('retained driver',sha((D/'continue_duty_q.py').read_bytes()),prog)
                f&=compare('stage',raw['stage'],'SUBMIT')&compare('grant',v['order'],grant)&compare('request',sha(cmd),v['request'])
                intent=json.loads(get(rec,'receipt.intent'))
                f&=compare('intent',intent['grant'],grant)&compare('request pin',intent['request'],v['request'])
                if seen['issued2.json']:
                    f&=compare('issued',json.loads(get(base,'issued2.json')),dict(key=j.key(2,'P12_DT_29P01','control-supervise'),
                        release=grant,request=sha(cmd),wrapper=j.BASE,timeout=172800))
                if seen['registration2.json']:f&=compare('registration',sha(get(base,'registration2.json')),v['registration'])
                if seen['CONTROL_AND_RUN.sh']:f&=compare('bytes',get(base,'CONTROL_AND_RUN.sh')==cmd,True)
                outer='U';inner='U';req=False;start='U';end='U';msg='U';stream=False
                if seen['wait2.json']:
                    rc=json.loads(get(base,'wait2.json'))['outer']
                    if type(rc) is int:outer=str(rc)
                place=base/'ssh_log'/j.serial(2)
                if place.exists():
                    with x.inherited(place,u,True):
                        def group(n):
                            with x.inherited(place/n,u,False):return (place/n).read_bytes()
                        if exists(place/'request.txt'):
                            req=compare('local wrapper intake',group('request.txt')==j.win(cmd),True)
                            f&=req
                        if exists(place/'meta.json'):
                            m=json.loads(group('meta.json'))
                            f&=compare('ordinal',m.get('n'),2)&compare('host',m.get('host'),j.HOST)&compare('original',m.get('request_sha256'),v['request'])
                            if type(m['rc']) is int:inner=str(m['rc'])
                            start,end=[datetime.datetime.fromisoformat(m[k]).astimezone().strftime('%H%M%S') for k in ('start','end')]
                            if all(exists(place/n) for n in ('stdout.txt','stderr.txt')):
                                so=group('stdout.txt');se=group('stderr.txt')
                                stream=compare('out',sha(so),m['stdout_sha256'])&compare('err',sha(se),m['stderr_sha256'])
                                f&=stream
                                msg='empty' if not se else 'nonempty'
                bits=''.join('1' if k else '0' for k in seen.values())
                p.write(rec/'admission.post',p.jsonb(dict(at=at(),driver_return=raw['at'],before_submission=intent['at'],
                   status=seen,checks=items,outer=outer,inner=inner,error=error,lines=loc,request=req,start=start,end=end,
                   stderr=msg,streams=stream,after=source())),u)
                print('ADMIN',bits,'MATCH' if f else 'CONFLICT',int(req),outer,inner,start,end,error,msg,int(stream),
                      datetime.datetime.fromisoformat(raw['at']).strftime('%H%M%S'))
            except BaseException:
                p.write(rec/'admission.post',p.jsonb(dict(at=at(),checks=items,error=traceback.format_exc(),after=source())),u)
                raise
if __name__=='__main__':
    try:main()
    except BaseException as e:print('STOP',type(e).__name__,traceback.extract_tb(e.__traceback__)[-1].lineno);sys.exit(1)