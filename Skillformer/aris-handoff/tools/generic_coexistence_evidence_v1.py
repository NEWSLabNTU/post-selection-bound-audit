"""Validate a user-approved, job-agnostic cross-mainline coexistence record.

This module performs local file validation only.  It never edits policy and
never starts a process or opens a network connection.  Callers pin these
exact bytes and use :func:`validate_approval_fields` both at gate-open time
and, where the existing runner already rechecks mainline facts, immediately
before the SSH boundary.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path


DECISION_SCHEMA = "skillformer_cross_mainline_coexistence_decision_v1"
DECISION_KEYS = frozenset({
    "schema",
    "other_mainline_job_name",
    "user_coexistence_decision_verbatim",
    "other_mainline_reply_sha256",
})
APPROVAL_FIELDS = frozenset({
    "coexistence_decision_path",
    "coexistence_decision_sha256",
    "coexistence_other_mainline_job_name",
    "coexistence_user_decision_verbatim",
    "coexistence_other_mainline_reply_sha256",
})
SHA256 = re.compile(r"[0-9a-f]{64}")
MAX_DECISION_BYTES = 1 << 20
MAX_JOB_NAME_CHARS = 256
MAX_USER_DECISION_CHARS = 65536


class CoexistenceEvidenceError(ValueError):
    """The approval/decision binding is absent, malformed, or inconsistent."""


def _require(condition, message):
    if not condition:
        raise CoexistenceEvidenceError(message)


def _digest(raw):
    return hashlib.sha256(raw).hexdigest()


def _valid_text(value, limit):
    return (isinstance(value, str) and value.strip() == value
            and 0 < len(value) <= limit and "\x00" not in value)


def null_fields():
    """Return the exact null-valued approval fields for ``running=false``."""
    return {name: None for name in sorted(APPROVAL_FIELDS)}


def validate_approval_fields(approval):
    """Validate and return the bound decision, or ``None`` when not running.

    When another-mainline work is not running, all coexistence fields must be
    JSON null.  When it is running, the approval binds one absolute, plain
    decision file by SHA-256 and repeats its three substantive fields.  The
    three repeated values must exactly match the file.
    """
    running = approval.get(
        "other_mainline_server_action_running_user_confirmed")
    _require(type(running) is bool,
             "other-mainline running confirmation is not boolean")
    _require(APPROVAL_FIELDS.issubset(approval),
             "generic coexistence approval fields are incomplete")
    if running is False:
        _require(all(approval[name] is None for name in APPROVAL_FIELDS),
                 "coexistence fields must all be null when no other-mainline action runs")
        return None

    decision_path_text = approval["coexistence_decision_path"]
    decision_sha = approval["coexistence_decision_sha256"]
    _require(isinstance(decision_path_text, str) and decision_path_text,
             "coexistence decision path is empty")
    decision_path = Path(decision_path_text)
    _require(decision_path.is_absolute(),
             "coexistence decision path is not absolute")
    _require(decision_path.is_file() and not decision_path.is_symlink(),
             "coexistence decision is absent or not a plain file")
    _require(isinstance(decision_sha, str)
             and SHA256.fullmatch(decision_sha) is not None,
             "coexistence decision SHA-256 is malformed")
    raw = decision_path.read_bytes()
    _require(0 < len(raw) <= MAX_DECISION_BYTES,
             "coexistence decision byte count is outside the limit")
    _require(_digest(raw) == decision_sha,
             "coexistence decision SHA-256 differs")
    try:
        decision = json.loads(raw.decode("utf-8"))
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise CoexistenceEvidenceError(
            "coexistence decision is not valid UTF-8 JSON: %s" % exc) from exc
    _require(isinstance(decision, dict)
             and set(decision) == set(DECISION_KEYS)
             and decision.get("schema") == DECISION_SCHEMA,
             "coexistence decision schema or fields differ")

    job_name = decision["other_mainline_job_name"]
    user_verbatim = decision["user_coexistence_decision_verbatim"]
    reply_sha = decision["other_mainline_reply_sha256"]
    _require(_valid_text(job_name, MAX_JOB_NAME_CHARS)
             and "\n" not in job_name and "\r" not in job_name,
             "other-mainline job name is invalid")
    _require(_valid_text(user_verbatim, MAX_USER_DECISION_CHARS),
             "user coexistence decision verbatim is invalid")
    _require(isinstance(reply_sha, str)
             and SHA256.fullmatch(reply_sha) is not None,
             "other-mainline reply SHA-256 is malformed")
    _require(approval["coexistence_other_mainline_job_name"] == job_name,
             "approval and decision job names differ")
    _require(approval["coexistence_user_decision_verbatim"] == user_verbatim,
             "approval and decision user verbatim differ")
    _require(approval["coexistence_other_mainline_reply_sha256"] == reply_sha,
             "approval and decision reply SHA-256 values differ")
    return decision

