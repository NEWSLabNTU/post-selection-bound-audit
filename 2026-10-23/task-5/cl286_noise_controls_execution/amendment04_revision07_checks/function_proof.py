import ast,hashlib,json,shutil
from pathlib import Path
C=Path(__file__).resolve().parent;P=C.parent/'amendment04'
def collect(data):
    lines=data.splitlines(keepends=True);out={};anonymous={}
    def walk(node,prefix=''):
        for child in ast.iter_child_nodes(node):
            if isinstance(child,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):
                name=prefix+child.name
                if not isinstance(child,ast.ClassDef):
                    start=min([child.lineno]+[d.lineno for d in child.decorator_list])
                    out[name]=b''.join(lines[start-1:child.end_lineno])
                walk(child,name+'.')
            elif isinstance(child,ast.Lambda):
                anonymous[prefix]=anonymous.get(prefix,0)+1
                name=prefix+'<lambda'+str(anonymous[prefix])+'>'
                if child.lineno==child.end_lineno:
                    body=lines[child.lineno-1][child.col_offset:child.end_col_offset]
                else:
                    body=lines[child.lineno-1][child.col_offset:]+b''.join(lines[child.lineno:child.end_lineno-1])+lines[child.end_lineno-1][:child.end_col_offset]
                out[name]=body
                walk(child,name+'.')
            else:walk(child,prefix)
    walk(ast.parse(data));return out
allowed={'cl286_controller.py':{'bounded_evidence','ShortConnections.call','main'},
         'cl286_preflight.py':{'rehearsal_worker','module_identity'},'cl286_truth.py':{'run_role','persist_role_result'},
         'cl286_runtime.py':set()}
result={}
for name,permitted in allowed.items():
    old=collect((C/(name+'.before')).read_bytes());new=collect((P/name).read_bytes())
    rows={}
    for fn in old.keys()|new.keys():
        before,after=old.get(fn,b''),new.get(fn,b'')
        assert before==after or fn in permitted,(name,fn)
        rows[fn]=dict(before=hashlib.sha256(before).hexdigest(),after=hashlib.sha256(after).hexdigest(),unchanged=before==after)
    result[name]=dict(permitted_functions=sorted(permitted),functions=rows)
out=C/'ALL_FUNCTION_DIGESTS.json'
if out.exists() and not (C/'NAMED_FUNCTION_DIGESTS.json').exists():shutil.copyfile(out,C/'NAMED_FUNCTION_DIGESTS.json')
out.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(functions=sum(len(r['functions']) for r in result.values()),lambdas=sum('<lambda' in n for r in result.values() for n in r['functions']),changed=sum(not f['unchanged'] for r in result.values() for f in r['functions'].values()),sha256=hashlib.sha256(out.read_bytes()).hexdigest())))
