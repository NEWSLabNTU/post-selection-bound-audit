nvidia-smi -L >/dev/null
umask 077
P=$(cat <<'PYEND'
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

PYEND
)
CUDA_VISIBLE_DEVICES= /home/thsxw/cl464/venv310/bin/python -I -B -c "$P" /tmp3/thsxw_wf/wf1206 7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502 '{"build": "3eb88fb3236a5ffcbfb5c57849e5985107666144624da7479d77382ed07e2dab", "compare": "2c339edafb3c05c2ad28ccd50f9ef56736e1b03589aa44de698b29dce0940bd3", "project": "99989cc68811d1254973d6559f91f44aadf9973208571d60606f5abc53492e70"}' '{"attach142.py": "7faead7c1ee838394f67381e432df84890876c876c39bc14d44964ab24908549", "census.py": "234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635", "channel30.py": "4b9b956f6ebc5313631515b3c19ef7305b3f6567ef20f871867c0ce0ab6b2a87", "control04.py": "a0634055767746c77481681c0c78d0423182408c922e30b84eeb92f49b32de00", "controls_r5.py": "28b88390b3124c6d7364645d694321f2768764fadba247da333160481e120f82", "endpoint142.py": "6e319b5c46515043eae3ffe6af8457b58526ef8174ae42dba885e0278645813c", "forward142.py": "e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88", "model.py": "1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7", "port30_142.py": "3faec580ab6496691a31374b6bdc52795ce50e1e616887c85a2dc87b2bcb2af5", "prechecks_r2.py": "0bc38cc31031cedbf022877aef6c75b86c547c30e037488f3d2e353391b4262e", "prior30.py": "ba718851af19bcb148a6c0180ef2d00db0e0ae116cbce8b1825ea65ccbaa7d88", "production_ledger_r3.py": "cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6", "production_ledger_r6.py": "ce199539c6a878fa39735cd7f9a83eb405c010e10d061b72fa3b9d05d30bd11b", "r6_scope.py": "f72a9229877913fbf15e6ec65cd66740110c74029c1c4df5d38ffce49071a5f7", "receive.py": "e219a97b2543d74b7c6a04a8ae257966948a8179862ab3ee3ec905a36f28bd54", "relay30.py": "93ce833f7f938b47ee699fc11580038ab18ded9b82fcda7338c8689749f6286e", "return_bridge.py": "1f371df1a8d78c3786f05bfd3818572882dc9ef96403023168613aeee932b1ee", "split.py": "7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3", "wfledger/__init__.py": "1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782", "wfledger/adapter.py": "21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a", "wfledger/history.py": "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f", "wfledger/ledger.py": "8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a", "wfledger/preflight.py": "bf9ff5ca60316a7da9fd128f114f93cc04af7e3c44f76e0223078ab32c49a3a2", "wfledger/storage.py": "3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"}' 2>&1 | tail -n 12
