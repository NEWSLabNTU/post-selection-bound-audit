"""241. Walk root with stand-in build / compare / project records over 100 development windows.
usage: PY -I -B build241.py key  WALK_ROOT              make the setup key, print the public half
       PY -I -B build241.py root WALK_ROOT DRIVE_DIR    decrypt, place the cache, write the records
The stand-ins only give phase.py the same receipt shapes as the formal root. They carry the
word WALK and no score, label or held-out item. Label-free history only."""
import hashlib, json, os, struct, sys, time
from pathlib import Path

os.umask(0o077)
mode, root = sys.argv[1], Path(sys.argv[2])
FORMAL = Path('/home/thsxw/wf_nuplan_7b_241_a01')
assert root.parent == Path('/home/thsxw') and root.name.startswith('wf_nuplan_7b_walk_')
H = lambda b: hashlib.sha256(b).hexdigest()
sys.path.append('/usr/lib/python3/dist-packages')


def raw32(k):
    from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
    return k.public_bytes(Encoding.Raw, PublicFormat.Raw)


if mode == 'key':
    from cryptography.hazmat.primitives.asymmetric import x25519
    from cryptography.hazmat.primitives.serialization import Encoding, PrivateFormat, NoEncryption
    root.mkdir(mode=0o700)
    (root / 'setup').mkdir(mode=0o700)
    k = x25519.X25519PrivateKey.generate()
    with open(root / 'setup/key.bin', 'xb') as f:
        f.write(k.private_bytes(Encoding.Raw, PrivateFormat.Raw, NoEncryption()))
    print('PUBLIC', raw32(k.public_key()).hex())
    sys.exit(0)

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
k = x25519.X25519PrivateKey.from_private_bytes((root / 'setup/key.bin').read_bytes())
ct = (Path(sys.argv[3]) / 'bundle.bin').read_bytes()
peer, ct = ct[:32], ct[32:]
box = AESGCM(HKDF(algorithm=hashes.SHA256(), length=32, salt=peer + raw32(k.public_key()), info=b'CL1331 walk setup').derive(
    k.exchange(x25519.X25519PublicKey.from_public_bytes(peer))))
B = (4 << 20) + 16
plain = b''.join(box.decrypt((i // B).to_bytes(12, 'big'), ct[i:i + B], b'last' if i + B >= len(ct) else b'more')
                 for i in range(0, len(ct), B))
print('PLAIN_SHA', H(plain))
parts, i = [], 0
while i < len(plain):
    n, = struct.unpack_from('>Q', plain, i)
    parts.append(plain[i + 8:i + 8 + n])
    i += 8 + n
meta, shards = json.loads(parts[0]), parts[1:]
assert len(shards) == len(meta['rows']) == 100
for sub in ('code', 'config'):
    for p in sorted((FORMAL / sub).rglob('*')):
        q = root / sub / p.relative_to(FORMAL / sub)
        if p.is_dir():
            q.mkdir(mode=0o700, parents=True, exist_ok=True)
        else:
            q.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            with open(q, 'xb') as f:
                f.write(p.read_bytes())
            assert H(p.read_bytes()) == H(q.read_bytes())
(root / 'authority').mkdir(mode=0o700)
for name in ('item13.md', 'models.review.json'):
    with open(root / 'authority' / name, 'xb') as f:
        f.write((FORMAL / 'authority' / name).read_bytes())
sys.path.insert(0, str(root / 'code'))
import phase
from forward142 import lock_controls, recheck_projection
from wfledger.storage import json_new, file_sha
inv = root / 'inventory.json'
inv_pin = H(inv.read_bytes())
item = H((root / 'authority/item13.md').read_bytes())
cfg = json.loads(inv.read_bytes())['241']
ctx = phase.Context(cfg, {})
assert phase.ROOT == root
now = time.strftime('%Y-%m-%dT%H:%M:%S+08:00')
pins, private = {}, {}


def record(name, value, **more):
    permit = dict(scope='Wayformer-nuPlan-7b', phase=name, attempt=1, owner='WALK stand-in, no authorization', signed_at=now,
                  item13_sha256=item, inventory_sha256=inv_pin, truth_join=False, prior=dict(pins), **more)
    phase.new(root / 'authority' / (name + '.json'), permit)
    p = phase.digest(root / 'authority' / (name + '.json'))
    ctx.save(name + '.access', dict(inventory=inv_pin, permit=p, phase=name))
    pins[name] = ctx.save(name + '.done', dict(phase=name, status='PASS', inventory=inv_pin, item13=item, permit=p, private=value))['sha256']
    private[name] = value


t = time.time()
rows = meta['rows']
record('build', dict(kind='WALK', h5=dict(path='development, not present on this root', sha256=meta['bindings']['h5_sha256'])))
comparison = ctx.save('comparison', dict(kind='WALK', checks={'pass': True, 'bits_checked': 30 * len(rows)}))
record('compare', dict(comparison=comparison, windows=len(rows), bits_checked=30 * len(rows)))
common = ctx.save('common_windows', [r['key'] for r in rows])
proof = ctx.save('projection_inputs', dict(program=cfg['sources'], product=private['build'], comparison=comparison))
(root / 'cache').mkdir(mode=0o700)
for r, b in zip(rows, shards):
    assert H(b) == r['shard_sha256']
    with open(root / 'cache' / (r['window_id'] + '.npz'), 'xb') as f:
        f.write(b)
json_new(root / 'cache/INDEX.json', dict(schema='cl787-history-v1', K=31, slots=32, windows=rows, bindings=dict(
    h5_sha256=meta['bindings']['h5_sha256'], window_manifest_sha256=common['sha256'],
    projection_sha256=proof['sha256'], source_sha256=meta['bindings']['source_sha256'])))
actions = sum(1 + (o := sum(x is not None for x in r['slot_ids']) - 1) + o * len(r['candidate_ids']) for r in rows)
p = dict(kind='WALK', common=common, comparison=comparison, windows=len(rows), actions=actions, cache_sha256=file_sha(root / 'cache/INDEX.json'))
p['preflight'] = lock_controls(ctx, p)
speed = json.loads((root / 'SPEED_WINDOWS.json').read_bytes())
same = {r['id'] for r in speed} == {r['id'] for r in meta['speed']}
print('speed list has the 100 registered ids:', same)
assert same
recheck_projection(ctx, dict(private, project=p))
record('project', p, accepted_comparison=comparison['sha256'])
print('seconds', round(time.time() - t, 1), 'actions', actions)
print('JSON ' + json.dumps(dict(prior=pins, accepted_comparison=comparison['sha256'], signed_at=now, windows=len(rows), actions=actions)))
