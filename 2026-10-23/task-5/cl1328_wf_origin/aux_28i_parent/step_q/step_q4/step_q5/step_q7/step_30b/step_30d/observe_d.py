"""30D. Only a foreground empty interval. Never calls receive or _linked."""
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
    check('isolated no-bytecode UTF8 one-script',
          (sys.flags.isolated,sys.flags.dont_write_bytecode,sys.flags.utf8_mode,len(sys.argv)),(1,1,1,1))
    w=definitions(D/'window30d.py',WIN)
    check('no live host',w._HOST is None,True)
    prior=w.birth((D.parent/'records'/'observe30b_r2.txt').read_bytes())
    print('prior record and empty birth seal checked',flush=True)
    a,nt,cu,loan=mods=w.original()
    check('work tree and path',(a.D==D.parent,loan._HOST is None),(True,True))
    session=w.Interval(mods,prior,None)
    with session.holding() as (root,identity):
        check('ordered open dispositions',tuple(t[2] for t in session.opens.policies),(3,1,1,1,1,1))
        check('exact sharing',tuple(t[1] for t in session.opens.policies),(3,3,3,3,3,0))
        check('effective participating access',tuple(bool(f[0]&32) for f in session.first[2]),(True,)*6)
        check('no delete right requested or held',
              tuple((p[0]|v[0])&0x10000 for p,v in zip(session.opens.policies,session.first[2])),(0,)*6)
        check('no reparse, same volume, same subjects, times and original IDs',
              a.proof(session.first[0],session.label,session.first[1])==prior,True)
        check('long-term path HOLD preserved',a.no_parent_signal(session.first[1]),False)
        check('no release before borrow',(session.stack.registered,session.stack.released),(7,0))
        session.verify('before-receive')
        with loan._loan(nt,root,identity) as borrowed:
            check('independent non-inheriting loan',borrowed!=root,True)
            for stage in ('loan','wait-boundary','closeout-boundary'):
                cu.bind(nt,borrowed,session.sid,identity)
                check('same-borrow-'+stage,a.observe(nt,borrowed)==session.first[0][-1],True)
                check('held-'+stage,session.verify(stage)==(root,identity),True)
                check('nothing released-'+stage,session.stack.released,0)
        check('return and all originals still held',
              session.verify('after-closed-and-returned')==(root,identity) and session.stack.released==0,True)
    tags=('bound','before-receive','loan','wait-boundary','closeout-boundary','after-closed-and-returned','before-release')
    check('checkpoints exact',tuple(row[0] for row in session.points),tags)
    for tag,items,no_delete_share,pending in session.points:
        check(tag+' directories,no-delete-share,delete-pending',(items,no_delete_share,pending),(6,6,0))
    check('release after final check',(session.stack.registered,session.stack.released,session.active),(7,7,False))
    print('PASS EMPTY INTERVAL ONLY / HOLD_PARENT / NO REQUEST OR LIVE RECEIPT',flush=True)


if __name__=='__main__':
    with (D/'records'/'observe_d.txt').open('x',encoding='utf8',newline='\n') as log:
        with redirect_stdout(log),redirect_stderr(log):
            try:
                main()
            except BaseException as exc:
                print('HOLD',type(exc).__name__,
                      [(Path(fr.filename).name,fr.lineno) for fr in traceback.extract_tb(exc.__traceback__)],flush=True)
                if type(exc).__name__ in ('Block','Stop') and exc.args and type(exc.args[0]) is str:
                    print('stage',exc.args[0],flush=True)
                sys.exit(41)
