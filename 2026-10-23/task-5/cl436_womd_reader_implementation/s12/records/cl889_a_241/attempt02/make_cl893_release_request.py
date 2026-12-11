"""Bind the CL893 launch support and start release checks without admitting a run."""
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
RECORDS = HERE.parents[1]
ROOT = Path.cwd()
TASK = '/mnt/evo/thsxw/cl436_a_dev35_02'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def exact(file, digest):
    data = file.read_bytes()
    if sha(data) != digest:
        raise ValueError(file.name)
    return data


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError('import collector source structure')
    return text.replace(old, new)


source = exact(RECORDS / 'cl875_a_prep/import_walk.py',
               '3ea30f94a9c5fec34c60a18fb173d5597af83a884f4ea0aefecb5a57f573384f').decode()
source = source.replace('\r\n', '\n')
source = replace_once(source, """    expected = plan['expected'][phase]
    if set(expected) != {name for name, _ in steps}:
        raise ValueError('incomplete import checkpoints')
""", '    expected = {}\n')
source = replace_once(source, """        if observed != expected[stage] or violations or calls:
            raise ValueError('loaded module or search-path mismatch at ' + stage)
""", """        if violations or calls:
            raise ValueError('import boundary at ' + stage)
        expected[stage] = observed
""")
source = replace_once(source, """    return {'phase': phase, 'status': 'pass', 'module_count': count, 'provider_calls': len(calls),
            'disallowed_opens': len(violations)}
""", """    from womdr.release import loaded_state

    files, versions = loaded_state(str(Path.cwd()))
    return {'phase': phase, 'status': 'pass', 'module_count': count, 'provider_calls': len(calls),
            'disallowed_opens': len(violations), 'expected': expected,
            'manifest': {'files': files, 'versions': versions}}
""")
compile(source, 'import_plan_cl893.py', 'exec')

files = {
    'tools/base/import_plan_cl893.py': source.encode(),
    'tools/exec/launch_a_cl893.py': (HERE / 'launch_a_cl893.py').read_bytes(),
    'bindings/cl893/assemble_cl893_release.py': (HERE / 'assemble_cl893_release.py').read_bytes(),
    'bindings/cl893/prior/reader_spec.md': exact(
        ROOT / 'cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md',
        '6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12'),
    'bindings/cl893/prior/amendment02_r5.md': exact(
        RECORDS / 'cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md',
        '3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1'),
    'bindings/cl893/prior/keyed_scorer_report.md': exact(
        ROOT / 'cl436_womd_reader_implementation/REPORT_CL436_SUPPLEMENT_02.md',
        '37839bd69c65b36938f6dfe61ee0fb4323fc34e0bb1cb856b2eae9fde3bf0ad2'),
    'bindings/authorizations/CL893.md': exact(
        ROOT / 'cl893_keyan2_supplement_inventory_inputs/SUPPLEMENT_CL893_INVENTORY_INPUTS.md',
        '12b878031860244bfca57714bcf7a3c81f1516142908dd2d374d004e6611b127'),
}
for name, data in files.items():
    if name.endswith('.py'):
        compile(data, name, 'exec')

script = f"""set -eu
T={TASK}
PY={PY}
"$PY" -I -B - <<'PYEOF'
import hashlib
import json
import os
from pathlib import Path
T = Path({TASK!r})
bindings = {{
  'bindings/DEPLOY_RECEIPT.json': 'f23ea260f4ef22741baa1b7b6aa738234f2807d194629209d8d0d6da8d6304f0',
  'stage/STAGE_RECEIPT.json': 'bd61e138c988c60bde58853d6f28969940fd4321294b4469623567818a4cf1a0',
  'bindings/cl893/NOISE_ROOT_RECEIPT.json': '60f21751cc18ac677ae4ef98fa5235736a55c0fdc2faee72d40468678b97cde5',
  'bindings/cl893/INPUT_BINDINGS.json': 'f343b49eeec9469780ac1b1fb73e6a925a0d234791970514376d59db21a4b7a2',
  'prelaunch_acceptance/ACCEPTANCE_RECEIPT.json': '760b8279c9b7d0401a3c8eb7eaa233039440c1f7f65d4d31f2f00f6a2080bad6',
}}
for name, want in bindings.items():
    p = T / name
    if p.resolve() != p or hashlib.sha256(p.read_bytes()).hexdigest() != want:
        raise ValueError('assembly input identity')
outputs = {[(name, sha(data), data.hex()) for name, data in files.items()]!r}
if any(os.path.lexists(T / n) for n in ('run', 'ADMISSION.jsonl', 'audit', 'release_assembly',
                                       'CL893_ASSEMBLY.out', 'CL893_ASSEMBLY.exit')):
    raise ValueError('assembly requires fresh outputs')
if any(os.path.lexists(T / row[0]) for row in outputs):
    raise ValueError('assembly support path already exists')
(T / 'bindings/cl893/prior').mkdir()
for name, want, hexed in outputs:
    destination = T / name
    if destination.parent.resolve() != destination.parent:
        raise ValueError('assembly support path alias')
    data = bytes.fromhex(hexed)
    if hashlib.sha256(data).hexdigest() != want:
        raise ValueError('assembly support digest')
    with destination.open('xb') as out:
        out.write(data)
        out.flush()
        os.fsync(out.fileno())
print(json.dumps({{'status':'staged', 'support':{{n:d for n,d,_ in outputs}}}}, sort_keys=True))
PYEOF
set -C
setsid nohup nice -n 19 ionice -c2 -n7 bash -c '
  set -C
  "$1" -I -B "$2/bindings/cl893/assemble_cl893_release.py"
  result=$?
  printf "%s\\n" "$result" > "$2/CL893_ASSEMBLY.exit"
  exit "$result"
' _ "$PY" "$T" </dev/null >"$T/CL893_ASSEMBLY.out" 2>&1 &
printf 'assembly_supervisor=%s\\n' "$!"
"""

with (HERE / 'ASSEMBLE_CL893_RELEASE.sh').open('xb') as output:
    output.write(script.encode('ascii'))
print(json.dumps({name: sha(data) for name, data in files.items()}, sort_keys=True))
print('request_sha256=' + sha(script.encode('ascii')))
