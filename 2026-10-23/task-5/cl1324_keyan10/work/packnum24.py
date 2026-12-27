from c24 import *
import hashlib
root=P/'dense';out=root/'numeric'
mt=T/'cl829_mtr_formal_training_entry/exec'
o=mt/'cl1324_mt/oracle'
j=rk/'cl1257_main'
dev=rk.parent/'s12/records/cl885_candidate_and_A/candidate/dev35'
pairs={}
def put(f,y=None):
    tag=y if y else f.relative_to(T).as_posix()
    assert f.is_file() and tag not in pairs,(f,tag)
    pairs[tag]=f
for f in [root/'authority24.py',root/'runtime24.py',p21/'adapters/budget21_r2.py']:put(f,f.name)
for line in t(p19/'K6_r3.sha256').splitlines():
    old=T/line[66:]
    assert h(old)==line[:64]
    if old.parent!=p19/'k6r3':continue
    f=o/'k6r3'/old.name
    assert h(f)==('a9f957dba7358697c9b391a017ddc11d0db174e370ab5e54d67a976db588a8f7' if f.name=='orthogonal19.py' else h(old))
    put(f,'k6r3/'+f.name)
m=p18/'dense/main_candidate_CL1318.py'
for f in [j/'r9_input.py',j/'primitives.py',T/'cl1308_keyan10/k31/basis1308.py',T/'cl1308_keyan10/k31/dual1308.py',T/'cl1309_keyan10/k31/r2/paper1309.py',root/'train_refs.json',m]:
    put(f,(j/f.name).relative_to(T).as_posix())
for name in ['cl1084_g/candidate/reader_r2.py','cl1084_g/candidate/ledger.py','cl1114_h/policies/policies.py','cl1114_h/projection/projected.py']:put(rk/name)
for n in ['core.py','features_v1.py']:put(mt/'mtr_apply_20261212/r3/code/cl162'/n)
man=dev.with_suffix('.tar.sha256');put(man)
mem={l[66:]:l[:64] for l in t(man).splitlines()}
for a in ast.walk(ast.parse(t(m))):
    if isinstance(a,ast.Constant) and isinstance(a.value,str) and a.value.endswith('.py') and a.value in mem:
        assert h(dev/a.value)==mem[a.value];put(dev/a.value)
mods=set()
for f in pairs.values():
    if f.suffix!='.py':continue
    for node in ast.walk(ast.parse(t(f))):
        if isinstance(node,ast.Import):mods.update(a.name.split('.')[0] for a in node.names)
        if isinstance(node,ast.ImportFrom) and node.module:mods.add(node.module.split('.')[0])
print(len(pairs),sorted(mods-set(f.stem for f in pairs.values())-set(getattr(sys,'stdlib_module_names',()))))
for k,f in pairs.items():
    p=out/k;p.parent.mkdir(exist_ok=True,parents=True)
    if not p.exists():p.write_bytes(f.read_bytes())
    assert h(p)==h(f)
index={k:h(f) for k,f in pairs.items()}
raw=json.dumps(index,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
with (out/'FILES.json').open('xb') as file:file.write(raw)
print(h(out/'FILES.json'),h(root/'authority24.py'))
