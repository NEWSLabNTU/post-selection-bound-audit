"""30B hand cases only, synthetic parent identities, no account or folder operations."""
from contextlib import contextmanager,redirect_stdout,redirect_stderr
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace
import sys,traceback

D=Path(__file__).absolute().parent
OBS='ba9d523034d5f6fb806762615618b25ec91370974c0adf5d347b4fbef15544e0'


def check(key,got,wanted):
    print(key,'expected',wanted,'observed',got,flush=True)
    if type(got)!=type(wanted) or got!=wanted:
        raise AssertionError(key)


def main():
    fn=D/'observe30b_r2.py'
    raw=fn.read_bytes()
    check('script',sha256(raw).hexdigest(),OBS)
    outer=dict(__file__=str(fn),__name__='local_mock_only')
    exec(compile(raw,str(fn),'exec',dont_inherit=True),outer)
    g=outer['get'](check)
    Stop=g['Stop']
    P=g['P']
    check('parent count',len(P.parts),5)
    check('prefix',P.parent==g['T'],True)
    check('same approved origin',P.name,'cl1328_wf_origin')
    check('program location',g['D']==D,True)
    rows=tuple(((9,0,k),100+k,16,0) for k in range(1,7))
    def status(title,fn,expect):
        try:
            fn()
            got='ok'
        except Stop as e:
            got=e.args[0]
        check(title,got,expect)
    def altered(k,part,item):
        seq=[list(r) for r in rows]
        seq[k][part]=item
        return tuple(tuple(r) for r in seq)
    exact=g['validate_chain']
    status('chain',lambda:exact(rows,6),'ok')
    status('redirect',lambda:exact(altered(1,2,1040),6),'directory-or-link')
    status('inherited',lambda:exact(altered(2,3,1),6),'directory-or-link')
    status('foreign volume',lambda:exact(altered(2,0,(10,0,3)),6),'cross-volume')
    status('alias',lambda:exact(altered(4,0,rows[0][0]),6),'identity-repeat')
    status('name',lambda:g['component']('sample_A'),'ok')
    status('name jump',lambda:g['component']('sample_A/sub'),'single-name')
    risk=g['allow_risk']
    acl=(('self',risk(((0,0,0x1f01ff,'self'),),False)),)*5
    for mask,title in ((0x10000,'delete-self'),(0x40,'delete-child'),(0x40000,'owner-or-dacl')):
        check('raw '+title,risk(((0,0,mask,'other'),),False),(title,))
        check('indirect '+title,g['no_parent_signal'](acl[:-1]+(('self',(title,)),)),False)
        check('inherit-only '+title,risk(((0,8,mask,'other'),),False),())
    check('own only',g['no_parent_signal'](acl),True)
    check('new child alone',risk(((0,0,4,'other'),),False),('can-create',))
    first=g['proof'](rows,'paper',acl)
    bound=lambda rr,who:g['bind_prior'](rr,who,acl,first)
    status('same bind',lambda:bound(rows,'paper'),'ok')
    status('new leaf ID',lambda:bound(altered(5,0,(9,0,31)),'paper'),'changed-observation')
    status('new parent ID',lambda:bound(altered(3,0,(9,0,19)),'paper'),'changed-observation')
    status('new birth',lambda:bound(altered(5,1,1000),'paper'),'changed-observation')
    status('new owner',lambda:bound(rows,'paper2'),'changed-observation')
    for case in ('clean','deny-create','change-at-reopen','bad-close','weak-parent'):
        events=[]
        class NT:
            @staticmethod
            def close(h):
                events.append(('close',h))
                return not (case=='bad-close' and h==6)
            @staticmethod
            def my_user(keep):
                keep.callback(NT.close,0)
                return b'paper',1,'paper'
            @staticmethod
            def open_root(*args):
                return 1
            @staticmethod
            def H(x):
                return SimpleNamespace(value=x)
            @staticmethod
            def secure(h,sid,folder):
                return True
        class CU:
            component=staticmethod(g['component'])
            @staticmethod
            def fresh(nt,parent,sid,label,name,folder,stack):
                check('one component',name==g['leaf_for']('paper'),True)
                events.append(('new',parent))
                if case=='deny-create':
                    raise Stop('would-reuse')
                stack.callback(nt.close,6)
                return 6,rows[-1][0]
            @staticmethod
            def metadata(nt,parent,sid,name,folder,key,stack):
                events.append(('metadata',parent))
                stack.callback(nt.close,8)
                return 8
            @staticmethod
            def bind(nt,h,sid,key):
                check('same physical handle',obs(nt,h)[0],key)
        @contextmanager
        def loan(nt,h,key):
            events.append(('loan',h))
            try:
                yield 7
            finally:
                events.append(('revoke',h))
        def relative(nt,h,name,keep,*,add_child):
            check('parent component',name,P.parts[h])
            check('write metadata minimum',add_child,h==4)
            return g['remember'](keep,nt,h+1)
        def obs(nt,h):
            if h==8 and case=='change-at-reopen':
                return altered(5,1,1000)[-1]
            return rows[min(h,6)-1]
        def pa(nt,h,sid):
            if case=='weak-parent' and h==4:
                return ('self',('delete-self',))
            return acl[h-1]
        boundary=SimpleNamespace(_loan=loan)
        g.update(load=lambda out:(NT,CU,boundary),relative=relative,observe=obs,parent_acl=pa)
        details={}
        def out(k,got,expected):
            check(case+' '+k,got,expected)
        out.observe=lambda k,*v:details.update({k:v})
        want={'clean':'ok','deny-create':'would-reuse','change-at-reopen':'changed-observation',
              'bad-close':'close','weak-parent':'ok'}[case]
        status(case,lambda:g['prepare'](out),want)
        check(case+' single new',events.count(('new',5)),1)
        check(case+' close parents',events[-6:],[('close',n) for n in reversed(range(6))])
        check(case+' outcome','scope-result' in details,want=='ok')
        check(case+' risk',details['path-class'],('HOLD_PARENT' if case=='weak-parent' else 'NO_SIGNAL',))
        if want=='ok':
            check(case+' ordered boundary',events[:6],[('new',5),('loan',6),('revoke',6),
                    ('close',6),('metadata',5),('close',8)])
        if case in ('deny-create','bad-close'):
            check('no reopen',('metadata',5) in events,False)
    print('PASS SYNTHETIC ONLY. NO REAL OS OBJECTS OR BUSINESS CALLS.')


if __name__=='__main__':
    with (D/'records'/'hand30b.txt').open('x',encoding='utf-8',newline='\n') as log:
        with redirect_stdout(log),redirect_stderr(log):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
