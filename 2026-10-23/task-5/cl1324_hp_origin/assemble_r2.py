"""PC-only r2. Replace the proposed observer callback with CL253's delivered
observer_hook and witness. No extra collect or changes to the approved guest.
Keep r1 and evidence. Compare directly with C27 plus two CL253 sources."""
import ast, hashlib, io, zipfile, difflib
from pathlib import Path
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
def read(n,h):
    b=Path(n).read_bytes()
    eq(n,sha(b),h)
    return b
def write(n,b):
    with (D/n).open('xb') as f:f.write(b)
    print(n,len(b),sha(b))
def replace(text,k,v):
    eq(k,text.count(k),1)
    return text.replace(k,v)
def source(raw):
    return raw.decode('utf-8-sig').replace('\r\n','\n')
old='16e7ce29b2e043b7a5e0811ce467877e9b609f3382e5eb7c1cf3d65589f373d0'
with zipfile.ZipFile(io.BytesIO(read(D/'bound24.zip',old))) as f:
    files={n:f.read(n) for n in f.namelist()}
H='cl1324_hp_combo/observer_hook.py'
W='cl1324_hp_combo/witness.py'
files[H]=read(H,'fc76559b5a150ed38fd994876a6934b03c14e372ffdd41ae95eabb5bf3e452ff')
files[W]=read(W,'0c5817b8b9a2dae0717ae8588506875e555b3256d16ebe78bad3ff5332c52339')
b=io.BytesIO()
with zipfile.ZipFile(b,'w') as f:
    for n,raw in sorted(files.items()):
        f.writestr(zipfile.ZipInfo(n),raw)
blob=b.getvalue()
eq('assets',len(files),22)
base=source(read(D/'operator24.src','1ff60e4d0882375d6203dc1e252dd3ac9895ce5785214356f1d7513a469d0639'))
base=replace(base,old,sha(blob))
base=replace(base,'== 20)','== 22)')
base=replace(base,'from functools import partial\n','')
base=replace(base,'assessment, bundle, witness):','assessment, bundle):')
base=replace(base,' and callable(witness)',' and callable(registry.capture_combo)')
base=replace(base,"v['rhp21c.txt'], witness)","v['rhp21c.txt'])")
original=source(files['server_call.py'])
eq('C27',sha(files['server_call.py']),'b3db8c799479d9800b7cdab9df2b122247ff5ec359673ddcb549fa88de1125de')
call=replace(original,'    _, _, _, after_p =',f"""    hook = bound.loaded('{H}', '{sha(files[H])}')
    witness = bound.loaded('{W}', '{sha(files[W])}')
    modules['observer'] = hook.bind(modules['observer'], pc, witness, registry.capture_combo)
    snapshot, _, _, after_p =""")
call=replace(call,'holder.activated(initial)','holder.activated(initial, snapshot)')
host=base+'\n\n'+call
def parse(s):
    tree=ast.parse(s,feature_version=(3,10))
    compile(tree,'source','exec')
    return tree
def signature(tree,name):
    node,=(n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name==name)
    return [a.arg for a in node.args.args]
tree=parse(host)
hook=source(files[H])
wit=source(files[W])
for t,k,fields in [(tree,'execute','registry record assessment bundle'),(tree,'activated','self initial snapshot'),
                   (tree,'attest','self p a origin outer'),(parse(hook),'bind','observer pc witness_module capture'),
                   (parse(hook),'origin','activation o adapter initial verified archive exchange'),
                   (parse(wit),'witness','o pc initial admission obs h_events origin outer')]:
    eq(k,signature(t,k),fields.split())
for key in ('observer.collect(o)','witness_module.witness(o,','capture(initial.run,'):
    eq(key,hook.count(key),1)
eq('witness ordering',hook.index('= activation.origin_once(')<hook.index('= witness_module.witness(')<hook.index('capture(initial.run,'),True)
for key in ['registry.commit_prefix(','registry.commit_continuation(','holder.attest(','registry.receipts(','registry.finish(']:
    eq(key,call.count(key),1)
eq('hook before P',call.index('hook.bind(')<call.index('before_p(')<call.index('registry.commit_prefix('),True)
eq('no r1 callback','def witnessed(' in host,False)
eq('host unused free witness','callable(witness)' in host,False)
diff=''
for n,s,t in [('operator24','',base),('server_call.py',original,call),(H,'',hook),(W,'',wit)]:
    diff+=''.join(difflib.unified_diff(s.splitlines(True),t.splitlines(True),'a/'+n,'b/'+n))
write('bound24_r2.zip',blob)
write('host24_r2.py',host.encode())
write('delta24_r2.patch',diff.encode())
write('records/FILES_r2.tsv',''.join(sha(b)+'\t'+k+'\n' for k,b in sorted(files.items())).encode())
