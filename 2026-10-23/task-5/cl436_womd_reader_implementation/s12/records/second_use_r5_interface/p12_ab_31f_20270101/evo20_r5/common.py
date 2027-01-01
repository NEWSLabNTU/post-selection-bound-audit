"""CL436 WOMD single-read reader: shared constants, hashing, safe errors.

Spec: cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md (6c92681d...). Line references below are to that file unless a
citation key from its source register is given (A = frozen addendum 04, W = CL306 v0.2, X = its amendment 01, ...).
"""
import datetime
import hashlib
import json
import math
import os

SPEC_SHA256 = '6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12'
SEEDS = (20261006, 20261007, 20261008)          # registered order (spec line 3)
SEED_INDEX = {s: i for i, s in enumerate(SEEDS)}
PAIRS = ((SEEDS[0], SEEDS[1]), (SEEDS[0], SEEDS[2]), (SEEDS[1], SEEDS[2]))
REFERENCE_SEED = 20261007                       # m_mm reference (A:214)
EPSILONS = (0.01, 0.1)                          # N2 amplitudes, index 0, 1
DELTAS = (0.1, 0.3, 1.0, 3.0)                   # N1 / N1b amplitudes, index 0..3
NOISE_EXPERIMENT = {'N1': 1, 'N2': 2, 'N1b': 3}

MATRIX_SEED = 20261115
PREFIX_ROWS, TOTAL_ROWS = 2000, 20000
EXTRA_ROWS = TOTAL_ROWS - PREFIX_ROWS

LEVEL = {                                       # (low, high) percentiles; spec line 69
    'F95': (0.025, 0.975),
    'P95': (0.025, 0.975),
    'P9875': (0.00625, 0.99375),
    'A95': (0.025, 0.975),
    'A98': (0.00625, 0.99375),
    'AF': (0.05 / 6, 1 - 0.05 / 6),
}

SUPPRESS_AT = 4                                 # <= 4 distinct units: count only (spec 439)
SCORE_FRAMES = 30
SUPERSET_N = 5858                               # cached scenes (B:49-52; formal only)
FOLD_SALT = 'womd-fold-v1|'

LIT_SCENE_EQUAL = 'scenario-equal mean'
LIT_SUM_FIVE = 'sum of the five scenario-equal means'
LIT_ITEM10_INCOMPLETE = '第 10 项不完整、不作判读'
LIT_TWO_OF_THREE = '三颗登记种子中两颗通过'
LIT_COMPANION = '另行提取的 98.75% 带（同一批行；用于 P13/P14 判分，并列于两个描述读法旁）'


class Stop(Exception):
    """A registered stop. `category` is a bounded label; `detail` must never carry values derived from truth."""

    def __init__(self, category, detail=''):
        super().__init__('%s: %s' % (category, detail))
        self.category = category
        self.detail = str(detail)[:300]


class ReleaseRefused(Stop):
    def __init__(self, detail=''):
        super().__init__('release_refused', detail)



def mechanism_exception(exc):
    """Keep the original exception type and frames on the holder's private stderr."""
    import sys
    import traceback

    try:
        if isinstance(exc, ReleaseRefused):
            print(f'{type(exc).__name__}: {exc.detail}', file=sys.stderr, flush=True)
        else:
            print(f'{type(exc).__module__}.{type(exc).__qualname__}', file=sys.stderr, flush=True)
        for frame, line in traceback.walk_tb(exc.__traceback__):
            print(f'{frame.f_code.co_filename}:{line} in {frame.f_code.co_name}', file=sys.stderr)
        sys.stderr.flush()
    except OSError:
        pass


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(path, chunk=1 << 22):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(chunk), b''):
            h.update(block)
    return h.hexdigest()


def check_sha(path, want, label=None):
    got = sha256_file(path)
    if got != want:
        raise Stop('input_digest', '%s' % (label or os.path.basename(str(path))))
    return got


def ids_json_bytes(ids):
    """Canonical ordered-ID encoding (X A2): compact UTF-8 JSON, unmodified strings, no ASCII escaping, no BOM/newline."""
    return json.dumps(list(ids), ensure_ascii=False, separators=(',', ':')).encode('utf-8')


def ids_digest(ids):
    return sha256_bytes(ids_json_bytes(ids))


def fold_of(scenario_id):
    """SHA256(UTF-8 'womd-fold-v1|' + unchanged ID) as an integer, mod 5 (spec line 28)."""
    return int(hashlib.sha256((FOLD_SALT + scenario_id).encode('utf-8')).hexdigest(), 16) % 5


def utf8_key(s):
    return s.encode('utf-8')


def donor_sequence_sha256(ids, draws):
    """Digest of a donor sequence: per window its ID, its number of draws and the drawn indices, in window order."""
    h = hashlib.sha256()
    for w, d in zip(ids, draws):
        b = w.encode('utf-8')
        h.update(len(b).to_bytes(8, 'little') + b + len(d).to_bytes(8, 'little'))
        for x in d:
            h.update(int(x).to_bytes(8, 'little', signed=True))
    return h.hexdigest()


def finite(x):
    return x is not None and isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def fnum(x):
    """Full-precision JSON-safe number: None for missing / non-finite."""
    if x is None:
        return None
    x = float(x)
    return x if math.isfinite(x) else None
