"""v21: the v20 A4 chain, unchanged, with one bounded coexistence path for the readback.

The reviewed v20 chain requires `other_mainline_gpu_job_or_waiter_running_user_confirmed` to be false for every action.
v21 keeps every v20 file byte for byte (pinned by SHA-256 below, so the chain fingerprint bound into the launched raw plan
and the readback plan does not change) and replaces only `a4_action_common_v20.validate_approval` in the importing process:

- If the approval says no other-mainline GPU job runs (false), the v20 function runs exactly as before.
- If it says one runs (true), this is accepted only when all of the following hold. Then the v20 function runs on a copy
  with that one field set to false, so every other v20 check applies unchanged:
  - the action is `task-readback` (the readback uses no GPU);
  - `other_mainline_server_action_running_user_confirmed` is true;
  - the generic coexistence evidence v1 (pinned) validates the bound decision JSON and its repeated fields;
  - the decision's sibling `OTHER_MAINLINE_REPLY_V1.md` is a plain file of at most 1 MiB whose SHA-256 equals the reply
    SHA in the decision (the same extra check the clock gate v7 makes).

Launch and upload keep the v20 rule; a GPU-sharing launch needs a separate amendment.

The approval file keeps the true value. Nothing here edits a policy, starts a process or opens a connection.
Used by a4_action_gate_v21.py, a4_action_runner_v21.py and execute_delegated_action_v11.py.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[3] / "tools"
PINS = {
    "a4_action_common_v20.py": "a772d3c8a6c6c680d11c9bf5ca51dccd6f488e0039326bdb50c4f0870d203221",
    "a4_action_gate_v20.py": "3ca83ee53b728e76ec64006e723f45cb467f0a485b497934d54b9fec30066208",
    "a4_action_runner_v20.py": "da06a1daca173dc115ebadbfcc96a0814ed8431e78bb70bbcfaf126b981dd408",
}
EVIDENCE = TOOLS / "generic_coexistence_evidence_v1.py"
EVIDENCE_SHA256 = "c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75"
REPLY_BASENAME = "OTHER_MAINLINE_REPLY_V1.md"
REPLY_CAP = 1 << 20


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def require_pinned(name):
    """Refuse unless the v20 file has its reviewed bytes (checked before it is imported)."""
    if _sha(HERE / name) != PINS[name]:
        raise RuntimeError("v20 chain file differs from its reviewed bytes: " + name)


def _load_evidence():
    raw = EVIDENCE.read_bytes()
    if hashlib.sha256(raw).hexdigest() != EVIDENCE_SHA256:
        raise RuntimeError("generic coexistence evidence v1 differs from its pinned bytes")
    module = types.ModuleType("_a4_coexistence_evidence_for_v21")
    module.__file__ = str(EVIDENCE)
    exec(compile(raw, str(EVIDENCE), "exec"), module.__dict__)
    return module


sys.path.insert(0, str(HERE))
require_pinned("a4_action_common_v20.py")
import a4_action_common_v20 as c  # noqa: E402  (the reviewed bytes, checked just above)

evidence = _load_evidence()
_V20_VALIDATE = getattr(c, "_v20_validate_approval", c.validate_approval)


def validate_approval(approval, plan, plan_sha, request_sha, *, at_open):
    if approval.get(c.GPU_QUIET) is not True:
        return _V20_VALIDATE(approval, plan, plan_sha, request_sha, at_open=at_open)
    c.require(plan.get("action") == "task-readback",
              "a running other-mainline GPU job is accepted only for the readback, which uses no GPU")
    c.require(approval.get(c.RUNNING) is True,
              "a running other-mainline GPU job needs other_mainline_server_action_running_user_confirmed true")
    try:
        decision = evidence.validate_approval_fields(approval)
    except evidence.CoexistenceEvidenceError as exc:
        raise ValueError("coexistence evidence: %s" % exc) from exc
    c.require(decision is not None, "coexistence decision is missing")
    reply = Path(approval["coexistence_decision_path"]).with_name(REPLY_BASENAME)
    c.require(reply.is_file() and not reply.is_symlink() and 0 < reply.stat().st_size <= REPLY_CAP,
              "other-mainline reply file is missing, not plain or over the cap")
    c.require(_sha(reply) == decision["other_mainline_reply_sha256"],
              "other-mainline reply file SHA-256 differs from the decision")
    v20_view = dict(approval)
    v20_view[c.GPU_QUIET] = False  # every other v20 check runs unchanged on this view
    return _V20_VALIDATE(v20_view, plan, plan_sha, request_sha, at_open=at_open)


c._v20_validate_approval = _V20_VALIDATE
c.validate_approval = validate_approval
