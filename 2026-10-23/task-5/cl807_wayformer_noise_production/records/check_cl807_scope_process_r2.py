"""Verify identical calculations and distinct sequential scope processes."""
import ast
from hashlib import sha256
import json
import os
from pathlib import Path
from types import SimpleNamespace
import subprocess
import sys
import tempfile

TASK=Path(__file__).resolve().parents[1]
OLD=TASK/'code/run_cl807.py'
NEW=TASK/'code/run_cl807_r2.py'

def dump(nodes):
    if isinstance(nodes,list):
        nodes=ast.Module(body=nodes,type_ignores=[])
    return ast.dump(nodes,include_attributes=False)

def methods(path):
    module=ast.parse(path.read_text(encoding='utf-8'))
    cls=next(x for x in module.body if isinstance(x,ast.ClassDef) and x.name=='Run')
    return module,{x.name:x for x in cls.body if isinstance(x,ast.FunctionDef)}

a,old=methods(OLD)
b,new=methods(NEW)
for name,method in old.items():
    if name not in ('zero_gate','access_gates') and dump(method)!=dump(new[name]):
        raise ValueError('unrelated method changed: '+name)
print('CL807_SCOPE_CHECK unchanged_methods='+str(len(old)-2))
for before,after in (('zero_gate','zero_scope'),('access_gates','access_scope')):
    method=old[before]
    loop=next(x for x in method.body if isinstance(x,ast.For))
    expected=method.body[:method.body.index(loop)]+loop.body
    if dump(expected)!=dump(new[after].body):
        raise ValueError('scope calculations changed: '+before)
    print('CL807_SCOPE_CHECK identical_scope_body '+before+' -> '+after)
tops=lambda tree:{x.name:x for x in tree.body if isinstance(x,(ast.FunctionDef,ast.ClassDef))}
left,right=tops(a),tops(b)
for name in left.keys()-{'Run','main'}:
    if dump(left[name])!=dump(right[name]):
        raise ValueError('top-level calculation changed: '+name)

with tempfile.TemporaryDirectory(prefix='scope_process_fixture_',dir=TASK/'records') as tmp:
    root=Path(tmp)
    entry=root/'child.py'
    entry.write_text("import json,os,sys\nfrom pathlib import Path\n"
        "root=Path(sys.argv[1])\nscope=sys.argv[-1]\n"
        "with (root/'events.jsonl').open('a') as f:\n"
        " f.write(json.dumps(dict(pid=os.getpid(),scope=scope,phase=sys.argv[-2]))+'\\n')\n"
        "if (root/'fail').exists():\n sys.exit(7)\n",encoding='utf-8')
    env=dict(sys=sys,Path=Path,subprocess=subprocess,__file__=str(entry))
    exec(compile(ast.Module(body=[new['scope_children']],type_ignores=[]),str(NEW),'exec'),env)
    for phase in ('zero-scope','access-scope'):
        work=root/phase
        work.mkdir()
        obj=SimpleNamespace(root=work,args=SimpleNamespace(wave_sha='fixture-wave'))
        env['scope_children'](obj,phase)
        events=[json.loads(x) for x in (work/'events.jsonl').read_text().splitlines()]
        if [x['scope'] for x in events]!=['rehearsal','production'] or len({x['pid'] for x in events})!=2 or any(x['pid']==os.getpid() for x in events):
            raise ValueError('expected distinct sequential child PIDs')
        print('CL807_SCOPE_PROCESS_PASS',json.dumps(events))
    work=root/'failure'
    work.mkdir()
    (work/'fail').touch()
    obj=SimpleNamespace(root=work,args=SimpleNamespace(wave_sha='fixture-wave'))
    try:
        env['scope_children'](obj,'zero-scope')
    except subprocess.CalledProcessError as error:
        if error.returncode!=7:
            raise
    else:
        raise ValueError('child failure did not propagate')
    if len((work/'events.jsonl').read_text().splitlines())!=1:
        raise ValueError('production ran after rehearsal child failed')
    print('CL807_SCOPE_FAILURE_PROPAGATES observed=7 expected=7 production_children=0')
print('CL807_SCOPE_REPAIR_TEST_PASS new_entry_sha256='+sha256(NEW.read_bytes()).hexdigest())
