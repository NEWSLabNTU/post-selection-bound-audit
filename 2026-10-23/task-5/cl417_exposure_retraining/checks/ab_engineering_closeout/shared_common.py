"""Path and approval validation shared by the unexecuted lab tools."""
import hashlib
import json
import os
import re
from pathlib import Path

LAB_PREFIX = Path("/home/thsxw/cl417_exposure/ab_shadow")
SHA = re.compile(r"[0-9a-f]{64}\Z")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def exact_bytes(path, limit):
    if path.resolve(strict=True) != path or not path.is_file():
        raise ValueError(f"not a canonical regular file: {path}")
    with path.open("rb") as handle:
        data = handle.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"capture limit hit: {path}")
    return data


def confined(root, relative, *, exists=True):
    supplied = Path(relative)
    if supplied.is_absolute() or not supplied.parts or ".." in supplied.parts:
        raise ValueError(f"invalid lab-relative path: {relative}")
    candidate = root / supplied
    real = candidate.resolve(strict=exists)
    if real != candidate or root not in real.parents:
        raise ValueError(f"path escapes or aliases lab root: {candidate}")
    return candidate


def write_new(path, obj):
    with path.open("x", encoding="utf-8") as f:
        json.dump(obj, f, sort_keys=True, indent=2)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())


def checked_json(path, sha):
    if not SHA.fullmatch(sha):
        raise ValueError("invalid pinned SHA")
    raw = exact_bytes(path, 1024 * 1024)
    if digest(raw) != sha:
        raise ValueError(f"SHA mismatch: {path}")
    return json.loads(raw)


def approved_lock(root, lock_sha, approval_sha):
    if root.parent != LAB_PREFIX or root.resolve(strict=True) != root:
        raise ValueError("a canonical one-attempt lab directory is required")
    lock = checked_json(confined(root, "control/site_lock.json"), lock_sha)
    approval = checked_json(confined(root, "control/approval.json"), approval_sha)
    if lock.get("schema") != "cl417-lab-site-lock-v1" or lock.get("state") != "APPROVED_SHARED_241_LAB_ONLY":
        raise ValueError("reviewable lab binding is incomplete")
    identity = lock.get("attempt_id")
    if not isinstance(identity, str) or not re.fullmatch(r"cl417-ab-rehearsal-[a-z0-9-]+", identity):
        raise ValueError("shadow attempt ID required")
    if (lock.get("canonical_shadow_root"), root.name) != (str(root), identity):
        raise ValueError("approved root/attempt mismatch")
    if approval != {"action": "LAB_AB_ONE_ATTEMPT", "attempt_id": identity, "lock_sha256": lock_sha}:
        raise ValueError("approval does not bind exactly the lab attempt")
    return lock
