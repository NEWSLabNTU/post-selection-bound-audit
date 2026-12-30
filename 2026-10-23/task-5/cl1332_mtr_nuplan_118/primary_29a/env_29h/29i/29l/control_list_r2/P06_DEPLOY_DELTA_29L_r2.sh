nvidia-smi --help >/dev/null 2>&1 || exit $?
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -IBS -X utf8 - <<'P06_DELTA_PY'
"""P06, one local deployment snapshot for independent review. No module loading."""
import hashlib, json, os, stat, sys

HOST = "newslab-server-241"
CONTROL = "/home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/01_s06_f3"
ANCHOR = (2065, 45501673)
INNER = {
  "scoring_entries": [
    "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01/scoring_entries.py",
    "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
  ],
  "access_io": [
    "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01/access_io.py",
    "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
  ],
  "f3_inputs": [
    "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01/f3_inputs.py",
    "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"
  ],
  "mtr_binding": [
    "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01/mtr_binding.py",
    "e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"
  ],
  "preconditions": [
    "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01/preconditions.py",
    "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
  ],
  "order_gate": [
    "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01/order_gate.py",
    "1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed"
  ],
  "packing_gate": [
    "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01/packing_gate.py",
    "9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45"
  ],
  "registered_scores": [
    "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01/registered_scores.py",
    "74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9"
  ],
  "wfledger": [
    "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01/wfledger/__init__.py",
    "1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782"
  ],
  "wfledger.scoring": [
    "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01/wfledger/scoring.py",
    "0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e"
  ],
  "wfledger.storage": [
    "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01/wfledger/storage.py",
    "3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"
  ],
  "wfledger.history": [
    "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01/wfledger/history.py",
    "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
  ],
  "wfledger.ledger": [
    "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01/wfledger/ledger.py",
    "feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567"
  ],
  "wfledger.radii": [
    "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01/wfledger/radii.py",
    "d528264fd298ca8728b451a0ef90c602ae8c0ef643981b6d8eae494d6cb9ddfc"
  ],
  "wfledger.packing": [
    "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01/wfledger/packing.py",
    "6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457"
  ]
}
OUTER = {
  "cl149_gate": "/home/thsxw/cl131/cl149_gate/cl149_gate.py",
  "cl131": "/home/thsxw/cl131/formal_s20261007/code/cl131/__init__.py",
  "cl131.common": "/home/thsxw/cl131/formal_s20261007/code/cl131/common.py",
  "cl131.scoring": "/home/thsxw/cl131/formal_s20261007/code/cl131/scoring.py"
}
# No observed outer digest is a release pin.

class Hold(Exception):
    pass

def require(value, key):
    if not value:
        raise Hold(key)

def ident(s):
    return s.st_dev, s.st_ino, s.st_uid, s.st_mode

def file_id(s):
    return ident(s) + (s.st_size, s.st_mtime_ns, s.st_ctime_ns)

def snapshot(fs):
    require(fs.uname().nodename == HOST, 'host')
    folders = {}
    held = []
    edges = []
    sources = {}
    objects = set()

    def hold(fd):
        held.append(fd)
        return fd

    def directory(path):
        if path not in folders:
            flags = fs.O_PATH | fs.O_CLOEXEC | fs.O_DIRECTORY | fs.O_NOFOLLOW
            if path == '/':
                fd = hold(fs.open('/', flags))
                parent, name = None, '/'
            else:
                head, _, name = path.rpartition('/')
                parent = directory(head or '/')[0]
                fd = hold(fs.open(name, flags, dir_fd=parent))
            s = fs.fstat(fd)
            require(stat.S_ISDIR(s.st_mode), 'not_directory')
            edges.append((fd, parent, name, ident, ident(s)))
            folders[path] = (fd, ident(s))
        return folders[path]

    try:
        middle = CONTROL.rsplit('/', 1)[0]
        root = middle.rsplit('/', 1)[0]
        anchor = directory(root)[1]
        require(anchor[:2] == ANCHOR, 'anchor')
        controls = []
        for path in (middle, CONTROL):
            _, value = directory(path)
            require(value[0] == ANCHOR[0] and value[1] > 0 and
                    value[:2] != ANCHOR and value[:2] not in controls, 'control_alias')
            require(value[2] == fs.geteuid() and stat.S_IMODE(value[3]) == 0o700, 'private')
            controls.append(value[:2])
        for key, path in [(k,v[0]) for k,v in INNER.items()] + list(OUTER.items()):
            head, _, name = path.rpartition('/')
            parent = directory(head)[0]
            before = fs.stat(name, dir_fd=parent, follow_symlinks=False)
            require(stat.S_ISREG(before.st_mode), 'not_regular')
            flags = fs.O_RDONLY | fs.O_NOFOLLOW | fs.O_CLOEXEC | fs.O_NONBLOCK
            fd = hold(fs.open(name, flags, dir_fd=parent))
            s = fs.fstat(fd)
            require(file_id(s) == file_id(before), 'open_change')
            require(ident(s)[:2] not in objects, 'source_alias')
            objects.add(ident(s)[:2])
            edges.append((fd, parent, name, file_id, file_id(s)))
            sources[key] = (path, fd, s.st_size)
        require(len(sources) == 19, 'coverage')
        files = {}
        for key, (path, fd, size) in sources.items():
            h = hashlib.sha256()
            left = size
            while left:
                block = fs.read(fd, min(left, 65536))
                require(block, 'short')
                h.update(block)
                left -= len(block)
            require(not fs.read(fd, 1), 'long')
            digest = h.hexdigest()
            if key in INNER:
                require(digest == INNER[key][1], 'inner_digest')
            files[key] = dict(path=path, real=path, size=size, sha256=digest)
        for fd, parent, name, identity, old in reversed(edges):
            require(identity(fs.fstat(fd)) == old, 'fd_change')
            require(identity(fs.stat(name, dir_fd=parent, follow_symlinks=False)) == old,
                    'path_change')
        return dict(kind='DEPLOYMENT_OBSERVATION_ONLY', host=HOST, step='01_s06_f3',
                    seed=20261006, control=CONTROL, control_ids=[list(pair) for pair in controls], files=files)
    finally:
        failed = False
        for fd in reversed(held):
            try:
                fs.close(fd)
            except OSError:
                failed = True
        require(not failed, 'close')

def outcome(fs):
    try:
        return 0, snapshot(fs)
    except Hold as exc:
        return 5, dict(kind='HOLD', reason=str(exc))
    except Exception:
        return 5, dict(kind='HOLD', reason='unverified')

if __name__ == '__main__':
    rc, frame = outcome(os)
    sys.stdout.buffer.write((json.dumps(frame, sort_keys=True, separators=(',',':'))+'\n').encode('ascii'))
    raise SystemExit(rc)
P06_DELTA_PY
