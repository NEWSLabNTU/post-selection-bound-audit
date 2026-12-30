"""PC-only approval binding and administrative receipt. No real issue, wrapper or call."""
from datetime import datetime, timezone, timedelta
from pathlib import Path
from hashlib import sha256
import json
import types
import traceback
import contextlib
import io

D=Path(__file__).resolve().parent
R=D/'records'
FIX=R/'synthetic_admin'
SCRIPT='001ea28bd7926d7d71919b1c10c8a92f6762df099f3e70735aa6f612f7d6a0df'
PIN='7490c6ba1b38106dd31fba80d3ae34ff82392f6ad348abcbcbd045db813fddbd'


def h(b):
    return sha256(b).hexdigest()


def eq(tag,a,b):
    print(tag,'observed',a,'expected',b,flush=True)
    if type(a)!=type(b) or a!=b:
        raise AssertionError(tag)


def stop(fn):
    try:
        fn()
    except ValueError as exc:
        return str(exc)
    except FileExistsError:
        return 'exists'
    return 'missed'


def main():
    self_h=h(Path(__file__).read_bytes())
    code=(D/'desk_software.py').read_bytes()
    eq('desk',h(code),SCRIPT)
    x=types.ModuleType('test_desk')
    x.__file__=str(D/'desk_software.py')
    exec(compile(code,'desk_software.py','exec'),vars(x))
    m=x.renderer()
    raw=m.exact(m.REQUEST,PIN)
    # Only the external approval surface is a mark-up in memory. No issuer key or actual order.
    tag='FIXTURE_ONLY.md'
    src=['# SYNTHETIC','Tier 1 - fixture','Action: run synthetic',
         'SOFTWARE_ONLY 10.4.42.241 p09_host_29n_a01',
         chr(96)*3+'claims']
    for i,(path,pin) in enumerate([(m.WRAPPER,m.SSH),(m.REQUEST,x.RAW),(x.SELF,SCRIPT),
                                    (m.BASE/'SOFTWARE56.json',m.PLAN)]):
        src.append(f'C{i+1} | sha | T5/{path.relative_to(m.T5).as_posix()} | {pin}')
    template='\n'.join(src+[(chr(96)*3)])+'\n'
    check=lambda s:x.check_scope(m,s,SCRIPT)
    eq('scope shape',check(template),None)
    for needle in ('SOFTWARE_ONLY',m.SITE,m.NAME,'Action: run'):
        eq('absent scope '+needle,stop(lambda:check(template.replace(needle,'OTHER',1))),'scope')
    for pin in (m.SSH,x.RAW,SCRIPT,m.PLAN):
        eq('unbound '+pin[:8],stop(lambda:check(template.replace(pin,'0'*64))),'approved member')
    # All prospective records and receipts point only to this newly created test fixture.
    FIX.mkdir()
    x.LOCAL=FIX
    m.DESK=FIX/'paper'
    m.LOG=FIX/'fake_log'
    m.LOG.mkdir()
    doc=m.DESK/tag
    receipt=m.DESK/'CLAIMS_FIXTURE_ONLY.txt'
    paper=template.encode()
    auth=('test only\ndraft sha256 after fill: '+h(paper)+'\nRESULT: PASS\n').encode()
    values={doc:paper,receipt:auth}
    accesses=[]
    def simulated(path,pin=None):
        accesses.append(path)
        if path in values:
            buf=values[path]
            if pin is not None and h(buf)!=pin:
                raise ValueError('fixture pin')
            return buf
        if path in (x.SELF,m.REQUEST) or path.parent==FIX:
            return m_original(path,pin)
        raise AssertionError('out of fixture')
    m_original=m.exact
    m.exact=simulated
    release=x.origin(m,tag,h(paper),h(auth))
    eq('source',release,dict(order=tag,order_sha256=h(paper),claims_sha256=h(auth)))
    eq('bad origin',stop(lambda:x.origin(m,'../'+tag,h(paper),h(auth))),'origin')
    eq('bad independent claim pin',stop(lambda:x.origin(m,tag,h(paper),'0'*64)),'fixture pin')
    values[receipt]=auth.replace(b'PASS',b'FAIL')
    eq('receipt refused',stop(lambda:x.origin(m,tag,h(paper),h(values[receipt]))),'approval receipt')
    values[receipt]=auth
    # The renderer was run exactly once in the packet branch. Bind its reviewed output.
    m.render=lambda:(raw,x.BODY)
    eq('reviewed request',h(x.candidate(m)),PIN)
    m.render=lambda:(raw[:-1],x.BODY)
    eq('different regenerated copy',stop(lambda:x.candidate(m)),'unapproved version')
    m.render=lambda:(raw,x.BODY)
    eq('no number used',x.unused(m.LOG),1)
    x.stamp=lambda:'2001-01-01T00:00:00+08:00'
    def quiet(fn,*args):
        dst=io.StringIO()
        with contextlib.redirect_stdout(dst):
            fn(*args)
        return dst.getvalue().split()
    before=quiet(x.before,m,release)
    pre=(FIX/'sentinel.json').read_bytes()
    eq('before',before,['PC_PRECHECK_ONLY','1',h(pre)])
    eq('spent',stop(lambda:x.before(m,release)),'already bound')
    eq('precheck no bad path',stop(lambda:x.receive(m,release,h(pre),2,0)),'assigned log')
    eq('no wrong read',any(p.is_relative_to(m.LOG) for p in accesses),False)
    folder=m.LOG/'0001_10.4.42.241'
    out=m.enc(dict(state='SOFTWARE_ONLY',count=56,packet_sha256=x.BODY))
    info=dict(n=1,host=m.SITE,start=x.stamp(),end='2001-01-01T00:00:01+08:00',
              rc=0,request_sha256=PIN,stdout_sha256=h(out),stderr_sha256=h(b''))
    log=raw.replace(b'\n',b'\r\n')
    def validate(*,so=out,se=b'',rc=0,logged=log,fields=None):
        meta=dict(info,stdout_sha256=h(so),stderr_sha256=h(se))
        if fields:
            meta.update(fields)
        return x.verify(m,release,pre,1,rc,raw,logged,m.enc(meta),so,se)
    eq('LF',validate(logged=raw)['request_record_sha256'],PIN)
    eq('CRLF',validate()['request_record_sha256'],h(log))
    for key,value,err in [
        ('n',2,'log origin'),('host','other','log origin'),('rc',1,'remote exit'),
        ('rc','timeout','remote exit'),('rc',False,'remote exit'),
        ('end','2000-12-31T23:59:59+08:00','order of events'),
        ('start','2000-12-31T23:59:59+08:00','order of events'),
        ('request_sha256','0'*64,'transcript'),('stderr_sha256','0'*64,'stream integrity'),
        ('stdout_sha256','0'*64,'stream integrity')]:
        eq('change '+key+' '+str(value)[:12],stop(lambda:validate(fields={key:value})),err)
    eq('wrapper exit',stop(lambda:validate(rc=1)),'local exit')
    eq('unexpected stderr',stop(lambda:validate(se=b'!')),'remote exit')
    eq('mixed line endings',stop(lambda:validate(logged=log.replace(b'\r\n',b'\n',1))),'transcript')
    for key,value in [('extra','PRIVATE'),('state','HOLD'),('count',55),('packet_sha256','0'*64)]:
        changed=m.enc(dict(json.loads(out),**{key:value}))
        eq('changed response '+key,stop(lambda:validate(so=changed)),'terminal')
    eq('second frame',stop(lambda:validate(so=out+out)),'terminal')
    seq=('request.txt','meta.json','stdout.txt','stderr.txt')
    for k,buf in zip(seq,(log,m.enc(info),out,b'')):
        values[folder/k]=buf
    after=quiet(x.receive,m,release,h(pre),1,0)
    accepted=(FIX/'accepted.json').read_bytes()
    eq('PC receipt',after,['PC_SOFTWARE_ONLY','1',h(accepted)])
    eq('only four read',tuple(p.name for p in accesses if p.is_relative_to(m.LOG)),seq)
    eq('accepted bytes',h(accepted),h(m.enc(validate())))
    eq('exclusive',stop(lambda:x.write_new(m,FIX/'accepted.json',{})),'exists')
    eq('original intact',h((FIX/'accepted.json').read_bytes()),h(accepted))
    (m.LOG/'0002_fake').mkdir()
    eq('occupied number',stop(lambda:x.unused(m.LOG)),'number occupied')
    eq('desk after',h(x.SELF.read_bytes()),SCRIPT)
    eq('self after',h(Path(__file__).read_bytes()),self_h)
    print('PASS synthetic only. Fake number and records. No real precheck, slot, acceptance or network.')


if __name__=='__main__':
    with (R/'check_admin.txt').open('x',encoding='utf-8') as out:
        with contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                raise
