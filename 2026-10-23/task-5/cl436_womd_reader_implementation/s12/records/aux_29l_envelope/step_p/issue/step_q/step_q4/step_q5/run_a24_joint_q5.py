"""Gate the three original six-column score archives on the existing A24 route."""
from dataclasses import dataclass
from hashlib import sha256
import io
from zipfile import BadZipFile, ZipFile

from authorize_ab_a24 import VerifiedGrant, bind_authorizer
from run_ab_a24_29q import Member, RUN, SEEDS, read_regular, run_original


SCORE_COLUMNS = frozenset(('window_ids_json', 'offsets', 'top1_ade', 'pw_ade', 'min_ade', 'top1_mode'))
SCORE_ENTRIES = frozenset(name + '.npy' for name in SCORE_COLUMNS)
SCORE_PATHS = {RUN + f'/seed/{seed}/store_{seed}.npz': seed for seed in SEEDS}


@dataclass(frozen=True)
class VerifiedScoreDecision:
    """Fields transcribed from the custodian's independently verified original-member evidence."""
    grant: VerifiedGrant
    columns: tuple
    no_truth_payload: bool
    physical_read_prohibited: bool


def _check_archive(raw, pin):
    if type(raw) is not bytes or sha256(raw).hexdigest() != pin:
        raise ValueError('score-archive-sha')
    try:
        with ZipFile(io.BytesIO(raw), 'r') as z:
            entries = z.infolist()
    except BadZipFile:
        raise ValueError('score-archive-format') from None
    if (len(entries) != len(SCORE_ENTRIES)
            or {entry.orig_filename for entry in entries} != SCORE_ENTRIES):
        raise ValueError('score-archive-inventory')


def bind_joint(verified_lookup, read):
    """Return callbacks for one invocation of the unchanged 29Q holder."""
    if not callable(verified_lookup) or not callable(read):
        raise TypeError('custodian-callbacks')
    pending = {}

    def narrow_lookup(request):
        if request.role == 'mixed-error-store':
            if (request.path not in SCORE_PATHS or request.seed != SCORE_PATHS[request.path]
                    or request.key is not None or request.pin is None):
                return None
            decision = verified_lookup(request)
            if (type(decision) is not VerifiedScoreDecision
                    or decision.no_truth_payload is not True
                    or decision.physical_read_prohibited is not False
                    or type(decision.columns) is not tuple
                    or len(decision.columns) != len(SCORE_COLUMNS)
                    or any(type(name) is not str for name in decision.columns)
                    or frozenset(decision.columns) != SCORE_COLUMNS):
                return None
            return decision.grant
        if request.path in SCORE_PATHS:
            return None
        return verified_lookup(request)

    authorize_29q = bind_authorizer(narrow_lookup)

    def authorize(request):
        pin = authorize_29q(request)
        if pin is not None and request.role == 'mixed-error-store':
            pending[request.path] = pin
        return pin

    def read_checked(path):
        if path not in SCORE_PATHS:
            return read(path)
        if path not in pending:
            raise ValueError('score-archive-admission')
        pin = pending.pop(path)
        raw = read(path)
        _check_archive(raw, pin)
        return raw

    return authorize, read_checked


def run_a24_joint(issued_config_bytes, verified_custodian_lookup):
    """One read-only aggregate call. Authentic custody decisions are inputs."""
    authorize, read = bind_joint(verified_custodian_lookup, read_regular)
    return run_original(issued_config_bytes, authorize, read=read)
