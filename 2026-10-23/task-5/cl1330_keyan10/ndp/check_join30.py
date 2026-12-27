"""PC-only join check. The live reader, runtime, data and files are never opened."""
import ast, csv, hashlib, importlib, io, sys
from pathlib import Path
from types import SimpleNamespace as NS
from statistics import mean

root = Path(__file__).resolve().parents[2]
manifest = Path(__file__).with_name('sources.sha256').read_bytes()
assert __debug__ and hashlib.sha256(manifest).hexdigest()=='ffb0bde2607a2fd738a18822cc8a5f9cf8a7e161c734a1026d43e2b7c3c80b8f'
src = {}
for line in manifest.decode().splitlines():
    pin, name = line.split('  ')
    f = root/name
    raw = f.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==pin and f.stem not in src
    src[f.stem] = f
    if f.suffix=='.py' and f.stem not in ('main','k6_second'):
        sys.path.insert(0,str(f.parent))
code = src['main'].read_text('utf8')
fn = next(n for n in ast.parse(code).body if getattr(n,'name',None)=='execute')
chain = ast.get_source_segment(code,fn)
assert chain.index('receive=runtime.paper_summary')<chain.index('runtime.reserve(')<chain.index('receive(pin,paper)')<chain.index('receive.side21=tables29.t1(products,j,1e-9)')
assert 'main' not in sys.modules
import receive30, same_pass, paper1309, tables29, run_e2e_r3 as toy

def check(n, omit=False):
    ids = toy.SEEDS[:n]
    products,j = toy.t1_inputs('NDPNet',{s:s in ids for s in toy.SEEDS})
    j.update(gates=[x['gate'] for x in products], label='synthetic', n_passing=n,
             status='joint' if n>1 else ('seed only' if n else 'archive only'), delta_mm=0.)
    j['per_seed'] = {str(s):j['per_seed'][str(s)] for s in ids}
    def cells(members):
        result = {}
        for _,key in paper1309.COLUMNS:
            if key in ('W3','C_eval_minus_C_train'):
                result[key]=None
                continue
            v = mean(toy.plain(toy.DATA[s])[key] for s in members) if key in ('W1','W2','W4') else 0.
            result[key]=dict(point=v,A95=[v,v],undefined=0,
                             state='A' if len(members)>1 and key in ('W1','W2','W4') else None)
        return result
    parts = dict(per={s:cells([s]) for s in ids},joint=cells(ids) if n>1 else None)
    def views(values):
        return {'F0-29':{k:(v if v is not None else {'status':'pending'}) for k,v in values.items()}}
    for s in ids:
        j['per_seed'][str(s)]['views']=views(parts['per'][s])
    if n>1:
        j['views']=views(parts['joint'])
    pin = hashlib.sha256(b'local fixture').hexdigest()
    sink = paper1309.PaperSummary(pin,'NDPNet')
    rt = NS(scope='T1',paper_summary=sink)
    events = []
    def primary(scope,registered,model,passing,rows):
        assert (scope,registered,model,passing)==('T1',pin,'NDPNet',ids)
        assert not events and rows is sink.rows and len(rows)==8*(n+int(n>1))
        events.append('primary')
        return True
    def supplement(text):
        assert events==['primary']
        reader=csv.DictReader(io.StringIO(text),delimiter='\t')
        rows=list(reader)
        assert len(rows)==n+int(n>1) and len(reader.fieldnames)==33
        for r in rows:
            members=ids if r['member']=='mean' else (int(r['member']),)
            for k in ('W2','D_A','T_off'):
                v=r[k+'_mm']
                if omit and k!='W2':
                    assert v==''
                else:
                    assert abs(float(v)-mean(toy.plain(toy.DATA[s])[k] for s in members))<1e-9
        events.append('supplement')
    def execute(cfg,p,r,out):
        assert r is rt and out is None and p==pin
        assert sink(p,paper1309.build(j,parts))
        if not omit:
            sink.side21=tables29.t1(products,j,1e-9)
        return j
    callback = receive30.bind(rt,pin,primary,supplement)
    main = NS(identity=lambda _:pin,execute=execute)
    assert same_pass.k31(main,paper1309,dict(model='NDPNet'),pin,rt,None,callback) is j
    assert events==['primary','supplement']
    try:
        callback('NDPNet',ids,sink.rows)
    except ValueError:
        pass
    else:
        raise AssertionError('duplicate receipt')
    print('passing',n,'primary',len(sink.rows),'side',n+int(n>1),'by 33','missing' if omit else 'same_read','duplicate denied')

for n in (0,1,2,3):
    check(n)
check(3,True)
for name,path in src.items():
    if path.suffix=='.py' and name not in ('main','k6_second'):
        assert Path(sys.modules[name].__file__).resolve()==path
print('synthetic only / no K6 or T1 invocation / source pins',len(src))
