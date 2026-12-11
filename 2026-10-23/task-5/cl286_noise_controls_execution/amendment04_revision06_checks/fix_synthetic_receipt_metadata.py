from pathlib import Path
import ast,difflib,hashlib,json,shutil
C=Path(__file__).resolve().parent;P=C.parent/'amendment04';p=P/'cl286_truth.py'
before=p.read_bytes()
assert hashlib.sha256(before).hexdigest()=='f5e29a1ae7ce974e0b83410e01cccfae64d52405ecdbfaed9f4fd2ea862a07cf'
(C/'cl286_truth.py.payload_fix_only').write_bytes(before)
newline=b'\r\n' if b'\r\n' in before else b'\n'
anchor=b"        write_json(Path(run_dir) / (role + '.draft.json'), receipt)"
addition=("        if synthetic_root is not None and role.startswith('A'):\n"
          "            receipt['product_disposition'] = 'A: synthetic scalar continuation payload and reference in the current preflight attempt'\n").encode().replace(b'\n',newline)
assert before.count(anchor)==1
after=before.replace(anchor,addition+anchor)
ast.parse(after)
def functions(data):
    lines=data.splitlines(keepends=True)
    return {n.name:b''.join(lines[n.lineno-1:n.end_lineno]) for n in ast.parse(data).body if isinstance(n,ast.FunctionDef)}
old=functions((C/'cl286_truth.py.before').read_bytes())['run_role']
new=functions(after)['run_role']
restored=new.replace(b'run_dir, synthetic_root=None):',b'run_dir):').replace(b', synthetic_root=synthetic_root)',b')').replace(addition,b'')
assert restored==old
current=functions(before)
for name,value in functions(after).items():
    assert name=='run_role' or value==current[name],name
p.write_bytes(after)
record=dict(file=str(p),function='run_role',reason='Revision 06 problem 2: synthetic A receipt must describe its actual attempt-local payload destination; non-synthetic receipt text stays unchanged.',
            before_sha256=hashlib.sha256(before).hexdigest(),after_sha256=hashlib.sha256(after).hexdigest(),
            original_function_sha256=hashlib.sha256(old).hexdigest(),restored_function_sha256=hashlib.sha256(restored).hexdigest(),
            permitted_edits=['optional synthetic_root parameter','conditional synthetic A storage description','persistence keyword argument'],
            numerical_access_close_bytes_unchanged=True,active_remote_copy_changed=False)
(C/'SYNTHETIC_METADATA_FIX.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
shutil.copyfile(C/'FUNCTION_SCOPE.json',C/'FUNCTION_SCOPE.payload_fix_only.json')
scope=json.loads((C/'FUNCTION_SCOPE.json').read_bytes())
scope['cl286_truth.py']['after']=record['after_sha256']
scope['cl286_truth.py']['functions']['run_role']['after']=hashlib.sha256(new).hexdigest()
scope['protected'].pop('run_role_only_signature_and_persistence_call_changed',None)
scope['protected'].update(run_role_only_permitted_bookkeeping_changed=True,permitted_edits=record['permitted_edits'],
                          original_function_sha256=record['original_function_sha256'],restored_function_sha256=record['restored_function_sha256'])
(C/'FUNCTION_SCOPE.json').write_text(json.dumps(scope,indent=2)+'\n',encoding='utf-8')
shutil.copyfile(C/'ALL_FUNCTION_DIGESTS.json',C/'ALL_FUNCTION_DIGESTS.payload_fix_only.json')
parts=[]
for name in ('cl286_controller.py','cl286_preflight.py','cl286_truth.py'):
    a=(C/(name+'.before')).read_bytes().decode();b=(P/name).read_bytes().decode()
    parts.extend(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=name+'.before',tofile=name+'.candidate'))
(C/'CANDIDATE.diff').write_bytes(''.join(parts).encode())
print(json.dumps(record))
