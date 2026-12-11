"""Predeclared byte scope, including nested functions and unchanged members."""
from pathlib import Path
import ast, difflib, hashlib, json, time
C=Path(__file__).resolve().parent; R=C/'records'; B=C.parent
OLD=B/'amendment04_revision08_candidate'; NEW=B/'amendment04_revision09_candidate_r1'
def sha(b): return hashlib.sha256(b).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f: json.dump(v,f,indent=2)
tracked=[Path(__file__),C/'TEST_PLAN.json']
before={str(p):sha(p.read_bytes()) for p in tracked}
save('scope.before.json',dict(at=time.time(),scripts=before))
allowed={'cl286_roles.py':{'Roles.search'},'cl286_truth.py':{'run_role','persist_raw_gains'},'cl286_controller.py':{'receipt_text'}}
def functions(body):
    tree=ast.parse(body); lines=body.splitlines(keepends=True); result={}
    def visit(node,prefix=''):
        for item in ast.iter_child_nodes(node):
            if isinstance(item,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):
                name=prefix+item.name
                if not isinstance(item,ast.ClassDef):
                    start=min([item.lineno]+[d.lineno for d in item.decorator_list])-1
                    result[name]=sha(b''.join(lines[start:item.end_lineno]))
                visit(item,name+'.')
            else: visit(item,prefix)
    visit(tree)
    return result
rows=[]; defs=[]; diffs=[]
old={p.relative_to(OLD):p.read_bytes() for p in OLD.rglob('*') if p.is_file()}
new={p.relative_to(NEW):p.read_bytes() for p in NEW.rglob('*') if p.is_file()}
error=None
try:
    assert old.keys()==new.keys(), 'member set'
    for rel,a in old.items():
        b=new[rel]; permitted=rel.name in allowed
        rows.append(dict(path=rel.as_posix(),old=sha(a),new=sha(b),unchanged=a==b,allowed_file=permitted))
        if not permitted: assert a==b, str(rel)
        else:
            fa,fb=functions(a),functions(b)
            for name in sorted(fa.keys()|fb.keys()):
                row=dict(file=rel.as_posix(),function=name,old=fa.get(name),new=fb.get(name),allowed=name in allowed[rel.name])
                row['unchanged']=row['old']==row['new']; defs.append(row)
                if not row['allowed']: assert row['unchanged'], row
            diffs.extend(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),fromfile='rev08/'+rel.as_posix(),tofile='rev09/'+rel.as_posix()))
    a=old[Path('amendment04/cl286_controller.py')].decode().splitlines()
    b=new[Path('amendment04/cl286_controller.py')].decode().splitlines()
    changed=[i+1 for i,(x,y) in enumerate(zip(a,b)) if x!=y]
    assert len(a)==len(b) and changed==[208],changed
except BaseException as exc:
    error=repr(exc)
after={str(p):sha(p.read_bytes()) for p in tracked}
save('scope.result.json',dict(at=time.time(),files=rows,functions=defs,error=error,script_after=after,scripts_unchanged=before==after))
with (R/'candidate.diff').open('x',encoding='utf-8',newline='') as f:f.write(''.join(diffs))
print(json.dumps(dict(files=len(rows),functions=len(defs),error=error,scripts_unchanged=before==after)))
assert error is None,error
assert before==after
