"""142, /usr/bin/python3 -I -B. Copies the bound code into the walk root and sends the 100
registered speed windows (development, label-free) to 241, encrypted for the key made there.
usage: seal142.py WALK_ROOT DRIVE_DIR PUBLIC_KEY_HEX"""
import hashlib, io, json, os, struct, sys
from pathlib import Path
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

os.umask(0o077)
root, out, peer = Path(sys.argv[1]), Path(sys.argv[2]), bytes.fromhex(sys.argv[3])
formal = Path('/tmp3/thsxw_wf/wf1206')
dev = Path('/tmp3/thsxw_wf/cl788/full01_20261130_s05/full')
H = lambda b: hashlib.sha256(b).hexdigest()
assert root.parent == Path('/tmp3/thsxw_wf') and root.name.startswith('wf1206_walk_')
root.mkdir(mode=0o700)
(root / 'authority').mkdir(mode=0o700)
n = 0
for p in sorted((formal / 'code').rglob('*')):
    q = root / 'code' / p.relative_to(formal / 'code')
    if p.is_dir():
        q.mkdir(mode=0o700, parents=True)
    else:
        q.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        raw = p.read_bytes()
        with open(q, 'xb') as f:
            f.write(raw)
        assert H(q.read_bytes()) == H(raw)
        n += 1
print('code files copied', n)
raw = (dev / 'receive/INDEX.json').read_bytes()
assert H(raw) == '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
index = json.loads(raw)
speed = json.loads((dev / 'input_check/SPEED_WINDOWS.json').read_bytes())
ids = {r['id'] for r in speed}
rows = [r for r in index['windows'] if '%s|%s|%s' % (r['key']['recording_id'], r['key']['anchor_us'], r['key']['center_id']) in ids]
assert len(speed) == len(ids) == len(rows) == 100
body = io.BytesIO()


def add(b):
    body.write(struct.pack('>Q', len(b)))
    body.write(b)


add(json.dumps(dict(rows=rows, bindings=index['bindings'], speed=speed)).encode())
for r in rows:
    b = (dev / 'receive' / (r['window_id'] + '.npz')).read_bytes()
    assert H(b) == r['shard_sha256']
    add(b)
plain = body.getvalue()
key = x25519.X25519PrivateKey.generate()
me = key.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)
box = AESGCM(HKDF(algorithm=hashes.SHA256(), length=32, salt=me + peer, info=b'CL1331 walk setup').derive(
    key.exchange(x25519.X25519PublicKey.from_public_bytes(peer))))
out.mkdir(mode=0o700)
B = 4 << 20
with open(out / 'bundle.bin', 'xb') as f:
    f.write(me)
    for i in range(0, len(plain), B):
        last = i + B >= len(plain)
        f.write(box.encrypt((i // B).to_bytes(12, 'big'), plain[i:i + B], b'last' if last else b'more'))
with open(out / 'bundle.ok', 'xb'):
    pass
print('windows', len(rows), 'plain bytes', len(plain))
print('PLAIN_SHA', H(plain))
