"""CL1148: paths, guards, weights, file writing and the one frame change, shared by the C-train programs.
Nothing here prints an error value, a cut or a table value."""
import hashlib, json, math, os, re, sys
from pathlib import Path

import numpy as np

COHORT = Path('/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final')
PACKS = Path('/mnt/renegade/ndpnet_densetnt_dense_packs_20261202')
STORE = Path('/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store')
DENSE = Path('/home/thsxw/ndpnet_densetnt_dense_linux_20261202')
NDP = Path('/home/thsxw/ndpnet_womd_prep_20261202')
BASE = Path('/mnt/renegade/thsxw/cl1148_ctrain')
SET = os.environ.get('CL1148_SET', '')                            # trial_NN, start_NN (the same 66 records on a card) or full_v1
if not re.fullmatch(r'(trial|start)_\d\d|full_v1', SET):
    print('STOP 2 CL1148_SET is not set'); sys.exit(2)
OUT = BASE / SET
HOME = Path('/home/thsxw/cl1148_ctrain')
READ_ROOTS = (COHORT, PACKS, STORE, DENSE, NDP, BASE, HOME)
# Evaluation data and predictions. Any open below such a folder ends the program, whatever the argument said.
EVAL_WORDS = ('evalprep', 'held_out', 'heldout', 'native_v1', 'womd_recv')
EVAL_WORDS_DATA = ('validation', 'testing', 'truth')        # on the data disks; Python packages also have a folder named testing
DATA_DISKS = ('/mnt/', '/home/thsxw/labdrive_home/')
START_FREE, ROOT_FREE = 20_000_000_000, 15_000_000_000
SEEDS = (20261006, 20261007, 20261008)
MEMBERS = 387903
COHORT_SHA = {'membership.jsonl': '135946fe48d33c6187d059c1395e649ecb7ce482101f88b258055926ce625ff2',
              'order_20261006.jsonl': '0ac5dd553f093291dc618f186bba06f6e3b7b1b9e0f6a9992a285342bead653d',
              'order_20261007.jsonl': '2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611',
              'order_20261008.jsonl': '9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d'}
WEIGHTS = {('densetnt', 20261006): (DENSE / 'serial_20261006_20261007/formal_20261006/last.pt', '3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce'),
           ('densetnt', 20261007): (DENSE / 'serial_20261006_20261007/formal_20261007/last.pt', '9835d5fcee321f277b0b3d1989c724b3bb51f1bb28b5fc961be7edc52178a156'),
           ('densetnt', 20261008): (DENSE / 'formal_20261008_gpu0/formal_20261008/last.pt', '205d819a7d18e8fcd91ff32821af4c37b4dac5b77dd66573f994086072293d0d'),
           ('ndpnet', 20261006): (NDP / 'formal_06_07/20261006/epoch32.ckpt', 'acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b'),
           ('ndpnet', 20261007): (NDP / 'formal_06_07/20261007/epoch32.ckpt', '6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e'),
           ('ndpnet', 20261008): (NDP / 'formal_08/20261008/epoch32.ckpt', '91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17')}


def stop(code, text):
    print('STOP', code, text, flush=True); sys.exit(code)


def forbidden(path):
    real = os.path.realpath(path); words = EVAL_WORDS + (EVAL_WORDS_DATA if real.startswith(DATA_DISKS) else ())
    return any(w in real.lower() for w in words)


def guard(event, args):
    """Audit hook: opening anything below an evaluation folder, as a file or as a database, ends the program."""
    if event in ('open', 'sqlite3.connect') and args and isinstance(args[0], (str, bytes, os.PathLike)):
        p = os.fsdecode(args[0])
        if p.startswith('file:'):
            p = p[5:].split('?')[0]
            p = '/' + p.lstrip('/')
        if forbidden(p):
            sys.stderr.write('STOP 5 an evaluation path was opened\n'); sys.stderr.flush(); os._exit(5)


sys.addaudithook(guard)


def data_path(p):
    """A path given as an argument: its real path must lie in the allowed folders and outside every evaluation folder."""
    real = Path(os.path.realpath(p))
    if forbidden(real) or not any(real == r or Path(os.path.realpath(r)) in (real, *real.parents) for r in READ_ROOTS):
        stop(5, 'path outside the training folders')
    return real


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        while b := f.read(8 << 20):
            h.update(b)
    return h.hexdigest()


def weight(model, seed, path=None):
    """Bytes of the seed's weight file, only when its digest is the one bound in the formal ledger."""
    p, want = WEIGHTS[(model, seed)]
    data = Path(path or p).read_bytes(); got = hashlib.sha256(data).hexdigest()
    if got != want:
        stop(6, f'weight digest differs for {model} {seed}')
    return data, got


def free_gate(line, reading=None):
    v = os.statvfs('/mnt/renegade'); free = v.f_bavail * v.f_frsize if reading is None else reading
    if free < line:
        stop(4, f'free bytes {free} below {line}; nothing is written')
    return free


def yield_point():
    if (HOME / 'YIELD').exists():
        stop(3, 'YIELD file present; stopped between roots, finished roots stay')


def save_npz(path, **arrays):
    """Write once: <name>.part, then renamed and made read-only. Returns the digest. An existing file is never replaced."""
    path = Path(path); part = path.with_name(path.name + '.part')
    if path.exists():
        stop(7, f'{path.name} exists and is not replaced')
    with open(part, 'wb') as f:
        np.savez(f, **arrays); f.flush(); os.fsync(f.fileno())
    d = sha(part); os.chmod(part, 0o400); os.rename(part, path)
    return d


def save_json(path, doc):
    path = Path(path); part = path.with_name(path.name + '.part')
    if path.exists():
        stop(7, f'{path.name} exists and is not replaced')
    with open(part, 'w') as f:
        f.write(json.dumps(doc, indent=1, sort_keys=True) + '\n'); f.flush(); os.fsync(f.fileno())
    os.chmod(part, 0o400); os.rename(part, path)


def finished(path):
    """True when <path> and its receipt exist and the file still has the receipt's digest. A differing file stops the run."""
    path = Path(path); r = receipt(path)
    if not path.exists() and not r.exists():
        return False
    if not path.exists():
        stop(7, f'{path.name} is missing but has a receipt')
    if not r.exists():                                        # broken off between the rename of a complete file and its receipt
        save_json(r, dict(sha256=sha(path), note='receipt written on resume'))
    if sha(path) != json.loads(r.read_text())['sha256']:
        stop(7, f'{path.name} differs from its receipt')
    return True


def receipt(path):
    return Path(path).with_suffix('.receipt.json')


def to_heading(xy, pose):
    """World xy (..., 2) of one record into its own frame: origin at the raw-20 position, +x along the raw-20 heading, +y to the left. float64."""
    c, s = math.cos(pose[2]), math.sin(pose[2]); d = np.asarray(xy, np.float64) - np.asarray(pose[:2], np.float64)
    return np.stack([d[..., 0] * c + d[..., 1] * s, -d[..., 0] * s + d[..., 1] * c], -1)


def histogram(v0):
    """v0 counts in 1 m/s steps; the last cell holds everything from 30 m/s."""
    return np.bincount(np.minimum(np.floor(np.asarray(v0)).astype(int), 30), minlength=31).tolist()
