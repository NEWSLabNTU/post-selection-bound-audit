"""Recompute function-level byte proof and CL510 end protection; read source only."""
from ops import *
import ast,difflib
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
                anonymous[prefix]=anonymous.get(prefix,0)+1;name=prefix+'<lambda'+str(anonymous[prefix])+'>'
                body=lines[child.lineno-1][child.col_offset:child.end_col_offset] if child.lineno==child.end_lineno else lines[child.lineno-1][child.col_offset:]+b''.join(lines[child.lineno:child.end_lineno-1])+lines[child.end_lineno-1][:child.end_col_offset]
                out[name]=body;walk(child,name+'.')
            else:walk(child,prefix)
    walk(ast.parse(data));return out
allowed={'cl286_controller.py':{'bounded_evidence','ShortConnections.call','main'},'cl286_preflight.py':{'rehearsal_worker','module_identity'},'cl286_truth.py':{'run_role','persist_role_result'},'cl286_runtime.py':set()}
result={};diff=[]
for name,permitted in allowed.items():
    old_data=(P/(name+'.before')).read_bytes();new_data=(T/'amendment04'/name).read_bytes()
    old=collect(old_data);new=collect(new_data);rows={}
    for fn in old.keys()|new.keys():
        a,b=old.get(fn,b''),new.get(fn,b'')
        assert a==b or fn in permitted,(name,fn)
        rows[fn]=dict(before=hashlib.sha256(a).hexdigest(),after=hashlib.sha256(b).hexdigest(),unchanged=a==b)
    result[name]=dict(permitted_functions=sorted(permitted),functions=rows)
    diff.extend(difflib.unified_diff(old_data.decode().splitlines(keepends=True),new_data.decode().splitlines(keepends=True),fromfile='last_reviewed/'+name,tofile='final_candidate/'+name))
assert result==json.loads((P/'ALL_FUNCTION_DIGESTS.json').read_bytes())
save(R/'FINAL_FUNCTION_DIGESTS.json',result)
with (R/'FINAL_CANDIDATE.diff').open('x',encoding='utf-8',newline='') as f:f.write(''.join(diff))
before=collect((P/'cl286_truth.py.before').read_bytes())['run_role']
after=collect((T/'amendment04/cl286_truth.py').read_bytes())['run_role']
newline=b'\r\n' if b'\r\n' in after else b'\n'
addition=("        if synthetic_root is not None and role.startswith('A'):\n"
          "            receipt['product_disposition'] = 'A: synthetic scalar continuation payload and reference in the current preflight attempt'\n").encode().replace(b'\n',newline)
restored=after.replace(b'run_dir, synthetic_root=None):',b'run_dir):').replace(b', synthetic_root=synthetic_root)',b')').replace(addition,b'')
assert restored==before
collection=json.loads((R/'COMPLETED_COLLECTION.json').read_bytes())
for name,h in collection['candidate_hashes'].items():assert sha(T/'amendment04'/name)==h,name
prior=json.loads((P/'PROTECTION_BEFORE.json').read_bytes())
assert sha(T/'amendment04/cl286_runtime.py')==prior['runtime_sha256']
assert sha(T/'amendment04/config.json')==prior['production_config_sha256']
assert (T/'amendment04/config.json').read_bytes()==(P/'config.json.before').read_bytes()
start=json.loads((R/'PROTECTION_CL511_RESUME_START.json').read_bytes());body=Path(start['path']).read_bytes()
checks=dict(old_prefix_sha=hashlib.sha256(body[:94234]).hexdigest(),suffix_contains_cl286=b'cl286' in body[94234:].lower(),resume_start_prefix_sha=hashlib.sha256(body[:start['bytes']]).hexdigest())
assert checks['old_prefix_sha']==prior['formal_log_sha256']
assert not checks['suffix_contains_cl286']
assert len(body)>=start['bytes'] and checks['resume_start_prefix_sha']==start['whole_sha256']
real_pending=sorted(p.name for p in (T/'access_log_pending').iterdir());assert not real_pending
protection=dict(at=time.time(),formal_bytes=len(body),formal_whole_sha=hashlib.sha256(body).hexdigest(),checks=checks,resume_start_bytes=start['bytes'],real_pending_names=real_pending,runtime_sha=sha(T/'amendment04/cl286_runtime.py'),production_config_sha=sha(T/'amendment04/config.json'),run_role_restored_sha256=hashlib.sha256(restored).hexdigest(),run_role_reviewed_sha256=hashlib.sha256(before).hexdigest(),function_count=sum(len(v['functions']) for v in result.values()),changed_functions=[name+':'+fn for name,value in result.items() for fn,row in value['functions'].items() if not row['unchanged']],path_bound_prior_sha=sha(P/'PATH_BOUND.json'),path_bound=json.loads((P/'PATH_BOUND.json').read_bytes()),path_proof_reused_reason='Controller file digest equals the already checked final candidate; no new path behavior changes.')
save(R/'PROTECTION_AFTER_CL510.json',protection)
ranges={}
for name in ('cl286_truth.py','cl286_runtime.py','cl286_controller.py'):
    path=T/'amendment04'/name;data=path.read_bytes();lines=data.decode('utf-8').splitlines()
    names={'exchange','preflight','run_role','child_role','run_truth_stage','reject_incomplete_open','continuation_eligible','interrupted_receipt','acquire','get','finish','close','acknowledge_snapshot','append_receipt','__exit__','main'}
    ranges[name]=dict(sha256=sha(path),functions={n.name:dict(start=n.lineno,end=n.end_lineno,lines=[str(i+1)+': '+lines[i] for i in range(n.lineno-1,n.end_lineno)]) for n in ast.walk(ast.parse(data)) if isinstance(n,ast.FunctionDef) and n.name in names})
save(R/'REAL_MODE_SOURCE_RANGES.json',ranges)
print(json.dumps(dict(function_count=protection['function_count'],changed_functions=protection['changed_functions'],formal_protection_passed=True,real_pending_empty=True,numerical_access_close_bytes_unchanged=True)))
