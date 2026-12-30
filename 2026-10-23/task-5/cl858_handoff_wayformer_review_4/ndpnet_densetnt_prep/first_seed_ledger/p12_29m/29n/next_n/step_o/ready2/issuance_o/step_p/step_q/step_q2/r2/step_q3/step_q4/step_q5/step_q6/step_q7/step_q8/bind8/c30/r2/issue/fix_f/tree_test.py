from pathlib import Path,PurePosixPath as P
from hashlib import sha256
import types,json
D=Path(__file__).resolve().parent
W=D.parents[3]
T=W.parents[19]
def checked(p,pin):
    b=p.read_bytes()
    assert sha256(b).hexdigest()==pin
    return b
f='84f25da3b74fc52e36b2ac6fbb085837d5b93c677deddebfb126a9b76e1165c1'
src=checked(W/'foreground07h.py',f).decode()
original=checked(W/'foreground07.py','48b550a0d598f6cf0e2e23961c0cf6b475e2241c4e893b996926868fe610db99').decode()
assert src[src.index("_phase='decode'"):]==original[original.index("_phase='decode'"):]
p=types.ModuleType('test')
p.__file__=str(W/'pack07h.py')
exec(compile(checked(Path(p.__file__),'f0dfc0b6eac12da7b24c1780ef3435e27c438cf51f31532c5201599bfc0d1474'),p.__file__,'exec'),vars(p))
j=p.bridge()
inv=j.inventory()
bill=j.source(inv,'bill')
outer=types.ModuleType('trusted')
exec(compile(checked((T/inv['M'][0]).with_name('outer.py'),'1728793e5e766df2b39c1456cfca0354e596de6cfac8ac884e2735696f932f69'),'outer.py','exec'),vars(outer))
sw=outer.load(outer.D/'software.py',outer.SOFT)
soft,private=sw['split'](bill)
assert len(soft)==55 and len(private)==5
g=p.compose({})
assert b'if wait "$child"' in g
class NS(types.SimpleNamespace):pass
# The installation function runs against synthetic data and an in-memory filesystem only.
ns=dict(Path=P,sha256=sha256)
exec(src[src.index('INDEX='):src.index('def data')]+src[src.index('def require_index'):src.index('def write')]+src[src.index('def install07'):src.index('def run(')],ns)
base=ns['BASE']
dst=ns['WORK']/'t5'
image={k:b'x'*(4096*(3 if n<6 else 2)) for n,k in enumerate(soft)}
locks={k:p.h(k.encode()) for k in private}
args=dict(derived={},pair={},bill=bill,unit=4096,root=str(dst),approval={},trust=(),index=dict(zip(('cell','purpose','attempt','domain','sequence'),ns['INDEX'])))
for case in ('new','occupied','source','credit','slot'):
    fs={base/'t5'/k:v for k,v in image.items()}
    old=fs.copy()
    made=set()
    def put(path,raw,mode):
        assert path.is_relative_to(dst) and path not in fs and mode==0o600
        fs[path]=raw
    def copy(path,files):
        assert path==dst and files==image
        for k,v in files.items():
            put(path/k,v,0o600)
            made.update((path/k).parents)
    def read(path,pin):
        if path in old and case=='source':raise ValueError('changed')
        if path in old:assert pin==soft[str(path.relative_to(base/'t5'))]
        else:assert pin=={**soft,**locks}[str(path.relative_to(dst))]
        return fs[path]
    def confirm(path,dir):
        assert dir and (not path.is_relative_to(dst) or path in made)
    ns.update(os=NS(path=NS(lexists=lambda path:path in fs or (case=='occupied' and path==dst) or
        (case=='slot' and path==dst/next(iter(private))))),write=put)
    lib=dict(HOME=base.parent,NEW=base.name,confirm=confirm,split=sw['split'],write_new=copy)
    mock=NS(unpack=lambda k:NS(verify=lambda *a,**kw:(locks,'entry',(10035200,140))) if k=='kit' else outer.unpack(k),load=lambda *a:lib,D=P('.'),SOFT=outer.SOFT,
        overlay=lambda *a:{'t5/'+k:k.encode() for k in private})
    rows=dict(other_control=(9969664,135168+int(case=='credit'),135,11),other_private=(65536,0,5,0))
    try:
        ret=ns['install07'](NS(BASE=base,ROOT=base/'t5',readback=read),mock,rows=rows,sealed=args,
          approved_index=args['index'],approved_fields={},approved_trust=(),committed_growth=(10035200,140))
    except ValueError as exc:
        assert str(exc)=={'occupied':'target07','source':'changed','credit':'increment','slot':'occupied'}[case]
        assert len(fs)==(110 if case=='slot' else 55)
    else:assert case=='new' and ret=='entry' and len(fs)==115
    assert all(fs[k]==v for k,v in old.items())
    print(case,'expected',case=='new','observed',len(fs)==115)
