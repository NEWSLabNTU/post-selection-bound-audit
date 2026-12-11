set -eu
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import ast, datetime, hashlib, importlib.metadata as im, json, os, runpy, socket, sys
from pathlib import Path

task = Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20')
short = task.with_name(task.name + '_short01')
a = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
stage = Path('/home/thsxw/cl131/cl196_womd_stage0')
unitraj = Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
scenarionet = Path('/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/lib/python3.9/site-packages/scenarionet')

def inspect(leaf, expected=None):
    row = {'path': str(leaf), 'expected': expected}
    if not leaf.is_file():
        return dict(row, present=False)
    if leaf.resolve(strict=True) != leaf:
        return dict(row, present=True, canonical=False)
    raw = leaf.read_bytes()
    actual = hashlib.sha256(raw).hexdigest()
    return dict(row, present=True, canonical=True, sha256=actual, bytes=len(raw),
                matches=(actual == expected if expected else None))

known = {
    'stage0': (stage/'window_candidates_stage0_v2.py','8c81801cd462d8abd225dd48d3ee1fc49b9c6ded217fa1919ee0fa87739b1fa1'),
    'compiled_proto': (stage/'compiled_proto/causal_labels_pb2.py','fd2617b038c98cc35efff070d9aaae746831758e7f92d2d58947ddc05a7ac843'),
    'scenarionet_common': (scenarionet/'common_utils.py','e5743911f4ca025e6b8c08bb900a3e5233ee0ac5fa5073c44bc457a38411d3e5'),
    'base_dataset': (unitraj/'unitraj/datasets/base_dataset.py','c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'),
    'entry': (task/'tools/formal_evo_entry.py','604a5dbc74adc67453be7521f88836491fd727a03ac2bc8bfa5718badb8aabee'),
    'short_controller': (short/'control/formal_serial_controller.py','8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006'),
    'cl308_root_record': (a/'bindings/cl893/CL308_ROOT_30.json','292c806a2f0b90e8f0f302e26eebc987ab45c0ce10aae694e21bd611637f78a8'),
}
sources = {k: inspect(*v) for k,v in known.items()}
for name, path in {
    'config_yaml': unitraj/'unitraj/configs/config.yaml',
    'autobot_yaml': unitraj/'unitraj/configs/method/autobot.yaml',
    'autobot_dataset': unitraj/'unitraj/datasets/autobot_dataset.py',
    'scenarionet_init': scenarionet/'__init__.py',
}.items():
    sources[name] = inspect(path)
stage0_unitraj_ok = None
if sources['stage0'].get('matches'):
    tree = ast.parse(known['stage0'][0].read_bytes())
    values = [ast.literal_eval(n.value.args[0]) for n in tree.body
              if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='UR' for t in n.targets)]
    stage0_unitraj_ok = values == [str(unitraj)]

layout = 'unverified'
if sources['short_controller'].get('matches'):
    controller = runpy.run_path(str(known['short_controller'][0]), run_name='cl436_layout_check')
    try:
        controller['check_layout'](task, task/'run-root')
    except (ValueError, OSError) as e:
        layout = str(e) if type(e) is ValueError else type(e).__name__
    else:
        layout = 'pass'
pins = {'formal_serial_controller.py': known['short_controller'][1],
        'a_control.py': '1ec245985b8daa5bc77c0a20211080c4cc1b27c53a8fc3077eaf0f76b8ce46f7',
        'build_a_release.py': 'ddc7f12a99eb4f1ff850fc0acbb82c736a891e70b8ec43429a6f0a21df2ef34f'}
formal_controller = {k:inspect(task/'control'/k,v) for k,v in pins.items()}
fresh = {p: not os.path.lexists(task/p) for p in (
    'run-root','control/admission.lock','control/ADMISSION.jsonl','capture/controller.out',
    'capture/controller.err','audit/reader.exit',
    *('history/'+p+'.jsonl' for p in ('20261006','20261007','20261008','joint')),
    *('capture/'+p+ext for p in ('20261006','20261007','20261008','joint') for ext in ('.out','.err')))}
expected_sets = {(s,m,k) for s in (20261006,20261007,20261008)
                 for m,count in (('N1',4),('N1b',4),('N2',2)) for k in range(count)}
cl308 = None
if sources['cl308_root_record'].get('matches'):
    r = json.loads(known['cl308_root_record'][0].read_bytes())
    fields = r['sets']
    cl308 = {'sets':len(fields), 'keys_exact':len(fields)==30 and
             {(int(x['seed']),x['method'],int(x['a'])) for x in fields}==expected_sets,
             'seed_seals':r['seed_seals']}
versions = {}
for name in ('numpy','torch','omegaconf','protobuf'):
    try:
        versions[name] = im.version(name)
    except im.PackageNotFoundError:
        versions[name] = None
print(json.dumps({'host':socket.gethostname(), 'sampled_at_taipei':
      datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds'),
      'python':sys.executable, 'python_version':sys.version.split()[0], 'versions':versions,
      'source_bytes':sources, 'stage0_unitraj_matches':stage0_unitraj_ok, 'cl308':cl308,
      'formal_layout':layout, 'formal_controller':formal_controller, 'formal_output_paths_fresh':fresh},
      sort_keys=True))
PY
