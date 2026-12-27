import ast, hashlib, json
from pathlib import Path
def get(path,h):
    data=Path(path).read_bytes()
    assert hashlib.sha256(data).hexdigest()==h
    return data.decode('utf8')
root=Path('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel')
issue=Path('cl1330_keyan10/wf/approval22/issue13_r3')
src=get(issue/'SOURCES13.tsv','cf6d847e0ac14c10b88d563ace06f4a7b73f3c3438eb4f18f0db7c070074f14a')
pins={p:h for h,role,p in (line.split('\t') for line in src.splitlines()[1:])}
roles=json.loads(get(issue/'ROLES13.json',pins[(issue/'ROLES13.json').as_posix()]))
def orig(n):
    p=root/'service241'/(n+'.py')
    h=pins[p.as_posix()]
    assert roles['evidence'][p.as_posix()]==h
    return get(p,h)
base=Path('wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split')
for n in ('split','receive','relay30','prior30','channel30','bind241_r4','phase'):
    f=n+'.py'
    p={'split':base/f,'receive':base/'pc22'/f}.get(n,root/'r2'/f)
    data=get(p,roles['selected']['241/code/'+f])
    ast.parse(data)
    if n=='channel30':
        imports=[ast.get_source_segment(data,i) for i in ast.parse(data).body if isinstance(i,ast.ImportFrom) and i.module.startswith('cryptography.')]
        assert len(imports)==5
boot=orig('bootstrap241')
dep=orig('dependencies24')
assert hashlib.sha256(dep.encode()).hexdigest() in boot
head=boot[:boot.index('def station(')]
head=head[head.index('import hashlib'):]
checks=boot.split('def station(custodian,spec):\n')[1].split('    path=')[0]
tail=boot[boot.index('    for k,module in tuple'):].split('    return obj')[0].replace('dep.SYS','SYS').replace('dep.pin','pin').replace('dep.PINS','PINS')
result='''"""241 software-only candidate. Original supervised fresh interpreter -I -B.
No application inputs, endpoint initialization, credential creation or exchange.
External parent authenticates this complete source and retains real exit.
"""
'''+head+dep+'''
def verify_only():
    need(len(sys.argv)==1)
'''+checks+'''    original=tuple(sys.path)
    bind()
    need(tuple(sys.path)==original)
'''+''.join('    '+line+'\n' for line in imports)+tail+'''
    need(not any(k in sys.modules for k in ('channel30','phase','bind241_r4')))
    return dict(status='IMPORT_ONLY',python=EXE,dependency_source=DEP,
                numpy=numpy_version(),abi=sysconfig.get_config_var('SOABI'),
                pinned_backend_files=len(PINS),path_unchanged=True)

def numpy_version():
    return sys.modules['numpy'].__version__

if __name__=='__main__':
    import json
    try:
        receipt=verify_only()
    except BaseException as err:
        print('HOLD',type(err).__name__,flush=True)
        raise SystemExit(2)
    print(json.dumps(receipt,sort_keys=True),flush=True)
'''
compile(result,'verify241.py','exec')
assert dep in result
assert not any(k in result for k in ('Offer(','.generate(', 'Station241(', 'connect(', 'sys.stdin','os.system','subprocess','sys.path.insert'))
with Path(__file__).with_name('verify241.py').open('xb') as f:f.write(result.encode())
print('STATIC ONLY: 7 selected sources, 2 evidence sources, 5 import statements; no endpoint execution')
