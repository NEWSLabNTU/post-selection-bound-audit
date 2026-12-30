"""Local Q4. Only a new empty ordinary directory and noninheritable metadata handles.
The original receiver is not called. No user-token, DACL, service or approved roots.
"""
from contextlib import redirect_stdout, redirect_stderr
from hashlib import sha256
from pathlib import Path
import ast
import sys
import traceback

D=Path(__file__).resolve().parent
R=D/'records'
T=D.parents[3]
TABLE='29710eb886353bd6705510c754ae5574b9a17df570892dfbc5250f0c192f3e4f'
PRIOR='fad18986d7ef97356980851d0b879dc2aa1096d0a2548ed071a584d8b654a891'
ADAPTER='a5056cdb467cb3419b58f86f7aba4bcfeab0c1b8f5e4ccb552a22e7d2cb2e8ff'


def ck(name,observed,expected):
    print(name,'observed',observed,'expected',expected,flush=True)
    if observed!=expected:
        raise AssertionError(name)


def load():
    raw=(D/'LOCK_Q4.tsv').read_bytes()
    ck('version table',sha256(raw).hexdigest(),TABLE)
    old=(D.parent/'LOCK_Q23.tsv').read_bytes()
    ck('old table',sha256(old).hexdigest(),PRIOR)
    ck('unchanged seven entries',raw.startswith(old),True)
    entries=[row.split('\t') for row in raw.decode('utf8').splitlines()[1:]]
    ck('exact names',[Path(t[1]).name for t in entries],
        ['parent28i.py','direct28_final.py','supervisor41_final.py','parent41_final.py',
         'custody28.py','handles39.py','loader_q.py','held_q4.py'])
    sources=[]
    for code,rel,pin in entries:
        data=(T/rel).read_bytes()
        ck(code+' source',sha256(data).hexdigest(),pin)
        sources.append(data)
    adapter=sources.pop()
    ck('adapter independently pinned',sha256(adapter).hexdigest(),ADAPTER)
    ck('terminal location',T/entries[-1][1],D/'held_q4.py')
    ns={'__name__':'q4_local_check','__file__':str(D/'held_q4.py')}
    exec(compile(adapter,'<PC candidate>','exec',dont_inherit=True),ns)
    ck('no real host',ns['_HOST'] is None,True)
    # This maps exactly one in-process call, without executing it.
    call,=[n for n in ast.walk(ast.parse(adapter)) if isinstance(n,ast.Call)
           and isinstance(n.func,ast.Name) and n.func.id=='original']
    fn,=[n for n in ast.parse(sources[-1]).body if isinstance(n,ast.FunctionDef)
         and n.name=='receive']
    ck('original keyword mapping',[(k.arg,k.value.id) for k in call.keywords],
       [(j.arg,j.arg) for j in fn.args.kwonlyargs])
    return ns,tuple(sources),entries


class InterruptedLoan(Exception):
    pass


def check():
    ns,sources,entries=load()
    nt=ns['_native'](sources)
    fixture=R/'empty_q4'
    fixture.mkdir()
    # FILE_READ_ATTRIBUTES only, existing empty directory, open the reparse point itself.
    h=nt.open_root(str(fixture),0x80,0,None,3,0x02200000,None)
    ck('fixture metadata handle',bool(h) and h!=nt.H(-1).value,True)
    try:
        info=nt.info(h)
        identity=(info.volume,info.id_hi,info.id_lo)
        version=entries[6][2]
        runtime='?'+('x'*63)   # deliberate non-credential
        public=('dummy','unused',0,'test',None,entries[0][2],version,runtime)
        local=('invalid','dummy','test',None,identity,'no-leaf',0,0)
        host=(public,local,runtime,h,sources)
        def use(interrupt):
            label='interrupted' if interrupt else 'normal'
            caught=False
            try:
                with ns['_linked'](host) as old:
                    origin=old.__globals__['_ORIGIN']
                    loan=origin[2][2]
                    flags=nt.U()
                    ck(label+' linked name',old.__name__,'receive')
                    ck(label+' original components',origin[0] is public and origin[1] is local
                       and origin[2][:2]==(version,runtime) and
                       all(p is q for p,q in zip(origin[3],sources[:6])),True)
                    ck(label+' separate non-inherited',
                       bool(loan!=h and nt.handle_info(loan,nt.ref(flags)) and not flags.value&1),True)
                    z=nt.info(loan)
                    ck(label+' identical directory',(z.volume,z.id_hi,z.id_lo)==identity,True)
                    if interrupt:
                        raise InterruptedLoan()
            except InterruptedLoan:
                caught=True
            # A failed CloseHandle or any post-check would have raised instead.
            ck(label+' exit after checked CloseHandle',caught,interrupt)
            ck(label+' stale origin cleared',old.__globals__['_ORIGIN'] is None,True)
            z=nt.info(h)
            ck(label+' original retained',(z.volume,z.id_hi,z.id_lo)==identity,True)

        def rejected(name,changed):
            reached=False
            try:
                with ns['_linked'](changed):
                    reached=True
            except PermissionError as problem:
                status=str(problem)
            else:
                status='accepted'
            ck(name+' pre-delivery',(status,reached),('HOLD',False))
        use(False)
        different=identity[:2]+(identity[2]^1,)
        rejected('one changed parent ID field',(public,local[:4]+(different,)+local[5:],runtime,h,sources))
        rejected('one changed loader byte',host[:-1]+(sources[:-1]+(sources[-1]+b' ',),))
        use(True)
        z=nt.info(h)
        ck('retained up to return',(z.volume,z.id_hi,z.id_lo)==identity,True)
    finally:
        ck('fixture owner close',bool(nt.close(h)),True)
    for code,rel,pin in entries:
        ck(code+' after',sha256((T/rel).read_bytes()).hexdigest(),pin)
    print('PASS 29Q4 HANDLE LOAN ONLY. EMPTY PC FIXTURE. NO RECEIVER OR AUTHORIZATION.')


if __name__=='__main__':
    with (R/'check_loan_q4.txt').open('x',encoding='utf8',newline='\n') as stream:
        with redirect_stdout(stream),redirect_stderr(stream):
            try:
                check()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
