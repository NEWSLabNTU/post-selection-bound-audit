"""PC text and AST inspection. No application imports or candidate execution."""
from pathlib import Path
import ast,difflib,hashlib,json,re
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
d=Path(__file__).resolve().parent
old=Path('cl1318_hp_origin/limits18.py').read_bytes()
new=(d/'limits18.py').read_bytes()
eq('original',sha(old),'fe6b7653d22c888abcab107df12946a777c335fbfff85ebeaa35ef13d5f1862d')
eq('candidate',sha(new),'4470e6ca838727a30c94d4fd657c73060a3097c539d78491ab8156947b145d4e')
eq('review',sha(Path('cl1319_keyan10/work/rh19.txt').read_bytes()),'e571aec085645c17529d12553c37d3cde939d7d355212596eb45a53d730599ab')
before=(d.parent/'STATUS_CL1319.md').read_bytes()
after=(d.parent/'STATUS_CL1319_r2.md').read_bytes()
eq('original status',sha(before),'833b4835a27d4b79d145670337ac43f67f058114179f8a9ce264662c84400607')
eq('status inserts only',after==before.replace(b'satisfied on GPU0.',b'satisfied on GPU0 [C01][C03][C04][C08][C20].').replace(b'live buffers if coincident.',b'live buffers if coincident [C01][C03][C12][C14][C20].'),True)
def read(b):
    t=ast.parse(b)
    fn=next(x for x in t.body if isinstance(x,ast.FunctionDef) and x.name=='pre_p')
    loop,=[x for x in fn.body if isinstance(x,ast.For) and isinstance(x.target,ast.Tuple)]
    return t,fn,loop
t,fn,x=read(new)
prior,prev,y=read(old)
table=ast.literal_eval(x.iter)
expected=(('outer',10),('parent',17),('6',8),('7',10),('8',12))
eq('inherited floors',table,expected)
eq('old floors',ast.literal_eval(y.iter),(('outer',10),('parent',17),('6',7),('7',7),('8',7)))
x.iter=y.iter
eq('other AST identical',ast.dump(prior)==ast.dump(t),True)
eq('comparison',ast.dump(x.body[0]),ast.dump(ast.parse('need(assessment.fd_peak[k]>=n)').body[0]))
caller=Path('cl1318_hp_origin/review18/holder_call.py').read_bytes()
eq('existing caller',sha(caller),'a071a3736ae22aea94a78bfb9f8ca27746f2cb651910a7d37aa8a86a3e9cf32a')
call,=[n for n in ast.walk(ast.parse(caller)) if isinstance(n,ast.Call) and ast.unparse(n.func)=='limits18.pre_p']
eq('unchanged holder positions',[a.id for a in call.args],[a.arg for a in fn.args.args])
for i,k in enumerate(('6','7','8')):
    n=2+2+2*i+4
    eq('fork '+k,n,dict(table)[k])
    eq('floor and one less '+k,(n>=dict(table)[k],n-1>=dict(table)[k]),(True,False))
    eq('after callbacks or seven '+k,max(n-2,7),(7,8,10)[i])
    print('active query component planning case: six held plus stdio pipe pair, shared null and error pipe pair',6+2+1+2)
source=Path('cl1312_hp_origin/files.json').read_bytes()
eq('original manifest',sha(source),'8c465af1acc0f6eb5c144d9060c3780e5eb1f0a95dec39d1664f0f0bb4c36e3a')
manifest=json.loads(source)
guest=['cl1307_hp_fd/patches/entry.py','cl1307_hp_fd_r2/patches/hp07_fd.py','cl1307_hp_fd/patches/cl1307_keyan10/hp/workers.py','cl1312_hp_origin/changes/cl1307_keyan10/hp/controller.py','cl1312_hp_origin/changes/cl1307_hp_heldout/sources.py','cl1307_keyan10/hp/ledger.py','cl1307_keyan10/hp/dispatch.py','cl1307_keyan10/hp/receipt.py','cl1307_hp_heldout/parent_r2.py','cl1307_hp_combo/combo.py','cl1307_hp_combo/origin_r5.py','cl1306_keyan10/auto/core/resident.py','cl1306_keyan10/auto/core/interface.py']
for file in guest:
    rel=file.split('/patches/')[-1].split('/changes/')[-1]
    eq(rel,sha(Path(file).read_bytes()),manifest[rel])
checks=['cl1307_hp_site/site241.py','cl1312_hp_origin/origin_outer.py','cl1312_hp_origin/observer.py','cl1313_hp_origin/operator_inputs.py','cl1315_hp_origin/phase_handoff.py','cl1318_hp_origin/review18/holder_call.py','cl1312_keyan10/hp/pc_link_r2.py','cl1312_keyan10/hp/desktop.py','cl1312_keyan10/hp/pc_reconcile.py','cl1311_hp_origin/activation.py','cl1319_hp_origin/fd_candidate/limits18.py']
print('Targeted source inventory only. No live paths, capability or absence claim outside this set.')
for file in guest+checks:
    b=Path(file).read_bytes()
    print('source',file,sha(b))
    for i,line in enumerate(b.decode('utf-8-sig').splitlines(),1):
        if re.search('writers?_excluded|writable|readonly_exclusion|source_exclusion|through_final_close|alias_and_rename|writer_guard|F_SETLEASE|F_SETLK|flock|lockf|all_writers|os.register_at_fork|os.dup\\(|os.fork\\(',line):
            print(i,line.strip()[:150])
with (d/'fd_change.patch').open('x',encoding='utf8',newline='\n') as f:
    f.writelines(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),'a/cl1318_hp_origin/limits18.py','b/cl1319_hp_origin/fd_candidate/limits18.py'))
print('patch',sha((d/'fd_change.patch').read_bytes()))
print('Visible PC tool inputs from 4208 to this static audit. Final description and hashing excluded.')
src=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
with src.open('rb') as stream:
    for line in stream:
        if b'"ordinal":' not in line or b'custom_tool_call' not in line:continue
        z=json.loads(line)
        if z.get('ordinal',0)<4208 or z.get('type')!='response_item' or z['payload'].get('type')!='custom_tool_call':continue
        q=z['payload'].get('input','')
        print('tool',z['ordinal'],sha(q.encode()),re.findall(r'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b',q))
