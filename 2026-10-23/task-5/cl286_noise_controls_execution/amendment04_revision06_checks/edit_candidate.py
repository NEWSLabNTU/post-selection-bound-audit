from pathlib import Path
import ast, hashlib, json
C = Path(__file__).resolve().parent
P = C.parent / 'amendment04'
def change(name, edits):
    p = P/name
    data = p.read_bytes()
    assert data == (C/(name+'.before')).read_bytes()
    newline = b'\r\n' if b'\r\n' in data else b'\n'
    for old, new in edits:
        a, b = (s.encode().replace(b'\n', newline) for s in (old,new))
        assert data.count(a) == 1, (name, old[:100], data.count(a))
        data = data.replace(a,b)
    ast.parse(data)
    p.write_bytes(data)
change('cl286_truth.py', [
    ('def persist_role_result(directory, role, result, cfg, auth):',
     'def persist_role_result(directory, role, result, cfg, auth, synthetic_root=None):'),
    ('    root = Path(cfg[\'paths\'][\'data\']).resolve()\n    token = hashlib.sha256(document_bytes(dict(directory=str(Path(directory).resolve()), freeze=auth[1], binding=auth[3]))).hexdigest()\n    target = root / \'continuation\' / token / (role + \'.result.json\')\n    if not target.resolve().is_relative_to(root)',
     '''    root = Path(cfg['paths']['data']).resolve()
    if synthetic_root is not None:
        attempt = Path(directory)
        work = Path(cfg['launch']['work']).resolve()
        root = Path(synthetic_root)
        relative = attempt.resolve().relative_to(work / 'preflight_runs')
        if (attempt != attempt.resolve() or root != attempt or
                len(relative.parts) != 4 or relative.parts[1] != 'h_attempts' or
                relative.parts[3] != 'rehearsal' or
                any(p.is_symlink() for p in (attempt, *attempt.parents)) or
                not (attempt / 'SYNTHETIC_NOT_RESULTS.txt').is_file()):
            raise ValueError('synthetic continuation must use the current preflight attempt')
    token = hashlib.sha256(document_bytes(dict(directory=str(Path(directory).resolve()), freeze=auth[1], binding=auth[3]))).hexdigest()
    target = root / 'continuation' / token / (role + '.result.json')
    if not target.resolve().is_relative_to(root)'''),
    ('def run_role(send, auth_args, create_roles, role, seed, epsilon, run_dir):',
     'def run_role(send, auth_args, create_roles, role, seed, epsilon, run_dir, synthetic_root=None):'),
    ('persist_role_result(run_dir, role, result, cfg, auth_args)',
     'persist_role_result(run_dir, role, result, cfg, auth_args, synthetic_root=synthetic_root)'),
])
change('cl286_preflight.py', [
    ("run_role(Collect(), auth_args, make, kind, AN.SEEDS[0], None if kind == 'A1' else AN.EPS[0], directory)",
     "run_role(Collect(), auth_args, make, kind, AN.SEEDS[0], None if kind == 'A1' else AN.EPS[0], directory,\n                     synthetic_root=Path(directory))"),
])
change('cl286_controller.py', [
    ('class ShortConnections:', '''def bounded_evidence(task, run_id, stamp, preflight, reconnect):
    """Retain existing names unless their longest generated descendant exceeds 240."""
    base = task / 'preflight_runs' / run_id if preflight else task / 'truth_run_01'
    evidence = base / 'controller_sessions' / stamp if reconnect else base
    # 24 counter characters, underscore, longest known label, longest result filename.
    suffix = '/connections/' + '0' * 24 + '_nvidia-smi/connection_failure.json'
    if len(str(evidence)) + len(suffix) > 240:
        if preflight:
            base = task / 'preflight_runs' / ('r-' + hashlib.sha256(run_id.encode()).hexdigest()[:32])
        evidence = base / 'controller_sessions' / ('s-' + hashlib.sha256(stamp.encode()).hexdigest()[:32]) if reconnect else base
    if len(str(evidence)) + len(suffix) > 240:
        raise ValueError('task root leaves insufficient room for bounded controller paths')
    return evidence


class ShortConnections:'''),
    ("        folder = self.evidence / 'connections' / ('%06d_%s' % (self.counter, label))",
     """        if label not in ('nvidia-smi', 'launch', 'poll', 'reconcile', 'ack', 'fetch'):
            raise ValueError('unbounded connection label')
        number = '%06d' % self.counter
        if len(number) > 24:
            number = hashlib.sha256(number.encode()).hexdigest()[:24]
        folder = self.evidence / 'connections' / (number + '_' + label)"""),
    ("    base_evidence = task / 'preflight_runs' / run_id if a.preflight else task / 'truth_run_01'\n    evidence = base_evidence / 'controller_sessions' / stamp if reconnect_id else base_evidence",
     "    evidence = bounded_evidence(task, run_id, stamp, a.preflight, bool(reconnect_id))"),
])
def functions(data):
    lines=data.splitlines(keepends=True)
    return {n.name:b''.join(lines[n.lineno-1:n.end_lineno]) for n in ast.parse(data).body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
evidence = {}
allowed={'cl286_truth.py':{'persist_role_result','run_role'},'cl286_preflight.py':{'rehearsal_worker'},
         'cl286_controller.py':{'bounded_evidence','ShortConnections','main'}}
for name in allowed:
    before=(C/(name+'.before')).read_bytes();after=(P/name).read_bytes()
    old,new=functions(before),functions(after)
    rows={}
    for fn in old.keys()|new.keys():
        a,b=old.get(fn,b''),new.get(fn,b'')
        changed=a!=b
        assert not changed or fn in allowed[name],(name,fn)
        rows[fn]={'changed':changed,'before':hashlib.sha256(a).hexdigest(),'after':hashlib.sha256(b).hexdigest()}
    evidence[name]={'before':hashlib.sha256(before).hexdigest(),'after':hashlib.sha256(after).hexdigest(),'functions':rows}
old=functions((C/'cl286_truth.py.before').read_bytes())['run_role']
new=functions((P/'cl286_truth.py').read_bytes())['run_role']
restored=new.replace(b'run_dir, synthetic_root=None):',b'run_dir):').replace(b', synthetic_root=synthetic_root)',b')')
assert restored==old
runtime=(P/'cl286_runtime.py').read_bytes()
assert runtime==(C/'cl286_runtime.py.before').read_bytes()
evidence['protected']={'run_role_only_signature_and_persistence_call_changed':True,'original_function_sha256':hashlib.sha256(old).hexdigest(),
                       'restored_function_sha256':hashlib.sha256(restored).hexdigest(),'runtime_entire_file_unchanged':hashlib.sha256(runtime).hexdigest()}
(C/'FUNCTION_SCOPE.json').write_text(json.dumps(evidence,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k: {x:v[x] for x in ('before','after')} for k,v in evidence.items() if k!='protected'}))
