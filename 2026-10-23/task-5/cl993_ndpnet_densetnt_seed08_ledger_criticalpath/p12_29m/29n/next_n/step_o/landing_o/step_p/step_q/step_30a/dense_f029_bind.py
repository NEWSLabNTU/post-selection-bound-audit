"""Offline DenseTNT F0-29 software binding. Inputs and returned overlay are bytes.
The shared job digest must come from the separately accepted numerical release.
No site contact, imports of supplied code, installation, run or admission here.
"""
from hashlib import sha256
from pathlib import PurePosixPath
import ast
import json

CATALOGUE = '083737f5c53df34dc06403efc97be9167caea2da98228ea11c593e26f9508162'
JOB = 'job29r2.py'
# Only the references to the changed child digests may change in these five.
DEPENDENTS = (
    ('link_n.py', (JOB,)),
    ('basis.json', ('link_n.py', JOB)),
    ('meter_r3.py', ('basis.json',)),
    ('batch_n.py', ('meter_r3.py',)),
    ('launch_dense.py', ('basis.json', 'meter_r3.py', 'batch_n.py')),
)


def digest(data):
    if type(data) is not bytes:
        raise TypeError('software bytes')
    return sha256(data).hexdigest()


def replace_one(data, before, after):
    if before == after or data.count(before) != 1:
        raise ValueError('nonunique dependency')
    return data.replace(before, after, 1)


def profile_call(source):
    # Compare the enclosing measured workload, including the complete draw
    # schedule, with just the callable at the profile site normalized.
    tree = ast.parse(source, feature_version=(3, 10))
    (work,) = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'workload']
    (call,) = [n.value for n in ast.walk(work) if isinstance(n, ast.Assign)
               and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name)
               and n.targets[0].id == 'profile']
    if not isinstance(call, ast.Call) or not isinstance(call.func, (ast.Name, ast.Attribute)):
        raise ValueError('profile site')
    name = ast.unparse(call.func)
    call.func = ast.Name(id='_profile', ctx=ast.Load())
    return name, ast.dump(work)


def bind(catalogue, original, common_job, expected_job_sha):
    """original maps the six exact catalogue-relative names to old file bytes.
    Return changed software by those same logical names and the revised table.
    This does not certify the kernel or package any external dependencies.
    """
    if digest(catalogue) != CATALOGUE or digest(common_job) != expected_job_sha:
        raise ValueError('release identity')
    rows = [s.split('\t') for s in catalogue.decode('ascii').splitlines()]
    names = {JOB, *(p for p, _ in DEPENDENTS)}
    selected = [(PurePosixPath(path).name, path, int(size), pin)
                for path, size, pin in rows if PurePosixPath(path).name in names]
    if len(selected) != len(names) or {r[0] for r in selected} != names:
        raise ValueError('software layout')
    paths = {k: p for k, p, _, _ in selected}
    if set(original) != set(paths.values()):
        raise ValueError('software scope')
    old = {k: original[p] for k, p, _, _ in selected}
    for k, _, size, pin in selected:
        if digest(old[k]) != pin or len(old[k]) != size:
            raise ValueError('base software')
    old_call, old_work = profile_call(old[JOB])
    new_call, new_work = profile_call(common_job)
    if old_call != 'link.paired_h.paired' or old_call == new_call or new_work != old_work:
        raise ValueError('F0-29 workload')
    overlay = {JOB: common_job}
    for name, refs in DEPENDENTS:
        data = old[name]
        for child in refs:
            data = replace_one(data, digest(old[child]).encode(), digest(overlay[child]).encode())
        overlay[name] = data
    basis = json.loads(overlay['basis.json'])
    for role, key in [('job', JOB), ('link', 'link_n.py')]:
        if basis[role] != [paths[key], digest(overlay[key])]:
            raise ValueError('role binding')
    table = catalogue
    for key, path, size, pin in selected:
        data = overlay[key]
        table = replace_one(table, f'{path}\t{size}\t{pin}'.encode('ascii'),
                            f'{path}\t{len(data)}\t{digest(data)}'.encode('ascii'))
    return {paths[k]: b for k, b in overlay.items()}, table
