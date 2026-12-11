"""Validate the three-field T8 coexistence binding without side effects.

This module is local and read-only.  It verifies the exact approval fields
and the two byte-pinned evidence files.  It never edits policy, starts a
process, or opens a network connection.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path


APPROVAL_FIELDS = frozenset({
    "coexistence_other_mainline_job_name",
    "coexistence_user_decision_sha256",
    "coexistence_other_mainline_reply_sha256",
})
SHA256 = re.compile(r"[0-9a-f]{64}")
MAX_EVIDENCE_BYTES = 1 << 20


class CoexistenceEvidenceError(ValueError):
    """The approval binding or a byte-pinned evidence file differs."""


def _require(condition, message):
    if not condition:
        raise CoexistenceEvidenceError(message)


def _digest(raw):
    return hashlib.sha256(raw).hexdigest()


def _verify_plain_file(path, wanted_sha, label):
    path = Path(path)
    _require(path.is_absolute(), "%s path is not absolute" % label)
    _require(path.is_file() and not path.is_symlink(),
             "%s is absent or not a plain file" % label)
    _require(isinstance(wanted_sha, str)
             and SHA256.fullmatch(wanted_sha) is not None,
             "%s expected SHA-256 is malformed" % label)
    raw = path.read_bytes()
    _require(0 < len(raw) <= MAX_EVIDENCE_BYTES,
             "%s byte count is outside the limit" % label)
    _require(_digest(raw) == wanted_sha, "%s SHA-256 differs" % label)


def null_fields():
    """Return the exact null-valued coexistence fields for ``running=false``."""
    return {name: None for name in sorted(APPROVAL_FIELDS)}


def validate_approval_fields(approval, *, expected_job_name,
                             user_decision_path, expected_user_decision_sha256,
                             other_mainline_reply_path,
                             expected_other_mainline_reply_sha256):
    """Validate the T8 job and the two evidence-file SHA bindings.

    If ``other_mainline_server_action_running_user_confirmed`` is false, all
    three coexistence fields must be JSON null and no evidence file is read.
    If it is true, the approval values must equal the caller-pinned T8 values,
    and both caller-pinned local files are re-hashed before success.
    """
    running = approval.get(
        "other_mainline_server_action_running_user_confirmed")
    _require(type(running) is bool,
             "other-mainline running confirmation is not boolean")
    _require(APPROVAL_FIELDS.issubset(approval),
             "T8 coexistence approval fields are incomplete")
    if running is False:
        _require(all(approval[name] is None for name in APPROVAL_FIELDS),
                 "coexistence fields must all be null when no other-mainline action runs")
        return None

    _require(isinstance(expected_job_name, str) and expected_job_name,
             "expected other-mainline job name is invalid")
    _require(approval["coexistence_other_mainline_job_name"]
             == expected_job_name,
             "other-mainline job name differs")
    _require(approval["coexistence_user_decision_sha256"]
             == expected_user_decision_sha256,
             "user coexistence decision SHA-256 differs")
    _require(approval["coexistence_other_mainline_reply_sha256"]
             == expected_other_mainline_reply_sha256,
             "other-mainline reply SHA-256 differs")
    _verify_plain_file(user_decision_path, expected_user_decision_sha256,
                       "user coexistence decision")
    _verify_plain_file(other_mainline_reply_path,
                       expected_other_mainline_reply_sha256,
                       "other-mainline reply")
    return {
        "other_mainline_job_name": expected_job_name,
        "user_decision_sha256": expected_user_decision_sha256,
        "other_mainline_reply_sha256": expected_other_mainline_reply_sha256,
    }
