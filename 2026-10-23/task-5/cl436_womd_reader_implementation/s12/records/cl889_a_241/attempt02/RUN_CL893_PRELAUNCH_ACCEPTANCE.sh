set -eu
set -C
t=/mnt/evo/thsxw/cl436_a_dev35_02
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
mkdir -- "$t/prelaunch_acceptance"
cat > "$t/prelaunch_acceptance/run.py" <<'PYEOF'
from pathlib import Path
import json
import os
import sys

T = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
sys.path.insert(0, str(T / 'tools/exec'))
from a_exec_common import BASE, PKG, TOOLS, bound, command, deployed, environment, invoke, put, read, ref, require, verify_tools
from cl888_rehearsal_capacity import RAM_FLOOR, site_observation
audit = T / 'prelaunch_acceptance'
d = read(bound({'path': str(T / 'bindings/DEPLOY_RECEIPT.json'),
                'sha256': 'f23ea260f4ef22741baa1b7b6aa738234f2807d194629209d8d0d6da8d6304f0'}))
noise_root = bound({'path': str(T / 'bindings/cl893/NOISE_ROOT_RECEIPT.json'),
                    'sha256': '60f21751cc18ac677ae4ef98fa5235736a55c0fdc2faee72d40468678b97cde5'})
require(read(noise_root)['status'] == 'pass', 'cl893_noise_root')
verify_tools(bound(d['tools_manifest']))
require(not any(os.path.lexists(T / p) for p in ('ADMISSION.jsonl', 'run', 'accept', 'audit')),
        'fresh_acceptance_scope')
for package, tar_pin, members_pin in (
    (BASE, 'b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815',
     '57a9908d588a1d3e2a92eb1c3a52951a9460b8f898f399f8a26be98019ae4ea3'),
    (PKG, 'c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b',
     '09dfa22b1b0ca5369482bf7ed26f9f335382f9b6b90fb5f07fa2eaa60cb9ddf5'),
):
    name = package.name + '.tar'
    bound({'path': str(T / 'archives' / name), 'sha256': tar_pin})
    deployed(package, bound({'path': str(T / 'archives' / (name + '.sha256')), 'sha256': members_pin}), tar_pin, name)

site = {'host': 'newslab-server-241', 'budget': {'ram_bytes': RAM_FLOOR, 'disk_bytes': 8500000000},
        'pending_stage_bytes': 0}
def capacity(name):
    rec = site_observation(site)
    put(audit / (name + '_capacity.json'), rec)
    require(rec['status'] == 'pass', 'acceptance_capacity')
env = environment(bound(d['environment']))
case = {'path': str(TOOLS / 'exec/cases_r5.json'),
        'sha256': '2db60e1314838171d5f48a9248a8ac60b7254a096cc4ee7d6cbaa5e18c2acdc6'}
bound(case)
accept = T / 'accept'
try:
    capacity('case')
    accept.mkdir()
    oracle = invoke(command('exec/check_r5_cases.py', case['path'], case['sha256'], accept / 'cases'),
                    PKG, env, audit / 'cases.out')
    require(oracle['cases'] == case, 'case_reference')
    capacity('comparator')
    search = [Path(p) for p in env['PYTHONPATH'].split(os.pathsep)]
    cmp_env = dict(env, PYTHONPATH=os.pathsep.join(
        str(BASE / p.relative_to(PKG)) if p == PKG or PKG in p.parents else str(p) for p in search))
    cmp = invoke(command('exec/dev34_comparator_cl888.py', case['path'], case['sha256'],
                         d['environment']['path'], d['environment']['sha256'], accept / 'compare'),
                 BASE, cmp_env, audit / 'compare.out')
    require(bound(cmp['receipt']) == accept / 'compare/COMPARE_RECEIPT.json', 'comparator_receipt')
    put(audit / 'ACCEPTANCE_RECEIPT.json', {'status':'pass', 'tools_manifest':d['tools_manifest'],
        'environment':d['environment'], 'cases':case, 'case_capture':ref(audit / 'cases.out'),
        'comparator_capture':ref(audit / 'compare.out'), 'compare_receipt':cmp['receipt']})
    print(json.dumps({'status':'pass', 'case_groups':oracle['groups']}, sort_keys=True), flush=True)
except Exception as exc:
    cause = exc.args[0] if isinstance(exc, ValueError) and exc.args and str(exc.args[0]).isidentifier() else type(exc).__name__
    print(json.dumps({'status':'held', 'category': cause}, sort_keys=True), flush=True)
    raise SystemExit(1)
PYEOF
setsid nohup nice -n 19 ionice -c2 -n7 bash -c '
  "$1" -I -B "$2/prelaunch_acceptance/run.py"
  result=$?
  printf "%s\n" "$result" > "$2/prelaunch_acceptance/runner.exit"
  exit "$result"
' _ "$py" "$t" < /dev/null > "$t/prelaunch_acceptance/runner.out" 2>&1 &
printf 'acceptance_pid=%s\n' "$!"
