from pathlib import Path
from datetime import datetime, timezone, timedelta
import ast
import hashlib
import json
import remote

base = Path(__file__).resolve().parent
task = Path(r'D:\Codex\r241\cl286_noise_controls_execution')
cfg = json.loads((task / 'amendment04/config.json').read_bytes())
binding = json.loads((task / 'BINDINGS_CL286_TRUTH_v3.json').read_bytes())
source_root = Path(r'D:\Codex\2026-10-23\task-5')
forward = source_root / 'cl286_noise_controls_execution/stageB/code/cl286_forward.py'
assert hashlib.sha256(forward.read_bytes()).hexdigest() == cfg['dependencies'][cfg['paths']['forward']]
amps = next(ast.literal_eval(node.value) for node in ast.parse(forward.read_text(encoding='utf-8')).body
            if isinstance(node, ast.Assign) and any(isinstance(target, ast.Name) and target.id == 'AMPS' for target in node.targets))
analysis = ast.parse((task / 'amendment04/cl286_analysis.py').read_text(encoding='utf-8'))
constants = {node.targets[0].id: ast.literal_eval(node.value) for node in analysis.body
             if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id in ('SEEDS','METHODS','EPS')}
spec = [dict(kind='cache', directory=cfg['paths']['cache'], suffix_counts={'.npz':cfg['windows'], '.json':cfg['windows']}, ancillary=['WINDOWS.jsonl'])]
for seed in constants['SEEDS']:
    spec.append(dict(kind='formal', seed=seed, directory=binding['seeds'][seed]['ledger'], suffix_counts={'.npz':cfg['windows']}, ancillary=['LEDGER.jsonl','HEADER.json']))
    for method in constants['METHODS']:
        for amplitude_index in range(len(amps[method])):
            spec.append(dict(kind='noise', seed=seed, method=method, amplitude_index=amplitude_index,
                             directory=cfg['paths']['data']+'/'+method+'/'+seed+'/'+str(amplitude_index),
                             suffix_counts={'.npz':cfg['replaceable']}, ancillary=['INDEX.jsonl']))
    for amplitude_index in range(len(constants['EPS'])):
        spec.append(dict(kind='n2', seed=seed, method='N2', amplitude_index=amplitude_index,
                         directory=cfg['paths']['data']+'/N2/'+seed+'/'+str(amplitude_index)+'/ledger',
                         suffix_counts={'.npz':cfg['windows']}, ancillary=['LEDGER.jsonl','HEADER.json']))
rosters = [(binding['seeds'][seed]['windows'], 2 if index == 0 else 1) for index, seed in enumerate(constants['SEEDS'])]
stamp = datetime.now(timezone(timedelta(hours=8))).strftime('%Y%m%dT%H%M%S')
label = 'ionice_size_inventory_' + stamp
source = (base / 'ionice_size_inventory_remote.py').read_text(encoding='utf-8')
census_dir = '/home/thsxw/cl131/cl286_rehearsal241_02/engineering_priority/' + label
raw = remote.execute(label, 'SPEC='+repr(spec)+'\nROSTERS='+repr(rosters)+'\nCENSUS_DIR='+repr(census_dir)+'\n'+source, timeout=1200)
value = json.loads(raw)
path = base / (label + '.json')
path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps(dict(evidence=str(path), shard_bytes=value['shard_bytes'], unique_input_bytes=value['unique_input_bytes'],
                     groups=len(value['groups']), errors=value['errors'], elapsed=value['finished_epoch']-value['started_epoch'])))
