"""CL131 shared constants, hashing, atomic writes and the blind-state gate.

Definitions come only from v0.70 (STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md) sections 1-4 and 11,
protocol V1.2 sections 2.3/4/5 and the 11-10 rulings; see REPORT_CL131_A.md for line references.
"""
import hashlib
import json
import os
import re

K = 14                 # AutoBot non-target budget (V1.2 3.2)
A = K + 1              # slots including the target (slot 0)
PAST = 21              # history frames, anchor = frame 20
FUT = 60               # model output frames
SCORE_FRAMES = 30      # +0.1 .. +3.0 s
MODES = 6
CUR = PAST - 1         # current-frame index inside the history window

# H5 fields the label-free steps may read.  Everything else in a dev group is either future truth
# or derived from the future (kalman_difficulty, trajectory_type) and is never opened by them.
AGENT_FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
WINDOW_FIELDS = ('map_polylines', 'map_polylines_mask', 'map_polylines_center', 'track_index_to_predict',
                 'center_objects_world', 'map_center', 'center_objects_type')
IDENT_FIELDS = ('center_objects_id', 'scenario_id', 'dataset_name')
H5_INPUT_WHITELIST = frozenset(AGENT_FIELDS + WINDOW_FIELDS + IDENT_FIELDS)
H5_FUTURE_FIELDS = frozenset(('center_gt_trajs', 'center_gt_trajs_mask', 'center_gt_final_valid_idx', 'center_gt_trajs_src',
                              'obj_trajs_future_state', 'obj_trajs_future_mask', 'kalman_difficulty', 'trajectory_type'))
H5_TRUTH_FIELDS = frozenset(('center_gt_trajs', 'center_gt_trajs_mask'))
# T1 compares every field the model or the action construction consumes.
T1_FIELDS = AGENT_FIELDS + ('map_polylines', 'map_polylines_mask', 'map_polylines_center', 'track_index_to_predict',
                            'center_objects_world', 'map_center')

SPLITS_OPEN = ('synthetic', 'train')
SPLITS_NEVER = ('confirmation', 'sealed', 'sealed20')
_CLOSED_SEGMENT = re.compile(r'(^|[\\/_.\-])(confirmation|sealed\d*)([\\/_.\-]|$)', re.IGNORECASE)

A_S0, A_DEL, A_REP = 0, 1, 2
ACTION_NAMES = {A_S0: 'S0', A_DEL: 'D', A_REP: 'R'}


class BlindRefused(RuntimeError):
    """A step would touch future truth (or a closed split) without the explicit unlock."""


class InvariantFailed(RuntimeError):
    """T1-T5: engineering or representation problem, stop before any scientific reading."""


def guard_path(path):
    """confirmation and sealed are never read or listed: refuse any path naming them."""
    if _CLOSED_SEGMENT.search(str(path)):
        raise BlindRefused('path names a closed split (confirmation/sealed): %s' % path)
    return path


def check_split(split, purpose, unlock=None):
    """Truth-reading steps call this before constructing any truth reader.

    synthetic/train: allowed.  confirmation/sealed: never.  dev: refused unless `unlock` is a dict
    {'purpose': purpose, 'phrase': 'DEV-UNBLIND:<purpose>:<registration_sha256>', 'registration_sha256': <64 hex>,
     'registration_path': file whose SHA-256 equals registration_sha256}.  The default (None) refuses.
    """
    if split in SPLITS_OPEN:
        return {'split': split, 'purpose': purpose, 'unlocked': False}
    if split in SPLITS_NEVER or split not in ('dev',):
        raise BlindRefused('split %r is closed for %s' % (split, purpose))
    if not unlock:
        raise BlindRefused('dev %s refused: dev truth stays blind until the registration amendment is final; '
                           'pass an explicit unlock to override' % purpose)
    reg = str(unlock.get('registration_sha256', ''))
    if unlock.get('purpose') != purpose or not re.fullmatch(r'[0-9a-f]{64}', reg) \
            or unlock.get('phrase') != 'DEV-UNBLIND:%s:%s' % (purpose, reg):
        raise BlindRefused('dev %s refused: unlock does not match purpose/registration' % purpose)
    path = unlock.get('registration_path')
    if not path or not os.path.isfile(path) or sha256_file(path) != reg:
        raise BlindRefused('dev %s refused: registration file missing or SHA differs' % purpose)
    return {'split': split, 'purpose': purpose, 'unlocked': True, 'registration_sha256': reg}


def load_json(path):
    with open(guard_path(path), encoding='utf-8') as f:
        return json.load(f)


def read_bytes(path):
    with open(guard_path(path), 'rb') as f:
        return f.read()


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(path, chunk=1 << 22):
    h = hashlib.sha256()
    with open(guard_path(path), 'rb') as f:
        while True:
            b = f.read(chunk)
            if not b:
                return h.hexdigest()
            h.update(b)


def canonical_json(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=True)


def sha256_json(obj):
    return sha256_bytes(canonical_json(obj).encode('utf-8'))


def atomic_write_bytes(path, data):
    guard_path(path)
    tmp = path + '.part'
    with open(tmp, 'wb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)
    return sha256_bytes(data)


def atomic_write_json(path, obj):
    return atomic_write_bytes(path, (canonical_json(obj) + '\n').encode('utf-8'))


def append_jsonl(path, obj):
    guard_path(path)
    with open(path, 'a', encoding='utf-8') as f:
        f.write(canonical_json(obj) + '\n')
        f.flush()
        os.fsync(f.fileno())


def read_jsonl(path):
    if not os.path.exists(path):
        return []
    rows = []
    with open(guard_path(path), encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    rows.append(json.loads(line))
                except ValueError:
                    break  # a torn last line from an interrupted append; everything before it stands
    return rows


def window_id(recording_id, anchor_us, track='ego'):
    """Composite key fixed by the 11-03 gate record: recording|timestamp|track."""
    return '%s|%d|%s' % (recording_id, int(anchor_us), track)


def shard_key(wid):
    return sha256_bytes(wid.encode('utf-8'))[:24]


def tools_sha256():
    """SHA over this package's source files, bound into every cache/ledger header."""
    here = os.path.dirname(os.path.abspath(__file__))
    h = hashlib.sha256()
    for name in sorted(os.listdir(here)):
        if name.endswith('.py'):
            with open(os.path.join(here, name), 'rb') as f:
                data = f.read()
            h.update(name.encode() + b'\0' + hashlib.sha256(data).digest())
    return h.hexdigest()
