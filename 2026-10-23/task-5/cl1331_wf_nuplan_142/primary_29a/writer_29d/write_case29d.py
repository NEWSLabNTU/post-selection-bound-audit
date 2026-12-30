"""New metering boundary only. No writer, lease, receipt or saved object."""
from hashlib import sha256
from pathlib import Path
from types import ModuleType, SimpleNamespace as NS
import contextlib
import inspect
import sys
import traceback

D=Path(__file__).resolve().parent
R=D/'records'
SLOTS=('primary','prior','forced','bilateral')
SIZE=(1,99,4096,4097)


def eq(label,got,want):
    print(label,'observed',got,'expected',want,flush=True)
    if got!=want:
        raise AssertionError(label)


def load(name,path,expected):
    x=sys.modules[name]=ModuleType(name)
    raw=path.read_bytes()
    eq(path.name,sha256(raw).hexdigest(),expected)
    x.__file__=str(path)
    exec(compile(raw,str(path),'exec'),x.__dict__)
    return x


def test(mode,b,port,original):
    print('BEGIN',mode)
    encoded={k:bytes([i+1])*n for i,(k,n) in enumerate(zip(SLOTS,SIZE))}
    frames={k:('a',k,'ref','digest',bytes(bytearray(data))) for k,data in encoded.items()}
    seen=[]
    sentinel,actor,guard=object(),object(),object()

    def once(k,obj):
        seen.append('encode '+k)
        return encoded[k]

    def read(bind,k):
        seen.append('lookup '+k)
        return frames[k]

    site0=NS(encode=once,guard=guard)
    reader0=NS(lookup=read,identity=actor)
    if mode=='length':
        frames['primary']=frames['primary'][:4]+(b'xx',)

    def fake(service,lib,scope,packs,day,versions,observed,site,emit,*,authority,directory,writer_id,reader):
        eq('untouched identities',(site.guard is guard,reader.identity is actor,
                                  authority is actor,writer_id is sentinel),(True,)*4)
        for k in (SLOTS[:-1] if mode=='missing' else SLOTS):
            requested='prior' if mode=='order' and k=='primary' else k
            data=site.encode(requested,sentinel)
            eq('same encoded object '+k,data is encoded[k],True)
            out=reader.lookup(actor,k)
            eq('same read tuple '+k,out is frames[k],True)
        return sentinel

    m=port.LengthMeter()
    eq('fixed byte payload',len(m._sizes),64)
    eq('original argument surface',inspect.signature(fake)==inspect.signature(original.run),True)
    try:
        reply=m.run(NS(run=fake),None,None,None,None,None,None,None,site0,None,
                    authority=actor,directory=None,writer_id=sentinel,reader=reader0)
    except port.AccountingError as e:
        eq('expected stop '+mode,str(e),{'length':'length','missing':'incomplete','order':'slot'}[mode])
        try:
            m.lengths()
        except port.AccountingError as ex:
            eq('incomplete meter',str(ex),'unavailable')
        else:
            raise AssertionError('partial length report')
        eq('callback count '+mode,len(seen),{'length':2,'order':1,'missing':6}[mode])
        return
    eq('normal complete only',(mode,reply is sentinel),('ok',True))
    eq('no other calls',seen,[a+' '+k for k in SLOTS for a in ('encode','lookup')])
    eq('eight length scalars',bytes(m._sizes),
       b''.join(n.to_bytes(8,'little')*2 for n in SIZE))
    lengths=m.lengths()
    eq('lengths',lengths,dict(zip(SLOTS,SIZE)))
    state=b.profile(b.Shape(4,191,93,240),lengths=lengths,signatures=dict(D0=3,D1=6,D2=1),ptr=8)
    for k,n in zip(SLOTS,SIZE):
        # 191 x 3 complete actions, 4 common targets, mixed mask widths.
        baseline=191*3*1490+4*480+240+4*14*4*8+64
        eq('only current pair '+k,state['stages'][k]['known']-baseline,2*n)
        eq('writer residual retained '+k,'workspace_'+k in state['stages'][k]['residual'],True)
    return lengths


def main():
    b=load('budget29d_py39',D/'budget29d_py39.py','6d1ecf5474cf1f77145e2670c9839ace08a583064b5101cf7a390f7b2ce6d4fa')
    port=load('writer29d_py39',D/'writer29d_py39.py','e6b345e1fb1efdd564a9cc0429123964cf693f930b5e9031082eae24eefbc300')
    f=load('file29',D.parent/'file29.py','a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205')
    original=load('connect29',D.parent/'connect29.py','60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623')
    lengths=test('ok',b,port,original)
    for mode in ('order','length','missing'):
        test(mode,b,port,original)
    expected={'attempt':64}
    for k,n in zip(SLOTS,SIZE):
        expected[k+'.body']=n
        expected[k+'.commit']=len(f.completion(b'f'*64,k,'e'*64,n))
    totals=b.storage(lengths,4096)
    eq('per file sizes',totals['files'],expected)
    eq('new inventory',(totals['count'],totals['logical'],totals['rounded']),
       (9,sum(expected.values()),10*4096))
    eq('undefined block size stays open',b.storage(lengths)['rounded'],None)
    try:
        b.storage(lengths,0)
    except ValueError as e:
        eq('bad allocation unit',str(e),'allocation unit')
    else:
        raise AssertionError('zero allocation unit')
    print('RESULT: PASS')


if __name__=='__main__':
    with (R/'write_case29d.txt').open('x',encoding='utf8') as out,contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
        try:
            main()
        except BaseException:
            traceback.print_exc()
            raise
