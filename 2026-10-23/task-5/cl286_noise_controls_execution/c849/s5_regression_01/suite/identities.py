import hashlib,json,os,sys
from pathlib import Path
def observe_modules(root,case,fixture,code):
    modules=list(fixture) if isinstance(fixture,tuple) else [fixture,fixture.T,fixture.A,sys.modules[fixture.Roles.__module__],sys.modules['cl286_runtime']]
    rows=[]
    for module in modules:
        path=Path(module.__file__).resolve()
        expected=(code/path.name).resolve() if code is not None and module is not fixture else None
        rows.append(dict(name=module.__name__,path=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),expected_path=str(expected) if expected else None))
    record=dict(pid=os.getpid(),argv=sys.argv,executable=sys.executable,case=case,modules=rows)
    with (root/'records'/('modules_'+case+'_'+str(os.getpid())+'.jsonl')).open('a',encoding='utf8') as stream: stream.write(json.dumps(record)+'\n')
    for row in rows:
        if row['expected_path'] and row['path']!=row['expected_path']:raise RuntimeError('unexpected source path '+str(row))
