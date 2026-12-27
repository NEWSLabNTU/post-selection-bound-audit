"""Read-only look at the formal root before the first deploy. usage: formal_preflight.py ROOT INVENTORY_SHA PRIOR_JSON
241: earlier receipts against the signed digests, project record, cache index, the member list and its size.
142: bound sources only. Prints counts and digests. Writes nothing, opens no native file."""
import hashlib, json, os, socket, sys
from pathlib import Path
root, inv_sha, prior = Path(sys.argv[1]), sys.argv[2], json.loads(sys.argv[3])
H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
load = lambda p: json.loads(Path(p).read_bytes())
out = dict(host=socket.gethostname())
side = '241' if 'newslab' in out['host'] else '142'
have = root / 'inventory.json'
out['inventory_present'] = have.is_file()
if have.is_file():
    out['inventory_equal'] = H(have) == inv_sha
    src = load(have)['241']['sources']
else:
    src = json.loads(sys.argv[4])
out['sources'] = [sum((root / 'code' / k).is_file() and H(root / 'code' / k) == v for k, v in src.items()), len(src)]
out['left_from_142_leg'] = sorted(p.name for p in root.iterdir() if p.name.startswith(('send_', 'receive_', 's2026', 'service', 'transfer', 'chain')))
if side == '241':
    sys.path.insert(0, str(root / 'code'))
    out['prior'] = {k: H(root / (k + '.done.json')) == v and load(root / (k + '.done.json'))['status'] for k, v in prior.items()}
    out['stops'] = [p.name for p in root.iterdir() if p.name.endswith(('.stop', '.stop.json'))]
    from wfledger.history import load_cache_index
    import split
    p = load(root / 'project.done.json')['private']
    ix = load_cache_index(root / 'cache', p['cache_sha256'])
    pin = split.project_pin(p, ix)
    m = split.cache_members(ix, p['cache_sha256'])
    out['pin'] = {k: pin[k] for k in ('windows', 'actions', 'comparison_sha256') if k in pin}
    out['members'] = [len(m), sum((root / n).stat().st_size for n in m)]
    out['item13'] = H(root / 'authority/item13.md')
print('JSON ' + json.dumps(out, sort_keys=True))
