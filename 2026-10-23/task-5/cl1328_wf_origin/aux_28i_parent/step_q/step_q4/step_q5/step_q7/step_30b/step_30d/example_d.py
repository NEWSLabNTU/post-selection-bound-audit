"""Synthetic cases for only the new 30D interval, never a real authority."""
from pathlib import Path
from hashlib import sha256
from types import SimpleNamespace
from contextlib import redirect_stdout,redirect_stderr
import sys,traceback

D=Path(__file__).absolute().parent
WIN='a77fe8d98ceaea20c263225ea8bbbc1ac6a022bd6ed1309a3aa5f7fb9e4c8ca1'


def check(tag,x,y):
    print(tag,'expected',y,'observed',x,flush=True)
    if type(y)!=type(x) or x!=y:
        raise ValueError('acceptance')


def definitions(p,pin):
    b=p.read_bytes()
    check('version-'+p.name,sha256(b).hexdigest()==pin,True)
    ns=dict(__file__=str(p),__name__='no_live_custodian')
    exec(compile(b,str(p),'exec',dont_inherit=True),ns)
    return SimpleNamespace(**ns)


def main():
    w=definitions(D/'window30d.py',WIN)
    a=definitions(D.parent/'anchor30b_r2.py',w._ANCHOR)
    check('host absent',w._HOST is None,True)
    keys=tuple(((29,0,i),700+i,16,0) for i in range(1,7))
    rules=(('self',('delete-self',)),)*5
    witness=a.proof(keys,'example',rules)
    modes=((0x1200A0,3,3,0x2200000),)+((0x1200A0,3,1,0x200021),)*4+((0x1200A4,0,1,0x200021),)
    reports=((0x1200A0,0,1),)*5+((0x1200A4,0,1),)
    def edit(row,index,value):
        return row[:index]+(value,)+row[index+1:]
    def outcome(tag,expect,call):
        try:
            call()
            got='ok'
        except (w.Block,a.Stop) as exc:
            got=exc.args[0]
        check(tag,got,expect)
    def validate(tag,expect,chain=keys,policy=modes,info=reports,who='example',acl=rules):
        outcome(tag,expect,lambda:w.enforce(a,chain,who,acl,witness,policy,info))
    validate('same ordered chain','ok')
    for i in range(6):
        mark='slot '+str(i)+' '
        validate(mark+'offers deletion sharing','share-delete',
                 policy=edit(modes,i,edit(modes[i],1,modes[i][1]|4)))
        validate(mark+'has delete access','not-held',
                 info=edit(reports,i,edit(reports[i],0,reports[i][0]|0x10000)))
        validate(mark+'no traverse','not-held',
                 info=edit(reports,i,edit(reports[i],0,reports[i][0]&~32)))
        validate(mark+'pending delete','pending-or-type',info=edit(reports,i,edit(reports[i],1,1)))
        validate(mark+'different ID','changed-observation',
                 chain=edit(keys,i,edit(keys[i],0,(29,0,81))))
        validate(mark+'changed creation','changed-observation',
                 chain=edit(keys,i,edit(keys[i],1,500)))
        validate(mark+'redirected','directory-or-link',
                 chain=edit(keys,i,edit(keys[i],2,16|1024)))
        validate(mark+'wrong open mode','open-only',
                 policy=edit(modes,i,edit(modes[i],2,2)))
    validate('missing parent','incomplete',info=reports[:-1])
    validate('changed principal','changed-observation',who='another')
    validate('different category','changed-observation',acl=edit(rules,2,('self',())))
    validate('not exclusive leaf','sharing',policy=edit(modes,5,edit(modes[5],1,1)))
    outcome('unbound evidence','source',lambda:w.birth(b'paper'))
    outcome('short source set','bundle',lambda:w.source_set(()))
    verdict=('RESTRICTED_WIRE_ONLY',('paper','paper',0,0),False)
    outcome('format only','ok',lambda:w.finished(verdict))
    outcome('bad delivery','restricted',lambda:w.finished(edit(verdict,0,'HOLD')))
    for i in (2,3):
        outcome('wrong exit field '+str(i),'wait',lambda:w.finished(
                edit(verdict,1,edit(verdict[1],i,41))))
    # No real principal, files, receiver or subprocess. Only the new bracket and
    # its stack are exercised. Simulate a single failed stage without retry.
    for fault in ('none','interrupt','at-end'):
        stream=[]
        class NT:
            @staticmethod
            def close(h):
                stream.append('closed-'+str(h))
                return True
            @staticmethod
            def my_user(keep):
                keep.callback(NT.close,0)
                return b'-',1,'example'
        interval=w.Interval((a,NT,None,None),witness,None)
        def take(k,part):
            interval.opens.handles.append(k+1)
            interval.stack.callback(NT.close,k+1)
            stream.append('opened-'+str(k+1))
        def inspect(stage):
            check('all held '+stage,(interval.active,interval.stack.registered,interval.stack.released),
                  (True,7,0))
            stream.append(stage)
            if stage=='before-release' and fault=='at-end':
                raise w.Block('final-changed')
            return 6,keys[-1][0]
        interval.opens.take=take
        interval.verify=inspect
        def section():
            with interval.holding():
                stream.append('borrow')
                try:
                    if fault=='interrupt':
                        raise w.Block('simulated-interruption')
                    stream.extend(['after-wait','after-closeout'])
                finally:
                    stream.append('return')
        outcome(fault,{'none':'ok','interrupt':'simulated-interruption','at-end':'final-changed'}[fault],section)
        expected=['opened-'+str(i) for i in range(1,7)]+['bound','borrow']
        if fault!='interrupt':
            expected.extend(['after-wait','after-closeout'])
        expected+=['return','before-release']+['closed-'+str(i) for i in range(6,-1,-1)]
        check(fault+' order',stream,expected)
        check(fault+' done',(interval.active,interval.stack.released),(False,7))
        outcome(fault+' no reuse','reused',section)
    print('PASS SYNTHETIC BOUNDARY ONLY')


if __name__=='__main__':
    with (D/'records'/'example_d.txt').open('x',encoding='utf8',newline='\n') as log:
        with redirect_stdout(log),redirect_stderr(log):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
