"""CL519: preserve v07; create v08 with only the approved path-restoration edits."""
from pathlib import Path
import ast,difflib,hashlib,json,time

C=Path(__file__).resolve().parent
T=C.parent
R=C/'records'
DEST=T/'amendment04_revision08_candidate'

def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def save(path,value):
    with path.open('x',encoding='utf-8') as stream:json.dump(value,stream,indent=2)
def put(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('xb') as stream:stream.write(data)

def functions(data):
    lines=data.splitlines(keepends=True);result={}
    def walk(node,prefix):
        for child in ast.iter_child_nodes(node):
            if isinstance(child,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):
                name=prefix+child.name
                if not isinstance(child,ast.ClassDef):
                    first=min([child.lineno]+[d.lineno for d in child.decorator_list])-1
                    body=b''.join(lines[first:child.end_lineno])
                    result[name]=hashlib.sha256(body).hexdigest()
                walk(child,name+'.')
            else:walk(child,prefix)
    walk(ast.parse(data),'')
    return result

if __name__=='__main__':
    first=[json.loads(line) for line in (R/'probe_before.stdout.txt').read_text(encoding='utf-8').splitlines() if line.strip()]
    assert first[-1]==dict(expected_failure_reproduced=True,all_truth_related_counts_zero=True)
    assert not DEST.exists()
    spec=json.loads((T/'amendment04_revision02_checks/SOURCE_REVIEW_CANDIDATE.json').read_bytes())
    original={name:(T/name).read_bytes() for name in spec['deployed_sources']}
    old_hashes={name:hashlib.sha256(data).hexdigest() for name,data in original.items()}
    save(R/'prepare_candidate.before.json',dict(at=time.time(),script_sha256=sha(__file__),sources=old_hashes))
    data=original['amendment04/cl286_truth.py'];nl='\r\n' if b'\r\n' in data else '\n'
    text=data.decode('utf-8')
    edits=[
        ('def cross_transaction(roles, seed, epsilon, index, directory, identity, continuing):','def cross_transaction(roles, seed, epsilon, index, directory, identity, continuing, sys_path_baseline):'),
        ('    roles.cross(seed, epsilon)\n    products = cross_output_verified(roles, seed, epsilon, base)',
         '    try:\n        roles.cross(seed, epsilon)\n    finally:\n        sys.path[:] = sys_path_baseline\n    products = cross_output_verified(roles, seed, epsilon, base)'),
        ('        roles = create_roles(cfg, binding)\n        identity = dict(freeze_sha256=auth_args[1], bindings_sha256=auth_args[3])',
         '        roles = create_roles(cfg, binding)\n        sys_path_baseline = tuple(sys.path)\n        identity = dict(freeze_sha256=auth_args[1], bindings_sha256=auth_args[3])'),
        ('                receipt, result = worker(auth_args, create_roles, role, seed, eps, run_dir)',
         '                sys.path[:] = sys_path_baseline\n                receipt, result = worker(auth_args, create_roles, role, seed, eps, run_dir)'),
        ('            products = cross_transaction(roles, seed, eps, index, run_dir, identity, continuing)',
         '            products = cross_transaction(roles, seed, eps, index, run_dir, identity, continuing, sys_path_baseline)')
    ]
    for old,new in edits:
        old=old.replace('\n',nl);new=new.replace('\n',nl)
        assert text.count(old)==1,old
        text=text.replace(old,new,1)
    modified=text.encode('utf-8')
    compile(modified,'cl286_truth.py','exec')
    before_functions=functions(data);after_functions=functions(modified)
    assert before_functions.keys()==after_functions.keys()
    changed=[name for name in before_functions if before_functions[name]!=after_functions[name]]
    assert set(changed)=={'cross_transaction','run_truth_stage','run_truth_stage.run'},changed
    members=dict(original);members['amendment04/cl286_truth.py']=modified
    fixture=(T/'amendment04/tests/fixture.py').read_bytes()
    fixture_text=fixture.decode('utf-8');fixture_nl='\r\n' if b'\r\n' in fixture else '\n'
    anchor="        p['cross_'+k] = p[k]"+fixture_nl
    assert fixture_text.count(anchor)==1
    distinct=fixture_text.replace(anchor,anchor+"    p['cross_scorer'] = os.environ['CL286_CROSS_SCORER']"+fixture_nl,1).encode('utf-8')
    compile(distinct,'fixture_distinct_scorers.py','exec')
    for name,body in members.items():put(DEST/name,body)
    for name in ('release_revision01.py','verify_release_revision01.py'):
        put(DEST/'amendment04/tests'/name,(T/'amendment04/tests'/name).read_bytes())
    for name in ('acceptance.py','test_support.py'):
        put(C/'test_sources'/name,(T/'amendment04/tests'/name).read_bytes())
    put(C/'test_sources/fixture_original.py',fixture)
    put(C/'test_sources/fixture_distinct_scorers.py',distinct)
    diff=''.join(difflib.unified_diff(data.decode('utf-8').splitlines(keepends=True),modified.decode('utf-8').splitlines(keepends=True),fromfile='revision07/amendment04/cl286_truth.py',tofile='revision08/amendment04/cl286_truth.py'))
    put(R/'CANDIDATE_REV07_REV08.diff',diff.encode('utf-8'))
    fixture_diff=''.join(difflib.unified_diff(fixture_text.splitlines(keepends=True),distinct.decode('utf-8').splitlines(keepends=True),fromfile='fixture.py (unchanged)',tofile='fixture_distinct_scorers.py'))
    put(R/'FIXTURE_DISTINCT_SCORERS.diff',fixture_diff.encode('utf-8'))
    final_hashes={name:sha(DEST/name) for name in members}
    assert {name:sha(T/name) for name in original}==old_hashes
    assert [name for name in old_hashes if old_hashes[name]!=final_hashes[name]]==['amendment04/cl286_truth.py']
    save(R/'CANDIDATE_SCOPE.json',dict(predecessor=str(T/'amendment04'),candidate=str(DEST/'amendment04'),before=old_hashes,after=final_hashes,changed_files=['amendment04/cl286_truth.py'],changed_functions=changed,function_count=len(before_functions),unchanged_function_count=len(before_functions)-len(changed),function_before=before_functions,function_after=after_functions,fixture_original_sha256=sha(C/'test_sources/fixture_original.py'),fixture_distinct_sha256=sha(C/'test_sources/fixture_distinct_scorers.py'),numeric_code_and_config_unchanged=True))
    save(R/'prepare_candidate.after.json',dict(at=time.time(),rc=0,script_sha256=sha(__file__),unchanged=sha(__file__)==json.loads((R/'prepare_candidate.before.json').read_bytes())['script_sha256'],old_sources_unchanged=True,candidate=final_hashes))
    print(json.dumps(dict(candidate=str(DEST),changed_files=['cl286_truth.py'],changed_functions=changed,truth_sha256=sha(DEST/'amendment04/cl286_truth.py'),old_sources_unchanged=True)))
