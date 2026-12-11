"""Bind the archive references and pack the already delivered implementation."""
import ast
import hashlib
import json
from pathlib import Path
import tarfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PORT = HERE.parent
BASE = '/home/thsxw/cl131/'
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

files = {
    BASE+'cl169_posthoc_s3/store/store_s2.npz': 'b229a8cd8ad3cf33bc39eef3a9ed88bee753c98b1adb090323409de367822a65',
    BASE+'formal_s20261007/ledger/HEADER.json': '26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e',
    BASE+'formal_s20261007/cache_v2/HEADER.json': 'b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002',
    BASE+'cl151_scoring/out/actions.csv': 'c7aebaa936e33dbaf972a3464220352baceb02d7ecba6b30000a2729304c67be',
    BASE+'cl151_scoring/out/windows.csv': '01cc14acddc494b29b006857d6d8549e2058cbd2f60698bd09f44dd30133bcfe',
    BASE+'cl151_scoring/out/SUMMARY.json': '2b388be6e84d961c38f7e260d25c67c8d362ccb0141ccb1a2206f3132b9130f2',
    BASE+'cl152_desc/inputs/development_v2_full_recordings.csv': '8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df',
    BASE+'cl152_desc/inputs/a3_783.csv': 'b40aafc4dd72ec5abfb251dd8af8aeb876dc87c73397596c396a940b2691070d',
}
locations = {
    '152': ('cl152_seed2_oracle_descriptives', 'cl152_desc', 'cl152_desc.py'),
    '155': ('cl155_seed2_posthoc_analyses', 'cl155_posthoc', 'cl155_posthoc.py'),
    '158': ('cl158_seed2_posthoc_round2', 'cl158_posthoc2', 'cl158_posthoc2.py'),
    '160': ('cl160_seed2_uncertainty_vs_headroom', 'cl160_uncertainty', 'cl160_uncert.py'),
}
historical = {'tools_sha256': '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'}
for number, (local, remote, script) in locations.items():
    for path in (ROOT / local / 'results/out').iterdir():
        if path.suffix in ('.csv', '.json'):
            files[BASE + remote + '/out/' + path.name] = digest(path)
    tree = ast.parse((ROOT / local / script).read_text(encoding='utf-8'))
    selected = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id in ('CL151','LW_LAYERS','M_REF','RECON','CL155_DISPATCHED'):
            selected[node.targets[0].id] = ast.literal_eval(node.value)
    historical[number] = selected
for name, content in (('INPUT_BINDINGS.json', {'files': files}), ('HISTORICAL_CONSTANTS.json', historical)):
    (HERE / name).write_text(json.dumps(content, indent=2) + '\n', encoding='utf-8')
dependencies = json.loads((PORT / 'DEPENDENCIES.json').read_text())
members = set(dependencies) | {'wayformer_posttraining_ports/DEPENDENCIES.json'}
members |= {str(path.relative_to(ROOT)).replace('\\', '/') for path in HERE.iterdir() if path.suffix in ('.py', '.json')}
with tarfile.open(HERE / 'replay_bundle.tar', 'w') as archive:
    for relative in sorted(members):
        archive.add(ROOT / relative, arcname=relative)
print(json.dumps({'bundle_sha256': digest(HERE / 'replay_bundle.tar'), 'adapter_sha256': digest(HERE / 'replay_archive.py'),
                  'bindings_sha256': digest(HERE / 'INPUT_BINDINGS.json'), 'constants_sha256': digest(HERE / 'HISTORICAL_CONSTANTS.json')}))
