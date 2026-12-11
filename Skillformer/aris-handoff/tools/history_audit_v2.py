#!/usr/bin/env python3
"""Local, read-only history audit, version 2 (plan: history_audit/HISTORY_AUDIT_PLAN_*_v8.md, section 16).

Version 2 adds two things to version 1 (amendment decisions A2 and A3):
* zlib-compressed bytes inside a pickle (for example the rows of the scenario
  cache) are inflated and, when they hold a pickle, scanned with pickletools
  like any other pickle; nothing is deserialised.  A compressed row is
  ordered by its first 16-hex token under the key ``token`` or
  ``scenario_token``;
* ``mini-map`` reads the ``token`` primary-key column of every nuPlan token
  table except ``category`` (not only ``lidar_pc``) so that identifiers such
  as track tokens can be linked to their log;
* ``grade`` treats a container listed in ``mini_proven_if_all_rows_map`` as
  derived from the mini root only if it was read completely and every one of
  its row tokens maps through ``lidar_pc`` to a mini parent, and records the
  causes of every U flag.

Three modes, each run only after its own approval, all driven by one frozen
config file whose SHA-256 must be passed on the command line:

* ``scan``  (H1): walk the project tree on the filesystem, find parent-log
  identifiers in every path segment, in readable content and inside binary and
  archive containers without deserialising anything, export code and
  configuration for the provenance read, and write identifier hits with their
  context.  Numeric values and content snippets are never written.
* ``mini-map`` (H2): link 16-hex tokens and unique 12-hex prefixes to parent
  logs through the local nuPlan-mini DBs, reading only the ``token`` columns
  listed in MINI_TOKEN_TABLES and ``log.logfile`` under a column authorizer.
* ``grade`` (H3): combine hits, the token map and the frozen rules into
  per-parent exposure levels, controls and role summaries.

Standard library only.  The tool writes nothing outside the given new output
directory and never follows a symbolic link out of the scanned tree.
"""

from __future__ import annotations

import argparse
import ast
import bz2
import csv
from fnmatch import fnmatch
import gzip
import hashlib
import io
import json
import lzma
import os
from pathlib import Path, PurePosixPath
import pickletools
import re
import sqlite3
import stat
import struct
import subprocess
import sys
import tarfile
import time
import zlib
from collections import Counter
from typing import Any, Callable, Iterable, Mapping, Sequence
from urllib.parse import quote
import zipfile


TOOL_ID = "skillformer_history_audit_v2"
CONTRACT_ID = "SF-OBS-BOUNDARY-20261026-v1"

# ---------------------------------------------------------------------------
# Identifier forms (plan 3 B, 12.4)

LOG_CORE = r"20[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]{2}"
LOG_RE = re.compile(r"(?<![0-9])(" + LOG_CORE + r")(?![0-9])")
LOG_SCAN_RE = re.compile("(" + LOG_CORE + ")")  # fixed-width storage: names may be concatenated
SHARD_RE = re.compile("(" + LOG_CORE + r")_[0-9]{5}_[0-9]{5}")
TOK16_RE = re.compile(r"(?<![0-9a-f])([0-9a-f]{16})(?![0-9a-f])")
TOK12_RE = re.compile(r"(?<![0-9a-f])([0-9a-f]{12})(?![0-9a-f])")
HEX_RUN_RE = re.compile(r"[0-9a-f]{32,}")
INDEX_RE = re.compile(r"(?:^|[^0-9a-z])index[_-]?([0-9]{1,6})(?![0-9])", re.IGNORECASE)
# Decimals (plan 13.2): sentence-final "0.41.", units "1.23m", "ade_0.31", ".41"; not versions, dates or IPs.
DECIMAL_RE = re.compile(r"(?<![0-9.])[-+]?(?:[0-9]*\.[0-9]+(?:[eE][-+]?[0-9]+)?|[0-9]+[eE][-+]?[0-9]+)(?!\.?[0-9])")
DECIMAL_FULL_RE = re.compile(r"^\s*[-+]?(?:[0-9]*\.[0-9]+(?:[eE][-+]?[0-9]+)?|[0-9]+[eE][-+]?[0-9]+)\s*$")
ABS_PATH_RE = re.compile(r"(?<![\w.])((?:/home|/mnt|/data|/media|/opt|/srv|/tmp|~)/[^\s'\"`,;)\]}]+)")
REL_PATH_RE = re.compile(r"(?<![\w/.])(\.\./[^\s'\"`,;)\]}]+)")

MEDIA_EXT = {".png", ".jpg", ".jpeg", ".gif", ".mp4", ".avi", ".webm", ".svg", ".mov", ".bmp", ".tif", ".tiff"}
CODE_EXT = {".py", ".sh", ".pyc"}
ASSET_EXT = {".pt", ".pth", ".ckpt"}
PICKLE_EXT = {".pkl", ".pickle", ".p", ".joblib"}
PROSE_EXT = {".md", ".txt", ".log", ".rst", ".out"}
TEXT_STRUCT_EXT = {".json", ".jsonl", ".ipynb", ".csv", ".tsv", ".yaml", ".yml"}
# Numeric fields whose key matches one of these are metadata, not metrics (plan 11.2).
METADATA_KEYS = re.compile(
    r"^(timestamp.*|.*_us|.*_ns|iteration|index|idx|count|n_.*|num_.*|frames|size.*|.*_bytes|offset|start.*|end.*|duration.*|seed|version|epoch)$",
    re.IGNORECASE,
)
START_END_KEYS = re.compile(r"^(start|end)", re.IGNORECASE)
ID_FIELD_KEYS = re.compile(r"(token|scenario|scene|log|parent|recording)", re.IGNORECASE)
KEY_LIKE = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]{0,63}$")
DTYPE_RE = re.compile(r"^[<>|=]?(?:[biufcmMOSUV][0-9]+|float(?:16|32|64)|int(?:8|16|32|64)|uint(?:8|16|32|64)|bool|complex(?:64|128))$")
NUMPY_STRINGS = {
    "_reconstruct", "ndarray", "dtype", "numpy", "scalar", "_frombuffer", "frombuffer", "_rebuild_tensor_v2", "_rebuild_parameter",
    "OrderedDict", "collections", "builtins", "__builtin__", "copyreg", "_reconstructor", "object", "__main__", "encode", "_codecs",
    "latin1", "bytes", "list", "dict", "tuple", "set", "frozenset", "slice", "complex", "Tensor", "Parameter", "C", "F",
}
ENTRY_CALLS = re.compile(
    r"\b(fit|train|trainer\.fit|torch\.save|pickle\.dump|np\.savez?|savefig|imwrite|to_csv|json\.dump|VideoWriter|mimsave|mimwrite|write_videofile|"
    r"animation\.save|anim\.save)\s*\(")
ENTRY_DATA = re.compile(r"(\.pkl|\.db|\.npz|nuplan|data_root|dataset|cache)", re.IGNORECASE)
STEP_A_FILES = (
    "train_VAE.py", "train_wf.py", "utils/dataset.py", "nuplan_data_processor.py", "Wayformer/wf_dataset.py",
    "mini_training_assets_v1/reference.json", "mini_training_assets_v1/VALIDATION.json", "mini_training_assets_v1/exclusions.json",
    "mini_training_assets_v1/DESIGN.md", "confirmation_audit_v1/caches.py", "analysis/check_cache_mapping.py",
    "selector_prototype_v1/audit_local_split.py", "search_token.py", "check_ordering_existing.py",
    "visualize_scene_skill_video.py", "visualize_rolling_scene_video.py", "config/wayformer.1.json",
)
STEP_A_GLOBS = ("pth/*_loss.csv", "output/*/version_*/hparams.yaml", "output/*/version_*/*.yaml")

E3_PATH_CONTEXTS = {"result_path", "media_path", "git_result_path", "archive_member_path", "index_media"}
E3_CONTENT_CONTEXTS = {"struct_metric"}
E3_UNPARSED_CONTEXTS = {"unparsed_result"}
E3_CONTEXTS = E3_PATH_CONTEXTS | E3_CONTENT_CONTEXTS | E3_UNPARSED_CONTEXTS
E2_CONTEXTS = {"aggregate_metric"}
LEVEL_ORDER = {"E0": 0, "E1": 1, "E2": 2, "E3": 3}
MAX_NODES = 20_000_000
MAX_HITS_PER_FILE = 2_000_000
MAX_OPCODES = 50_000_000
MAX_NPY_HEADER = 65_536
MAX_ARCHIVE_DEPTH = 2
EXEMPT_KEYS: dict[str, int] = {}  # numeric keys exempted by start*/end* (plan 12.8), digit-masked names
TOOL_SHA256: str | None = None  # set by main() from --tool-sha256 before any work (plan 4 runs the script via stdin)
# Written into grade_summary.json so the report cannot omit them (plan 13.4, reviews 034 and 035).
DISCLOSED_LIMITATIONS = (
    "Raw 8-byte binary tokens are not recognised (13.4).",
    "Only the index<N> form of a sequence number is recognised in file names (13.4).",
    "UUID-like path segments may produce U (13.4).",
    "Tokens in text, raw bytes and unparsed content are not ID fields and never raise U (13.4, 11.2).",
    "Inside pickles, token-keyed dicts and pandas column or index names are not ID fields and never raise U.",
    "Numbers written with units inside JSON or CSV strings (for example '0.31m') are not counted as numbers.",
    "Strict-side false positives: short hex runs read as scientific decimals, a pandas integer index column counted as a metric,"
    " and key names containing 'log' treated as ID fields.",
    "Numbers are never tokens (12.4): digit-only hex runs are always rejected; runs of digits with one 'e' are rejected"
    " in a numeric context (after 'digit.', before an exponent, or standalone with a 1-3 digit exponent, which includes"
    " a whole JSON, CSV or pickle string or key); after 'digit.', digits plus one letter a-f are rejected. Measured loss"
    " of random identifiers (review 036): about 0.073 % of 16-hex tokens and 0.46 % of 12-hex values stored as whole"
    " strings or keys, 0.056 % and 0.35 % in paths, 0.141 % of 16-hex chunks in fixed-width or binary storage.",
    "Hex-looking digits of numbers written in unusual forms (float bits as hex such as '3fd5555555555555', C '%a'"
    " floats with a trimmed mantissa, integer literals with a type suffix) can still be read as tokens; Python and numpy"
    " never write these forms.",
    "Inside pickles, an array object stored once under a metadata key and fetched again from the memo under a metric key"
    " is not counted as a metric.",
    "A JSON document that needs more than 20 million walker visits (about 40-85 MB depending on shape; integer pairs"
    " under a metadata key reach it near 42 MB) is recorded as unparsed and graded strictly (E3-unparsed when the raw"
    " bytes hold IDs); such files, and archives with such a member, are listed in grade_summary.json as"
    " structural_bound_files.",
    "Different tokens of one log are only known to share a parent after the mini map (H2), so a list of them beside a"
    " scalar metric stays E2 (aggregate_metric) at scan time.",
    "Exempt start*/end* key names are recorded digit-masked; a CSV first row read as a header can add data cells to that list.",
    "The E2 file is produced at Step A after H1; its SHA-256 is recorded in the grade provenance, not pinned in the config.",
    "Version 2: compressed pickles inside pickles are read up to two levels deep and up to 256 MiB per payload and 2 GiB per file;"
    " a larger file is recorded as unparsed and graded strictly.",
    "Version 2: the mini map reads the token column of lidar_pc, log, track, scene, lidar_box, ego_pose, lidar, camera, image,"
    " scenario_tag and traffic_light_status; category tokens are shared by all logs and are not read.",
    "Version 2: a container listed in mini_proven_if_all_rows_map counts as derived from the mini root only when it was read completely"
    " and every row token maps through lidar_pc to a mini parent; otherwise its candidate set stays all parents in scope.",
    "Inside pickles a key-like string in a list (for example 'ego' at the head of a cache row's agent list) is taken as the"
    " nearest key, so the tokens after it are not ID fields and never raise U; mapped ones still raise levels.",
)


def _tool_sha256() -> str:
    """The SHA-256 declared to main(), or the module file's own hash when imported (tests)."""
    if TOOL_SHA256 is not None:
        return TOOL_SHA256
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


class AuditError(RuntimeError):
    """Safety, budget or deadline failure; aborts the whole run."""


class ItemBound(Exception):
    """A single file exceeds a structural bound; recorded per file (plan 12.3)."""


def _deadline_check(deadline: float | None) -> None:
    if deadline is not None and time.monotonic() >= deadline:
        raise AuditError("deadline reached")


NUMERIC_HEX_RE = re.compile(r"[0-9]*e[0-9]*")
EXPONENT_RE = re.compile(r"[-+]?[0-9]")
STANDALONE_EXP_RE = re.compile(r"[0-9]+e[0-9]{1,3}")
WORD_CHARS = set("abcdefghijklmnopqrstuvwxyz0123456789_.")


def _numeric_literal(lowered: str, start: int, end: int, value: str) -> bool:
    """True when a hex-looking match is a number or part of one (plan 12.4).

    Digit-only runs are always numbers.  A run of digits with one 'e' is a
    number only in a numeric context: right after 'digit.' (a fraction), ending
    in 'e' right before an exponent ('...e-05'), or standalone with a 1-3 digit
    exponent ('12345678901234e5').  Right after 'digit.', digits followed by one
    letter a-f are a fraction with a type suffix ('0.333333333333333d').  Any
    other run with a letter a-f is a token.
    """
    if value.isdigit():
        return True
    fraction = start >= 2 and lowered[start - 1] == "." and lowered[start - 2].isdigit()
    if fraction and value[:-1].isdigit():  # '0.123456789012345f': digits of a fraction with a type suffix
        return True
    if not NUMERIC_HEX_RE.fullmatch(value):
        return False
    if fraction:
        return True
    if value.endswith("e") and EXPONENT_RE.match(lowered, end):
        return True
    before = lowered[start - 1] if start else " "
    after = lowered[end] if end < len(lowered) else " "
    return bool(STANDALONE_EXP_RE.fullmatch(value)) and before not in WORD_CHARS and after not in WORD_CHARS


def _hex_matches(lowered: str) -> list[tuple[str, int, int, str]]:
    found = []
    for kind, pattern in (("tok16", TOK16_RE), ("tok12", TOK12_RE)):
        for match in pattern.finditer(lowered):
            if not _numeric_literal(lowered, match.start(1), match.end(1), match.group(1)):
                found.append((kind, match.start(1), match.end(1), match.group(1)))
    return found


def find_ids(text: str, *, fixed: bool = False) -> list[tuple[str, str]]:
    """Identifier occurrences as (kind, value).

    Numbers are never tokens (plan 12.4): digit-only runs and hex-looking
    pieces of decimal or scientific literals are rejected.  With ``fixed``
    (fixed-width or binary storage) log names may be concatenated and hex runs
    whose length is a multiple of 16 are split into tokens.
    """
    found: list[tuple[str, str]] = [("shard", match.group(0)) for match in SHARD_RE.finditer(text)]
    found.extend(("log", match.group(1)) for match in (LOG_SCAN_RE if fixed else LOG_RE).finditer(text))
    lowered = text.lower()
    found.extend((kind, value) for kind, _start, _end, value in _hex_matches(lowered))
    if fixed:
        for run in HEX_RUN_RE.findall(lowered):
            if len(run) % 16 == 0:
                found.extend(("tok16", run[i:i + 16]) for i in range(0, len(run), 16)
                             if not (run[i:i + 16].isdigit() or NUMERIC_HEX_RE.fullmatch(run[i:i + 16])))
    return found


def raw_ids(data: bytes) -> list[tuple[str, str]]:
    """Fallback for raw bytes: latin-1 view plus UTF-32LE at all four alignments, fixed-width rules."""
    found = find_ids(data.decode("latin-1"), fixed=True)
    for offset in range(4):
        chunk = data[offset:]
        chunk = chunk[: len(chunk) - len(chunk) % 4]
        found.extend(find_ids(chunk.decode("utf-32-le", "ignore"), fixed=True))
    return found


def path_ids(relative: str) -> list[tuple[str, str]]:
    """Identifiers in each path segment, including integer indexes."""
    found: list[tuple[str, str]] = []
    for segment in PurePosixPath(relative).parts:
        found.extend(find_ids(segment))
        found.extend(("index", match.group(1)) for match in INDEX_RE.finditer(segment))
    return found


def parent_of(kind: str, value: str) -> str | None:
    if kind == "log":
        return value
    if kind == "shard":
        match = LOG_SCAN_RE.match(value)
        return match.group(1) if match else None
    return None


def strip_ids(text: str) -> str:
    """The text with every identifier replaced by a space (so their digits never count as numbers).

    Only accepted identifiers are removed; hex-looking parts of numbers stay, so the number is still seen.
    """
    text = HEX_RUN_RE.sub(lambda m: m.group(0) if m.group(0).isdigit() or NUMERIC_HEX_RE.fullmatch(m.group(0)) else " ",
                          LOG_SCAN_RE.sub(" ", SHARD_RE.sub(" ", text)).lower())  # long digit runs stay numbers
    chars = list(text)
    for _kind, start, end, _value in _hex_matches(text):
        chars[start:end] = " " * (end - start)
    return "".join(chars)


def line_has_metric(line: str) -> bool:
    """A decimal or scientific number on the line once identifiers are removed (plan 12.1, 13.2)."""
    return bool(DECIMAL_RE.search(strip_ids(line)))


def mask_digits(text: str) -> str:
    return re.sub(r"[0-9]", "#", text)


# ---------------------------------------------------------------------------
# Structured text (plan 11.1, 11.2, 12.1, 12.2, 13.1, 13.2)


def _is_number(value: Any) -> bool:
    if isinstance(value, bool):
        return False
    if isinstance(value, (int, float)):
        return True
    # Numbers stored as strings count (13.2); a string that holds an identifier never does (review 036).
    return isinstance(value, str) and len(value) < 64 and bool(DECIMAL_FULL_RE.match(value)) and not find_ids(value)


def _metric_key(key: Any) -> bool:
    if METADATA_KEYS.match(str(key)):
        if START_END_KEYS.match(str(key)):
            name = mask_digits(str(key))[:64]
            EXEMPT_KEYS[name] = EXEMPT_KEYS.get(name, 0) + 1
        return False
    return True


def _id_key(key: Any) -> bool:
    return key is not None and bool(ID_FIELD_KEYS.search(str(key)))


def _index_keyed(node: Any) -> bool:
    """A dict keyed "0", "1", ... (for example pandas Series.to_dict()); its values count as list items."""
    return isinstance(node, dict) and bool(node) and all(isinstance(k, str) and k.isdigit() for k in node)


class _Walker:
    def __init__(self, deadline: float | None):
        self.deadline = deadline
        self.nodes = 0
        self.cache: dict[tuple, Any] = {}

    def tick(self) -> None:
        self.nodes += 1
        if self.nodes > MAX_NODES:
            raise ItemBound("structured document exceeds the node bound")
        if self.nodes % 65536 == 0:
            _deadline_check(self.deadline)

    def _search(self, node: Any, key: Any, *, need_list: bool) -> bool:
        stack = [(node, key, False)]
        while stack:
            current, nearest, in_list = stack.pop()
            self.tick()
            if _is_number(current):
                if _metric_key(nearest) and (in_list or not need_list):
                    return True
            elif isinstance(current, dict):
                if _index_keyed(current):
                    stack.extend((value, nearest, True) for value in current.values())
                else:
                    stack.extend((value, child, False) for child, value in current.items())
            elif isinstance(current, list):
                stack.extend((value, nearest, True) for value in current)
        return False

    @staticmethod
    def _memo(kind: str, node: Any, key: Any) -> tuple:
        return (kind, id(node), key if isinstance(node, list) or _index_keyed(node) else None)

    def stats(self, node: Any, key: Any = None) -> tuple[int, int, Counter]:
        """(metric numbers, metric numbers directly inside lists, Counter of lengths of lists holding a metric) below ``node``.

        One linear pass per node, ticking per container; ``key`` is the nearest key.
        """
        memo = self._memo("s", node, key)
        if memo in self.cache:
            return self.cache[memo]
        count = in_list = 0
        lengths: Counter = Counter()
        stack: list[tuple] = [(False, node, key, False)]
        while stack:
            entry = stack.pop()
            if entry[0]:  # leaving a list: (True, length, count on entry)
                if count > entry[2]:
                    lengths[entry[1]] += 1
                continue
            _leaving, current, nearest, inside = entry
            if isinstance(current, (dict, list)):
                self.tick()
                if isinstance(current, list) or _index_keyed(current):
                    stack.append((True, len(current), count))
                    metric_key: bool | None = None
                    for value in (current.values() if isinstance(current, dict) else current):
                        if isinstance(value, (dict, list)):
                            stack.append((False, value, nearest, True))
                        elif _is_number(value):
                            if metric_key is None:
                                metric_key = _metric_key(nearest)
                            if metric_key:
                                count += 1
                                in_list += 1
                else:
                    for child, value in current.items():
                        if isinstance(value, (dict, list)):
                            stack.append((False, value, child, False))
                        elif _is_number(value) and _metric_key(child):
                            count += 1
            elif _is_number(current) and _metric_key(nearest):
                count += 1
                in_list += inside
        self.cache[memo] = (count, in_list, lengths)
        return self.cache[memo]

    def _without(self, node: Any, key: Any, exclude: tuple[Any, Any]) -> tuple[int, int, Counter]:
        """stats(node) with the subtree ``exclude`` = (list, its key) left out."""
        total, part = self.stats(node, key), self.stats(*exclude)
        return total[0] - part[0], total[1] - part[1], total[2] - part[2]

    def metric(self, node: Any, key: Any = None, exclude: tuple[Any, Any] | None = None) -> bool:
        """A non-metadata number anywhere below ``node``; ``key`` is the nearest key."""
        if _is_number(node):
            return _metric_key(key)
        if not isinstance(node, (dict, list)):
            return False
        if exclude is not None:
            return self._without(node, key, exclude)[0] > 0
        memo = self._memo("m", node, key)
        if memo not in self.cache:
            self.cache[memo] = self._search(node, key, need_list=False)
        return self.cache[memo]

    def metric_in_list(self, node: Any, key: Any = None, exclude: tuple[Any, Any] | None = None) -> bool:
        """A non-metadata number inside some list (or index-keyed dict) below ``node``: a non-scalar metric."""
        if exclude is not None:
            return self._without(node, key, exclude)[1] > 0
        memo = self._memo("l", node, key)
        if memo not in self.cache:
            self.cache[memo] = self._search(node, key, need_list=True)
        return self.cache[memo]

    def metric_lengths(self, node: Any, key: Any = None, exclude: tuple[Any, Any] | None = None) -> set[int]:
        """Lengths of the lists (and index-keyed dicts) below ``node`` that hold a non-metadata number."""
        lengths = self._without(node, key, exclude)[2] if exclude is not None else self.stats(node, key)[2]
        return {length for length, number in lengths.items() if number > 0}

    def _identities(self, node: Any) -> set[tuple[str, str]]:
        """The identifiers in keys and strings below ``node``; log and shard names both count as their log."""
        found: set[tuple[str, str]] = set()
        stack = [node]
        while stack:
            current = stack.pop()
            texts: list[str] = []
            if isinstance(current, str):
                texts = [current]
            elif isinstance(current, dict):
                self.tick()
                texts = [str(child) for child in current]
                stack.extend(current.values())
            elif isinstance(current, list):
                self.tick()
                stack.extend(current)
            for text in texts:
                for kind, value in find_ids(text):
                    parent = parent_of(kind, value)
                    found.add(("log", parent) if parent is not None else (kind, value))
        return found

    def id_elements(self, node: list) -> int:
        """How many things the list ``node`` identifies (plans 12.2, 14.2): 0 when no element holds an ID; 1 when
        every element that holds one shares an ID (the same token, or the same log, shard names counting as their
        log); otherwise 2."""
        memo = ("ide", id(node), None)
        if memo not in self.cache:
            common: set[tuple[str, str]] | None = None
            flags: list[bool] = []
            for item in node:
                ids = self._identities(item)
                flags.append(bool(ids))
                if ids:
                    common = ids if common is None else common & ids
                    if not common:
                        break
            self.cache[memo] = 0 if common is None else (1 if common else 2)
            self.cache[("flags", id(node), None)] = flags  # complete whenever the list identifies at most one thing
        return self.cache[memo]

    def id_flags(self, node: list) -> list[bool]:
        """For a list that identifies at most one thing: whether each element holds an ID."""
        self.id_elements(node)
        return self.cache[("flags", id(node), None)]


def _id_strings(node: Any) -> list[str] | None:
    """The strings of a list whose non-null leaves (any depth) are all strings, or None for any other node."""
    if not isinstance(node, list) or not node:
        return None
    strings: list[str] = []
    stack = [node]
    while stack:
        current = stack.pop()
        if isinstance(current, list):
            stack.extend(current)
        elif isinstance(current, str):
            strings.append(current)
        elif current is not None:
            return None
    return strings or None


def json_hits(document: Any, deadline: float | None = None) -> list[tuple[str, str, str, bool]]:
    """(kind, value, context, id_field) for a parsed JSON document.

    Record scope (plan 13.1): an ID's record is the outermost object reached
    from the object holding it through parent objects, without crossing a list.
    struct_metric: a non-metadata number anywhere in the record, or in the value
    of an ID key, or in the same row array.

    ID lists (12.2, 13.2, 14.2): a list of two or more elements that
    identifies two or more things (elements that hold an ID and share none),
    whatever the elements are (strings, nulls, objects, nested lists), is
    struct_metric when an equal-length list (or index-keyed dict) with numbers
    sits in its record or its enclosing list, or when those hold any non-scalar
    metric; aggregate_metric (E2) when their metrics are scalars only;
    otherwise id_list.  For such a list of objects or nested lists the list
    itself is left out of these checks, so a metric inside one element never
    reaches another element's ID (13.1).  A list that identifies one thing
    (every element holding an ID shares one; shard names count as their log) is
    struct_metric when any metric sits beside the list or in one of its
    elements that holds no ID (14.1); the elements that hold the ID are left
    out, so a nested record list inside them stays isolated (13.1).  An ID gets
    the higher of its own record's context and that of each enclosing list.
    Strings holding an ID are never numbers.  Values are inspected for type
    only and never returned.
    """
    walker = _Walker(deadline)
    hits: list[tuple[str, str, str, bool]] = []

    def id_list_context(id_elements: int, length: int, scopes: Sequence[tuple[Any, Any]], exclude: tuple[Any, Any] | None = None) -> str:
        """12.2/13.2 for a list of ``length`` elements that identifies ``id_elements`` things (0, 1 or 2 = two or more)."""
        scopes = [(scope, key) for scope, key in scopes if scope is not None]
        if id_elements >= 2 and length >= 2:
            if any(length in walker.metric_lengths(scope, key, exclude) or walker.metric_in_list(scope, key, exclude) for scope, key in scopes):
                return "struct_metric"
            return "aggregate_metric" if any(walker.metric(scope, key, exclude) for scope, key in scopes) else "id_list"
        return "struct_metric" if any(walker.metric(scope, key, exclude) for scope, key in scopes) else "id_list"

    rank = {"id_list": 0, "aggregate_metric": 1, "struct_metric": 2}
    list_context: dict[int, str] = {}

    def enclosing_list_context(id_list: list, list_key: Any, scopes: Sequence[tuple[Any, Any]]) -> str:
        things = walker.id_elements(id_list)
        if things >= 2 and len(id_list) >= 2:
            return id_list_context(things, len(id_list), scopes, (id_list, list_key))
        # one thing (14.1, 14.2): a metric beside the list, or in an element of it that holds no ID, belongs to it
        if any(walker.metric(scope, key, (id_list, list_key)) for scope, key in scopes if scope is not None):
            return "struct_metric"
        if any(walker.metric(item, list_key) for item, has_id in zip(id_list, walker.id_flags(id_list)) if not has_id):
            return "struct_metric"
        return "id_list"

    def raised(context: str, lists: Any) -> str:
        """The higher of ``context`` and the ID-list context of each enclosing list (innermost first)."""
        while lists is not None and context != "struct_metric":
            id_list, list_key, scopes, lists = lists
            if id(id_list) not in list_context:
                list_context[id(id_list)] = enclosing_list_context(id_list, list_key, scopes)
            if rank[list_context[id(id_list)]] > rank[context]:
                context = list_context[id(id_list)]
        return context

    # node, nearest key, record, enclosing lists (linked: list, its key, its scopes, outer links), enclosing list
    stack: list[tuple[Any, Any, Any, Any, Any]] = [(document, None, None, None, None)]
    while stack:
        node, key, record, lists, enclosing = stack.pop()
        walker.tick()
        if isinstance(node, dict):
            rec = record if record is not None else node
            rec_metric: bool | None = None
            positional = _index_keyed(node)  # "0", "1", ...: values take this dict's own key, as list items do
            for child, value in node.items():
                near = key if positional else child
                key_ids = find_ids(str(child))
                if key_ids:
                    if rec_metric is None:
                        rec_metric = walker.metric(rec)
                    context = raised("struct_metric" if (walker.metric(value, near) or rec_metric) else "id_list", lists)
                    hits.extend((kind, val, context, True) for kind, val in key_ids)
                if isinstance(value, str):
                    ids = find_ids(value)
                    if ids:
                        if rec_metric is None:
                            rec_metric = walker.metric(rec)
                        context = raised("struct_metric" if rec_metric else "id_list", lists)
                        hits.extend((kind, val, context, _id_key(near)) for kind, val in ids)
                    continue
                strings = _id_strings(value)
                if strings is not None:
                    ids = [(kind, val) for item in strings for kind, val in find_ids(item)]
                    if ids:
                        context = raised(id_list_context(walker.id_elements(value), len(value), [(rec, None)]), lists)
                        hits.extend((kind, val, context, _id_key(near)) for kind, val in ids)
                    continue
                if isinstance(value, (dict, list)):
                    stack.append((value, near, rec, lists, None))
        elif isinstance(node, list):
            inner = (node, key, ((record, None), (enclosing, key)), lists)  # this list, for the IDs inside it
            direct = [(kind, val) for item in node if isinstance(item, str) for kind, val in find_ids(item)]
            if direct:
                row_metric = any(walker.metric(item, key) for item in node if not (isinstance(item, str) and find_ids(item)))
                context = "struct_metric" if row_metric else id_list_context(1, 1, [(record, None)])
                if context != "struct_metric" and record is not None and walker.metric_in_list(record):
                    context = "struct_metric"
                context = raised(context, inner)
                hits.extend((kind, val, context, _id_key(key)) for kind, val in direct)
            for item in node:
                strings = _id_strings(item)
                if strings is not None:
                    ids = [(kind, val) for text in strings for kind, val in find_ids(text)]
                    if ids:
                        context = raised(id_list_context(walker.id_elements(item), len(item), [(node, key), (record, None)]), inner)
                        hits.extend((kind, val, context, _id_key(key)) for kind, val in ids)
                    continue
                if isinstance(item, dict):
                    stack.append((item, key, None, inner, None))  # objects inside a list start their own record (13.1)
                elif isinstance(item, list):
                    stack.append((item, key, record, inner, node))
        if len(hits) > MAX_HITS_PER_FILE:
            raise ItemBound("document exceeds the identifier bound")
    return hits


def _numeric_cell(cell: str) -> bool:
    try:
        float(cell)
        return cell.strip() != ""
    except ValueError:
        return False


def csv_hits(text: str, deadline: float | None = None) -> list[tuple[str, str, str, bool]]:
    """Rows: struct_metric if a row has a numeric value in a non-metadata column; headerless files are all data (13.2)."""
    try:
        delimiter = csv.Sniffer().sniff(text[:65536], delimiters=",;\t|").delimiter
    except csv.Error:
        delimiter = ","
    rows = []
    for index, row in enumerate(csv.reader(io.StringIO(text), delimiter=delimiter)):
        if index > MAX_NODES:
            raise ItemBound("CSV exceeds the row bound")
        if index % 65536 == 0:
            _deadline_check(deadline)
        rows.append(row)
    if not rows:
        return []
    first = rows[0]
    if any(_numeric_cell(cell) for cell in first):
        return _csv_reading(rows, headerless=True, deadline=deadline)
    if any(find_ids(cell) for cell in first):
        # IDs in the first row: it may be a wide header (tokens as columns) or data; keep both readings,
        # grading then takes the stricter context for every identifier (plan 13.2)
        return _csv_reading(rows, headerless=False, deadline=deadline) + _csv_reading(rows, headerless=True, deadline=deadline)
    return _csv_reading(rows, headerless=False, deadline=deadline)


def _csv_reading(rows: list[list[str]], *, headerless: bool, deadline: float | None) -> list[tuple[str, str, str, bool]]:
    first = rows[0]
    header = [f"col{i}" for i in range(len(first))] if headerless else first
    body = rows if headerless else rows[1:]
    hits: list[tuple[str, str, str, bool]] = []
    if not headerless:
        for position, cell in enumerate(header):
            column_numeric = any(position < len(row) and _numeric_cell(row[position]) and not find_ids(row[position]) for row in body)
            hits.extend((kind, val, "struct_metric" if column_numeric else "id_list", True) for kind, val in find_ids(cell))
    for index, row in enumerate(body):
        if index % 65536 == 0:
            _deadline_check(deadline)
        metric = any(_numeric_cell(cell) and not find_ids(cell) and _metric_key(header[p] if p < len(header) else f"col{p}")
                     and not find_ids(header[p] if p < len(header) else "") for p, cell in enumerate(row))
        for position, cell in enumerate(row):
            column = header[position] if position < len(header) else ""
            hits.extend((kind, val, "struct_metric" if metric else "id_list", _id_key(column)) for kind, val in find_ids(cell))
        if len(hits) > MAX_HITS_PER_FILE:
            raise ItemBound("CSV exceeds the identifier bound")
    return hits


def text_line_hits(text: str, deadline: float | None = None) -> list[tuple[str, str, str, bool]]:
    """Result-role text: an ID and a decimal on the same line is struct_metric (plan 12.1, 13.2)."""
    hits: list[tuple[str, str, str, bool]] = []
    for number, line in enumerate(text.splitlines()):
        if number % 65536 == 0:
            _deadline_check(deadline)
        ids = find_ids(line)
        if ids:
            context = "struct_metric" if line_has_metric(line) else "id_list"
            hits.extend((kind, val, context, False) for kind, val in ids)
            if len(hits) > MAX_HITS_PER_FILE:
                raise ItemBound("text exceeds the identifier bound")
    return hits


def notebook_hits(document: Any, deadline: float | None = None) -> list[tuple[str, str, str, bool]]:
    strings: list[str] = []
    stack = [document]
    while stack:
        node = stack.pop()
        if isinstance(node, str):
            strings.append(node)
        elif isinstance(node, dict):
            stack.extend(node.values())
        elif isinstance(node, list):
            stack.extend(node)
    return text_line_hits("\n".join(strings), deadline)


def decode_text(data: bytes) -> str | None:
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        try:
            return data.decode("utf-16")
        except UnicodeDecodeError:
            return None
    sample = data[:4096]
    if len(sample) >= 8:  # UTF-16 without BOM (13.3): mostly NUL at odd or even byte positions
        odd, even = sample[1::2].count(0), sample[0::2].count(0)
        for encoding, nul in (("utf-16-le", odd), ("utf-16-be", even)):
            if nul > 0.4 * (len(sample) // 2):
                try:
                    return data.decode(encoding)
                except UnicodeDecodeError:
                    break
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return None


# ---------------------------------------------------------------------------
# Binary containers, never deserialised (plan 3 C, 12.7, 13.3)


def _dtype_numeric(dtype: str | None) -> bool:
    """Numeric array dtypes count as metrics; booleans do not."""
    if not dtype:
        return False
    core = dtype.lstrip("<>|=")
    if core in ("b1", "?") or core.startswith("bool"):
        return False
    return core[:1] in ("b", "i", "u", "f", "c") or core.startswith(("float", "int", "uint", "complex"))


def _dtype_width(dtype: str | None) -> tuple[str | None, int | None]:
    match = re.match(r"^[<>|=]?([US])([0-9]+)$", dtype or "")
    return (match.group(1), int(match.group(2))) if match else (None, None)


def fixed_width_text(text: str, width: int | None) -> list[tuple[str, str]]:
    if width:
        found: list[tuple[str, str]] = []
        for start in range(0, len(text), width):
            found.extend(find_ids(text[start:start + width].rstrip("\x00")))
        return found
    return find_ids(text, fixed=True)


def scan_payload(payload: bytes, dtypes: Sequence[str]) -> list[tuple[str, str]]:
    """Identifiers in one array or bytes payload given the dtype strings that describe it.

    A single numeric dtype is never decoded.  A structured record (several
    dtypes or a void dtype, plan 13.3) is scanned as raw bytes: latin-1 plus
    UTF-32 at all four alignments, because packed fields shift string offsets.
    """
    structured = len(set(dtypes)) > 1 or any(d.lstrip("<>|=").startswith("V") for d in dtypes)
    if structured:
        return raw_ids(payload)
    dtype = dtypes[0] if dtypes else None
    if _dtype_numeric(dtype):
        return []
    kind, width = _dtype_width(dtype)
    if kind == "U":
        return fixed_width_text(payload.decode("utf-32-le", "ignore"), width)
    if kind == "S":
        return fixed_width_text(payload.decode("latin-1"), width)
    return raw_ids(payload)


def _looks_binary(text: str) -> bool:
    return any(ord(ch) < 9 or 13 < ord(ch) < 32 or ord(ch) > 126 for ch in text[:256])


def _key_like(text: str) -> bool:
    return bool(KEY_LIKE.match(text)) and text not in NUMPY_STRINGS and not DTYPE_RE.match(text) and not find_ids(text)


PROTO01_START = set(b"(]}cNISVXKJFGIUBLPRT")
CODECS_ENCODE = "\x00global:_codecs.encode"  # memo marker for the global that carries bytes in protocols 0-2
ARRAY_GLOBALS = {"_reconstruct", "_frombuffer", "frombuffer", "scalar"}
ZLIB_HEADERS = {b"\x78\x01", b"\x78\x5e", b"\x78\x9c", b"\x78\xda"}
MAX_INFLATE_PAYLOAD = 256 * 1024 * 1024  # one compressed payload, inflated
MAX_INFLATE_FILE = 2 * 1024 * 1024 * 1024  # all compressed payloads of one file, inflated
MAX_NESTED_PICKLE = 2
ROW_KEYS = ("token", "scenario_token")


def _inflate(payload: bytes, budget: list[int]) -> bytes | None:
    """The inflated bytes of a complete zlib stream, or None when it is not one; bounded per payload and per file."""
    inflater = zlib.decompressobj()
    try:
        out = inflater.decompress(payload, MAX_INFLATE_PAYLOAD + 1)
    except zlib.error:
        return None
    if len(out) > MAX_INFLATE_PAYLOAD or inflater.unconsumed_tail:
        raise ItemBound("a compressed payload exceeds the inflate bound")
    if not inflater.eof:
        return None
    budget[0] += len(out)
    if budget[0] > MAX_INFLATE_FILE:
        raise ItemBound("the compressed payloads of one file exceed the inflate bound")
    return out
GLOBAL_MARK = "\x00global:"
DTYPE_MARK = "\x00dtype:"
BYTE_TEXT_OPS = {"STRING", "BINSTRING", "SHORT_BINSTRING"}  # Python 2 str: bytes carried as latin-1 text


def scan_pickle_bytes(data: bytes, *, deadline: float | None = None, max_pickles: int = 64, suffix_hint: bool = False,
                      scan_trailing: bool = True, depth: int = 0, inflated: list[int] | None = None, outer_key: str = "") -> dict[str, Any]:
    """Opcode-level scan; no object is constructed and nothing is imported or called.

    Returns hits (kind, value, id_field), ``id_order`` (the row order of 16-hex
    tokens in ID fields), ``numeric`` (a float or a numeric-dtype array or
    scalar under a non-metadata key or field) and the status.

    Each numpy array or scalar starts at its global (``_reconstruct``,
    ``_frombuffer``, ``scalar``; also when fetched again from the memo).  Its
    key is the dict key at that point; its dtype strings are collected from
    string arguments, from memoized dtype strings and from memoized dtype
    objects.  Payloads of ``_frombuffer`` (protocol 5, writable or read-only)
    and ``BYTEARRAY8`` wait for the dtypes that follow them; other payloads use
    the dtypes seen since the array started.  ``_codecs.encode`` strings are
    payloads (protocols 0-2).  Dtype strings and memoized dtype objects count
    only while an array is open: from its global to its payload, or for a
    deferred (protocol 5) payload until the 'C'/'F' order argument.  Appended pickles are scanned in turn; trailing
    bytes are raw-scanned unless ``scan_trailing`` is false (legacy torch storage).

    A bytes payload outside any array that is a complete zlib stream is
    inflated (bounded); if it holds a pickle, that pickle is scanned the same
    way (up to MAX_NESTED_PICKLE levels): its hits are kept with their own ID
    fields, its numeric flag counts, and its row token (the first 16-hex token
    under ``token`` or ``scenario_token``) enters ``id_order`` in place of its
    own order.  Other inflated bytes are raw-scanned.  A nested pickle starts
    from the key its payload sat under; a nested parse error, or a complete
    zlib stream beyond the nesting bound, makes the whole result unparsed.
    """
    hits: list[tuple[str, str, bool]] = []
    id_order: list[str] = []
    seen_id_tokens: set[str] = set()
    numeric = False
    status_parts: list[str] = []
    stream = io.BytesIO(data)
    opcodes = 0
    inflated = inflated if inflated is not None else [0]
    row_token: list[str] = []
    nested_rows = 0

    def record(found: Iterable[tuple[str, str]], id_field: bool, key: str = "", in_order: bool = True) -> None:
        for kind, value in found:
            hits.append((kind, value, id_field))
            if kind == "tok16" and not row_token and key in ROW_KEYS:
                row_token.append(value)
            if in_order and kind == "tok16" and id_field and value not in seen_id_tokens:
                seen_id_tokens.add(value)
                id_order.append(value)
        if len(hits) > MAX_HITS_PER_FILE:
            raise ItemBound("pickle exceeds the identifier bound")

    def nested(payload: bytes, key: str) -> bool:
        """Scan a compressed payload; True when it was a complete zlib stream."""
        nonlocal numeric, nested_rows
        inner = _inflate(payload, inflated)
        if inner is None:
            return False
        _deadline_check(deadline)
        if inner[:1] == b"\x80":
            result = scan_pickle_bytes(inner, deadline=deadline, depth=depth + 1, inflated=inflated, outer_key=key)
            record(((k, v) for k, v, _f in result["hits"] if not _f), False, in_order=False)
            record(((k, v) for k, v, _f in result["hits"] if _f), True, in_order=False)
            numeric = numeric or result["numeric"]
            if result.get("row_token"):
                record([("tok16", result["row_token"])], True)
                hits.pop()  # the row token is already among the nested hits
            nested_rows += 1
            if result["parse_failed"]:  # the inner cause stays visible at the outer level
                status_parts.append("nested_depth_exceeded" if "nested_depth_exceeded" in result["status"] else "nested_pickle_parse_error")
        else:
            record(raw_ids(inner), bool(ID_FIELD_KEYS.search(key)), in_order=False)
        return True

    def resolve(payload: bytes, dtypes: Sequence[str], key: str, fields: Sequence[tuple[str, str]]) -> None:
        nonlocal numeric
        structured = len(set(dtypes)) > 1 or any(d.lstrip("<>|=").startswith("V") for d in dtypes)
        if payload:
            if structured and fields:
                if any(_dtype_numeric(dtype) and _metric_key(name) for name, dtype in fields):
                    numeric = True
            elif any(_dtype_numeric(d) for d in dtypes) and _metric_key(key):
                numeric = True
        if not dtypes and payload[:2] in ZLIB_HEADERS:
            if depth < MAX_NESTED_PICKLE:
                if nested(payload, key):
                    return
            elif _inflate(payload, inflated) is not None:
                status_parts.append("nested_depth_exceeded")  # recorded and graded strictly (12.3); scanned as stored
        record(scan_payload(payload, list(dtypes)), bool(ID_FIELD_KEYS.search(key)) or any(_id_key(n) for n, _d in fields))

    for number in range(max_pickles):
        start = stream.tell()
        if start >= len(data):
            break
        first = data[start]
        if not (first == 0x80 or (number == 0 and suffix_hint and first in PROTO01_START)):
            status_parts.append("trailing_raw" if scan_trailing else "trailing_not_scanned")
            if scan_trailing:
                record(raw_ids(data[start:]), False)
            break
        memo: dict[int, str | None] = {}
        memo_next = 0
        previous: str | None = None
        last_name = ""
        last_key = outer_key
        key_history: list[str] = []
        array_key = ""
        dtypes: list[str] = []  # dtype strings since the current array started (or since its deferred payload)
        fields: list[tuple[str, str]] = []
        unclaimed_dtype: str | None = None  # a dtype string whose dtype object has not been memoized yet
        pending: list[tuple[bytes, str]] = []  # payloads that wait for the dtypes after them
        defer_next_payload = False
        expect_codecs_payload = False
        array_kind = ""  # the open array's global; "" when no array is open

        def start_array(name: str) -> None:
            nonlocal array_key, dtypes, fields, defer_next_payload, array_kind
            flush_pending()
            array_key = last_key
            dtypes = []
            fields = []
            defer_next_payload = name in ("_frombuffer", "frombuffer")
            array_kind = name

        def add_dtype(dtype: str) -> None:
            dtypes.append(dtype)
            if last_key and last_key != array_key:
                fields.append((last_key, dtype))

        def flush_pending() -> None:
            nonlocal dtypes, fields
            for payload, key in pending:
                resolve(payload, list(dtypes), key, list(fields))
            if pending:
                dtypes, fields = [], []
            pending.clear()

        def take_payload(payload: bytes, opname: str) -> None:
            nonlocal defer_next_payload, dtypes, fields, array_kind
            if defer_next_payload or opname == "BYTEARRAY8":
                flush_pending()
                pending.append((payload, array_key or last_key))
                defer_next_payload = False
                dtypes, fields = [], []
            else:
                flush_pending()
                resolve(payload, list(dtypes), array_key or last_key, list(fields))
                dtypes, fields = [], []
                if not (array_kind == "_reconstruct" and payload == b"b"):  # b"b" is _reconstruct's placeholder argument
                    array_kind = ""

        try:
            for opcode, arg, _pos in pickletools.genops(stream):
                opcodes += 1
                if opcodes > MAX_OPCODES or len(memo) > MAX_OPCODES // 5:
                    raise ItemBound("pickle exceeds the opcode bound")
                if opcodes % 65536 == 0:
                    _deadline_check(deadline)
                name = opcode.name
                if name in ("PROTO", "FRAME", "MARK", "STOP"):
                    continue
                if name in ("MEMOIZE", "PUT", "BINPUT", "LONG_BINPUT"):
                    value = previous
                    if value is None and last_name in ("REDUCE", "BUILD", "NEWOBJ") and unclaimed_dtype:
                        value = DTYPE_MARK + unclaimed_dtype  # the dtype object built from the last dtype string
                        unclaimed_dtype = None
                    index = memo_next if name == "MEMOIZE" else int(arg)
                    memo[index] = value
                    if name == "MEMOIZE":
                        memo_next += 1
                    last_name = name
                    continue
                if name in ("GET", "BINGET", "LONG_BINGET"):
                    previous = memo.get(int(arg))
                    if previous == CODECS_ENCODE:
                        expect_codecs_payload = True
                    elif previous and previous.startswith(GLOBAL_MARK):
                        start_array(previous[len(GLOBAL_MARK):])
                    elif previous in ("C", "F") and pending and array_kind in ("_frombuffer", "frombuffer"):
                        array_kind = ""  # _frombuffer's order argument: the deferred array's dtype is complete
                    elif previous and previous.startswith(DTYPE_MARK):
                        if array_kind:
                            add_dtype(previous[len(DTYPE_MARK):])
                    elif previous and DTYPE_RE.match(previous):
                        if array_kind:
                            add_dtype(previous)
                    elif previous and _key_like(previous):
                        last_key = previous
                    last_name = name
                    continue
                if name in ("STACK_GLOBAL", "GLOBAL", "INST"):
                    if name == "STACK_GLOBAL":
                        if len(key_history) >= 2:
                            last_key = key_history[-2]
                        global_name = previous or ""
                    else:
                        global_name = str(arg).replace("\n", " ").split(" ")[-1]
                        if str(arg).replace("\n", " ") == "_codecs encode":
                            global_name = "encode"
                    previous = None
                    if global_name == "encode":
                        expect_codecs_payload = True
                        previous = CODECS_ENCODE
                    elif global_name in ARRAY_GLOBALS:
                        start_array(global_name)
                        previous = GLOBAL_MARK + global_name
                    last_name = name
                    continue
                last_name = name
                if isinstance(arg, str):
                    if expect_codecs_payload or (name in BYTE_TEXT_OPS and len(arg) >= 8 and _looks_binary(arg)):  # bytes as latin-1 text
                        expect_codecs_payload = False
                        take_payload(arg.encode("latin-1", "ignore"), name)
                        previous = None
                        continue
                    if arg in ("C", "F") and pending and array_kind in ("_frombuffer", "frombuffer"):
                        array_kind = ""  # _frombuffer's order argument: the deferred array's dtype is complete
                    if DTYPE_RE.match(arg) and array_kind:
                        add_dtype(arg)
                        unclaimed_dtype = arg
                        previous = arg
                        continue
                    record(find_ids(arg), bool(ID_FIELD_KEYS.search(last_key)), last_key)
                    key_history.append(last_key)
                    if len(key_history) > 8:
                        key_history.pop(0)
                    previous = arg[:256]
                    if _key_like(arg):
                        last_key = arg
                elif isinstance(arg, (bytes, bytearray)):
                    take_payload(bytes(arg), name)
                    previous = None
                else:
                    if name in ("BINFLOAT", "FLOAT") and _metric_key(last_key):
                        numeric = True
                    previous = None  # numeric and structural arguments are discarded, never stored
            flush_pending()
        except (AuditError, ItemBound):
            raise
        except Exception:  # malformed or truncated pickle: raw-scan the remainder (never legacy torch storage)
            status_parts.append("pickle_parse_error")
            if scan_trailing:
                record(raw_ids(data[start:]), False)
            break
    status = ";".join(status_parts) if status_parts else "ok"
    if nested_rows:
        status = f"{status};nested_compressed_pickles:{nested_rows}"
    return {"hits": hits, "id_order": id_order, "numeric": numeric, "status": status, "row_token": row_token[0] if row_token else None,
            "parse_failed": any(part in status_parts for part in ("pickle_parse_error", "nested_pickle_parse_error", "nested_depth_exceeded"))}


def parse_npy_header(data: bytes) -> tuple[dict[str, Any], int]:
    if not data.startswith(b"\x93NUMPY") or len(data) < 12:
        raise ValueError("not an npy payload")
    major = data[6]
    if major == 1:
        length, offset = struct.unpack("<H", data[8:10])[0], 10
    else:
        length, offset = struct.unpack("<I", data[8:12])[0], 12
    if length > MAX_NPY_HEADER or offset + length > len(data):
        raise ValueError("npy header out of bounds")
    header = ast.literal_eval(data[offset:offset + length].decode("latin-1"))
    if not isinstance(header, dict) or "descr" not in header or "shape" not in header:
        raise ValueError("malformed npy header")
    return header, offset + length


def scan_npy(data: bytes, name: str = "", deadline: float | None = None) -> dict[str, Any]:
    """String arrays split by item width; object arrays scanned as pickles; numeric arrays never read."""
    stem = PurePosixPath(name).stem
    id_field = _id_key(stem)
    try:
        header, offset = parse_npy_header(data)
    except (ValueError, SyntaxError, struct.error, IndexError, MemoryError):
        return {"hits": [(k, v, False) for k, v in raw_ids(data)], "id_order": [], "numeric": False,
                "status": "npy_header_error", "parse_failed": True}
    descr = header["descr"]
    payload = data[offset:]
    if isinstance(descr, list):  # structured record
        fields = [(str(field[0]), str(field[1])) for field in descr if isinstance(field, (list, tuple)) and len(field) >= 2]
        numeric = any(_dtype_numeric(dtype) and _metric_key(field) for field, dtype in fields)
        field_ids = any(_id_key(field) for field, _dtype in fields)
        found = raw_ids(payload)  # packed fields shift string offsets: all four UTF-32 alignments
        flag = id_field or field_ids
        return {"hits": [(k, v, flag) for k, v in found], "id_order": [v for k, v in found if k == "tok16"] if flag else [],
                "numeric": numeric, "status": "npy_structured", "parse_failed": False}
    descr = str(descr)
    if descr.lstrip("<>|=") == "O":
        result = scan_pickle_bytes(payload, deadline=deadline)
        result["hits"] = [(k, v, flag or id_field) for k, v, flag in result["hits"]]
        result["status"] = "npy_object:" + result["status"]
        return result
    if _dtype_numeric(descr):
        return {"hits": [], "id_order": [], "numeric": _metric_key(stem), "status": "npy_numeric_not_read", "parse_failed": False}
    found = scan_payload(payload, [descr])
    return {"hits": [(k, v, id_field) for k, v in found], "id_order": [v for k, v in found if k == "tok16"] if id_field else [],
            "numeric": False, "status": "npy_strings", "parse_failed": False}


def sniff_format(name: str, data: bytes) -> str:
    suffix = PurePosixPath(name).suffix.lower()
    if data.startswith(b"PK\x03\x04") or data.startswith(b"PK\x05\x06"):
        return "zip"
    if data.startswith(b"\x1f\x8b"):
        return "gzip"
    if data.startswith(b"BZh") and len(data) > 4 and data[3:4].isdigit():
        return "bz2"
    if data.startswith(b"\xfd7zXZ\x00"):
        return "xz"
    if len(data) > 262 and data[257:262] == b"ustar":
        return "tar"
    if data.startswith(b"\x93NUMPY"):
        return "npy"
    if data.startswith(b"SQLite format 3\x00"):
        return "sqlite"
    if suffix in MEDIA_EXT:
        return "media"
    if suffix == ".pyc":
        return "pyc"
    if data[:1] == b"\x80" and len(data) > 1 and 2 <= data[1] <= 5:
        return "pickle"
    if suffix in PICKLE_EXT:
        return "pickle"
    return "text_or_raw"


# ---------------------------------------------------------------------------
# Unified content classification


class Ctx:
    """How hits in one file (or archive member) are contextualised."""

    def __init__(self, role: str, asset: bool, is_self: bool):
        self.role, self.asset, self.self = role, asset, is_self

    def path_context(self, name: str) -> str:
        suffix = PurePosixPath(name).suffix.lower()
        if self.self:
            return "self"
        if suffix in MEDIA_EXT:
            return "media_path"
        if self.role == "input":
            return "input_path"
        return "result_path"  # token-named files default to result, checkpoints included (plan 11.2)

    def content(self, context: str) -> str:
        if self.self:
            return "self"
        if self.role == "input":
            return "input_container"
        if self.asset:
            return "asset_content"
        return context


def _unparsed(out: dict[str, Any], data: bytes, ctx: Ctx, status: str) -> None:
    out["status"] = status
    out["parse_failed"] = True
    out["hits"] = [(k, v, ctx.content("unparsed_result"), False, "raw") for k, v in raw_ids(data)]


def classify(name: str, data: bytes, ctx: Ctx, *, deadline: float | None, member_cap: int, depth: int = 0) -> dict[str, Any]:
    """Hits (kind, value, context, id_field, channel) for one file or archive member.

    Only AuditError (safety, budget, deadline) propagates; any other failure is
    recorded for this file and graded strictly (plan 12.3, 13.3).
    """
    out: dict[str, Any] = {"hits": [], "id_order": [], "status": "", "has_decimal": False, "parse_failed": False, "format": None,
                           "numeric": False}
    suffix = PurePosixPath(name).suffix.lower()
    try:
        fmt = sniff_format(name, data)
        if fmt == "text_or_raw" and data[:1] and data[0] in PROTO01_START and data.rstrip().endswith(b"."):
            exempt_before = dict(EXEMPT_KEYS)
            trial = scan_pickle_bytes(data, deadline=deadline, suffix_hint=True)  # protocol-0 pickle without a pickle suffix
            if not trial["parse_failed"] and "trailing" not in trial["status"]:
                fmt = "pickle"
            EXEMPT_KEYS.clear()
            EXEMPT_KEYS.update(exempt_before)  # the trial scan must not leave exempt keys behind
        out["format"] = fmt
        if fmt == "media":
            out["status"] = "media_path_only"
        elif fmt in ("zip", "tar", "gzip", "bz2", "xz"):
            out.update(classify_archive(name, data, fmt, ctx, deadline=deadline, member_cap=member_cap, depth=depth))
        elif fmt in ("pickle", "npy"):
            if fmt == "pickle":
                result = scan_pickle_bytes(data, deadline=deadline, suffix_hint=True, scan_trailing=not ctx.asset)
            else:
                result = scan_npy(data, name, deadline)
            out["status"] = result["status"][:300]
            out["id_order"] = result["id_order"]
            out["numeric"] = bool(result["numeric"])
            if result.get("parse_failed"):
                out["parse_failed"] = True
                context = ctx.content("unparsed_result")
            else:
                context = ctx.content("struct_metric" if result["numeric"] else "id_list")
            out["hits"] = [(k, v, context, f, fmt) for k, v, f in result["hits"]]
        elif fmt == "pyc":
            out["status"] = "pyc_raw"
            out["hits"] = [(k, v, ctx.content("code"), False, "raw") for k, v in find_ids(data.decode("latin-1"))]
        elif fmt == "sqlite":
            out["status"] = "sqlite_raw_container"  # a data container: E1 (plan section 5, 13.2)
            out["hits"] = [(k, v, ctx.content("id_list"), False, "raw") for k, v in raw_ids(data)]
        else:
            text = decode_text(data)
            if text is None:
                _unparsed(out, data, ctx, "binary_raw")
            else:
                out["has_decimal"] = bool(DECIMAL_RE.search(strip_ids(text)))
                out.update(classify_text(name, text, ctx, deadline))
    except AuditError:
        raise
    except Exception as exc:  # any per-file failure: recorded and graded strictly, never fatal
        _unparsed(out, data, ctx, f"parse_failed:{type(exc).__name__}")
        out["structural_bound"] = out.get("structural_bound", False) or isinstance(exc, ItemBound)
    return out


def classify_text(name: str, text: str, ctx: Ctx, deadline: float | None) -> dict[str, Any]:
    suffix = PurePosixPath(name).suffix.lower()
    out: dict[str, Any] = {"status": "text", "parse_failed": False}
    if suffix in CODE_EXT:
        out["hits"] = [(k, v, ctx.content("code"), False, "text") for k, v in find_ids(text)]
        return out
    if suffix in (".json", ".ipynb", ".jsonl"):
        document = None
        if suffix != ".jsonl":
            try:
                document = json.loads(text)
            except ValueError:
                document = None
        if document is not None:
            structured = notebook_hits(document, deadline) if suffix == ".ipynb" else json_hits(document, deadline)
        else:
            lines = [line for line in text.splitlines() if line.strip()]
            try:
                parsed = [json.loads(line) for line in lines]
            except ValueError:
                parsed = None
            if parsed:
                structured = []
                for index, item in enumerate(parsed):
                    if index % 4096 == 0:
                        _deadline_check(deadline)
                    structured.extend(json_hits(item, deadline))
                out["status"] = "jsonl"
            else:
                out["status"] = "json_unparsed"
                out["parse_failed"] = True
                structured = [(k, v, "unparsed_result", False) for k, v in find_ids(text, fixed=True)]
    elif suffix in (".csv", ".tsv"):
        structured = csv_hits(text, deadline)
    else:
        structured = text_line_hits(text, deadline)
    out["hits"] = [(k, v, ctx.content(c), f, "text") for k, v, c, f in structured]
    return out


def classify_archive(name: str, data: bytes, fmt: str, ctx: Ctx, *, deadline: float | None, member_cap: int, depth: int) -> dict[str, Any]:
    """Member names are path segments; members are classified recursively within caps."""
    out: dict[str, Any] = {"hits": [], "id_order": [], "status": "", "parse_failed": False, "has_decimal": False}
    statuses: list[str] = []
    total = 0
    members: list[tuple[str, bytes | None]] = []
    npz = PurePosixPath(name).suffix.lower() == ".npz"
    channel = "checkpoint" if ctx.asset else ("npz" if npz else fmt)
    npz_numeric = False
    if fmt == "zip":
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            for info in archive.infolist():
                if info.is_dir():
                    continue
                if ctx.asset and ("/data/" in info.filename or info.filename.endswith(("/version", "/byteorder", "/.data/serialization_id"))):
                    members.append((info.filename, b""))  # tensor storage: name only, never read
                    continue
                if info.file_size > member_cap or total + info.file_size > member_cap:
                    members.append((info.filename, None))
                    continue
                total += info.file_size
                members.append((info.filename, archive.read(info)))
    elif fmt == "tar":
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:*") as archive:
            for info in archive:
                if not info.isreg():
                    continue
                if info.size > member_cap or total + info.size > member_cap:
                    members.append((info.name, None))
                    continue
                handle = archive.extractfile(info)
                payload = handle.read(member_cap + 1) if handle else b""
                total += len(payload)
                members.append((info.name, payload))
    else:  # single compressed file (gzip, bz2, xz): one member named after the file without its suffix
        if fmt == "gzip":
            with gzip.GzipFile(fileobj=io.BytesIO(data)) as handle:
                payload = handle.read(member_cap + 1)
        elif fmt == "bz2":
            payload = bz2.BZ2Decompressor().decompress(data, max_length=member_cap + 1)
        else:
            payload = lzma.LZMADecompressor().decompress(data, max_length=member_cap + 1)
        base_name = PurePosixPath(name).name
        suffix = {"gzip": ".gz", "bz2": ".bz2", "xz": ".xz"}[fmt]
        inner = base_name[: -len(suffix)] if base_name.endswith(suffix) else base_name + ".inner"
        members.append((inner, None if len(payload) > member_cap else payload))
    for member, payload in members:
        _deadline_check(deadline)
        for kind, value in path_ids(member):
            context = ctx.path_context(member)
            out["hits"].append((kind, value, "archive_member_path" if context == "result_path" else context, True, f"{channel}>path"))
        if payload is None:
            statuses.append(f"member_over_cap:{member}")
            if ctx.content("x") == "x":
                out["parse_failed"] = True
            continue
        if not payload:
            continue
        if depth >= MAX_ARCHIVE_DEPTH and sniff_format(member, payload) in ("zip", "tar", "gzip", "bz2", "xz"):
            statuses.append(f"nested_depth:{member}")
            if ctx.content("x") == "x":
                out["parse_failed"] = True
            continue
        result = classify(member, payload, ctx, deadline=deadline, member_cap=member_cap, depth=depth + 1)
        npz_numeric = npz_numeric or (npz and result.get("numeric", False))
        out["hits"].extend((k, v, c, f, f"{channel}>{ch}") for k, v, c, f, ch in result["hits"])
        out["id_order"].extend(t for t in result["id_order"] if t not in out["id_order"])
        out["parse_failed"] = out["parse_failed"] or result["parse_failed"]
        out["has_decimal"] = out["has_decimal"] or result.get("has_decimal", False)
        out["structural_bound"] = out.get("structural_bound", False) or result.get("structural_bound", False)
        statuses.append(f"{member}:{result['status']}")
    if npz_numeric:
        # plan 11.1: in one npz, identifier arrays beside a non-metadata numeric array are E3-content
        out["hits"] = [(k, v, ctx.content("struct_metric") if (c == "id_list" and not ch.endswith(">path")) else c, f, ch)
                       for k, v, c, f, ch in out["hits"]]
    out["status"] = f"{fmt}:" + ";".join(statuses[:40])
    return out


# ---------------------------------------------------------------------------
# Scan mode (H1)


def read_io_counters() -> dict[str, int]:
    counters: dict[str, int] = {}
    with open("/proc/self/io", "r", encoding="ascii") as stream:
        for line in stream:
            key, _, value = line.partition(":")
            counters[key.strip()] = int(value.strip())
    return counters


class Budget:
    """Read budget on ``rchar`` (stricter than read_bytes, plan 12.7) plus counted extras."""

    def __init__(self, max_read_bytes: int, deadline: float, io_reader: Callable[[], Mapping[str, int]]):
        self.max_read_bytes = max_read_bytes
        self.deadline = deadline
        self.io_reader = io_reader
        self.start = io_reader()["rchar"]
        self.extra = 0

    def used(self) -> int:
        return self.io_reader()["rchar"] - self.start + self.extra

    def check(self) -> None:
        _deadline_check(self.deadline)
        if self.used() > self.max_read_bytes:
            raise AuditError("read budget exceeded")


def classify_role(relative: str, input_paths: Sequence[str]) -> str:
    if any(relative == item or relative.startswith(item.rstrip("/") + "/") for item in input_paths):
        return "input"
    return "result"


def is_self(relative: str, self_prefixes: Sequence[str], p0_paths: Mapping[str, Any] | None) -> bool:
    """Self only when listed and absent from the P0 manifest (config self_rule)."""
    listed = any(relative == item or (item.endswith("/") and relative.startswith(item)) for item in self_prefixes)
    return listed and (p0_paths is None or relative not in p0_paths)


def skeleton(document: Any, depth: int = 0) -> Any:
    if depth > 12:
        return "..."
    if isinstance(document, dict):
        return {mask_digits(str(k)): skeleton(v, depth + 1) for k, v in list(document.items())[:200]}
    if isinstance(document, list):
        return [skeleton(document[0], depth + 1), f"len={len(document)}"] if document else []
    return type(document).__name__


def export_for_step_a(relative: str, data: bytes, out_dir: Path) -> str:
    """Plan 11.5: code as-is; JSON/CSV/YAML as keys and types (digits masked); prose with digits masked."""
    suffix = PurePosixPath(relative).suffix.lower()
    target = out_dir / "exports" / Path(*PurePosixPath(relative).parts)
    target.parent.mkdir(parents=True, exist_ok=True)
    text = decode_text(data) or ""
    if suffix in (".py", ".sh"):
        target.write_bytes(data)
        return "code_as_is"
    if suffix == ".json":
        try:
            target.with_name(target.name + ".skeleton.json").write_text(json.dumps(skeleton(json.loads(text)), indent=1), encoding="utf-8")
            return "json_skeleton"
        except (ValueError, RecursionError):
            target.with_name(target.name + ".unparsed.json").write_text(json.dumps({"unparsed_json": True, "bytes": len(data)}), encoding="utf-8")
            return "json_unparsed_no_content"
    if suffix == ".csv":
        rows = list(csv.reader(io.StringIO(text.replace("\x00", ""))))
        first = rows[0] if rows else []
        headerless = any(_numeric_cell(cell) for cell in first)
        columns = [f"col{i}" for i in range(len(first))] if headerless else first
        body = rows if headerless else rows[1:]
        types: dict[str, set] = {}
        for row in body[:1000]:
            for column, cell in zip(columns, row):
                types.setdefault(column, set()).add("number" if _numeric_cell(cell) else "text")
        target.with_name(target.name + ".skeleton.json").write_text(
            json.dumps({"columns": [mask_digits(c) for c in columns], "rows": len(body), "headerless": headerless,
                        "types": {mask_digits(k): sorted(v) for k, v in types.items()}}, indent=1), encoding="utf-8")
        return "csv_skeleton"
    if suffix in (".yaml", ".yml"):
        keys = [mask_digits(re.sub(r":.*$", ":", line)) for line in text.splitlines() if re.match(r"^\s*[\w.-]+\s*:", line)]
        target.with_name(target.name + ".keys.txt").write_text("\n".join(keys) + "\n", encoding="utf-8")
        return "yaml_keys"
    target.with_name(target.name + ".masked.txt").write_text(mask_digits(text), encoding="utf-8")
    return "prose_digits_masked"


def _git_dir_bytes(git_dir: Path) -> int:
    total = 0
    errors: list[OSError] = []
    for directory, _dirs, files in os.walk(git_dir, followlinks=False, onerror=errors.append):
        for name in files:
            total += os.lstat(os.path.join(directory, name)).st_size
    if errors:
        raise OSError(f"{len(errors)} unreadable entries under .git")
    return total


def git_preflight(root: Path) -> dict[str, Any]:
    git_dir = root / ".git"
    if not os.path.lexists(git_dir):
        return {"status": "no_git_directory", "bytes": 0}
    if git_dir.is_symlink() or not git_dir.is_dir():
        return {"status": "skipped_git_not_a_directory", "bytes": 0}
    config = ""
    try:
        for name in ("config", "config.worktree"):
            if (git_dir / name).is_file():
                config += (git_dir / name).read_text(encoding="utf-8", errors="replace") + "\n"
    except OSError:
        return {"status": "skipped_git_unreadable", "bytes": 0}
    if re.search(r"partialclone|promisor", config, re.IGNORECASE):
        return {"status": "skipped_partial_or_promisor_clone", "bytes": 0}
    if re.search(r"^\s*\[include", config, re.IGNORECASE | re.MULTILINE):
        return {"status": "skipped_config_include", "bytes": 0}
    if (git_dir / "objects" / "info" / "alternates").exists():
        return {"status": "skipped_alternates", "bytes": 0}
    try:
        size = _git_dir_bytes(git_dir)
    except OSError:
        return {"status": "skipped_git_unreadable", "bytes": 0}
    return {"status": "ready", "bytes": size}


def git_path_log(root: Path, deadline: float, runner: Callable[..., Any] = subprocess.run) -> dict[str, Any]:
    """Path-only history (plan 3 A, 11.6, 12.7, 13.3)."""
    env = {"GIT_OPTIONAL_LOCKS": "0", "GIT_TERMINAL_PROMPT": "0", "GIT_NO_LAZY_FETCH": "1", "GIT_CONFIG_NOSYSTEM": "1",
           "GIT_CONFIG_GLOBAL": "/dev/null", "PATH": os.environ.get("PATH", "/usr/bin:/bin"), "HOME": "/nonexistent", "LC_ALL": "C"}
    command = ["git", "--no-pager", "-c", "core.fsmonitor=false", "-c", "log.showSignature=false", "-c", "core.hooksPath=/dev/null",
               "log", "--all", "-m", "--name-status", "--no-renames", "--no-textconv", "--no-ext-diff", "--format=%H%x09%ct"]
    remaining = deadline - time.monotonic()
    if remaining <= 1:
        raise AuditError("deadline reached before git")
    try:
        completed = runner(command, cwd=str(root), env=env, capture_output=True, timeout=remaining, check=False)
    except subprocess.TimeoutExpired as exc:
        raise AuditError("deadline reached during git") from exc
    except (OSError, subprocess.SubprocessError) as exc:
        return {"status": f"git_failed_{type(exc).__name__}", "paths": {}}
    if completed.returncode != 0:
        return {"status": f"git_failed_{completed.returncode}", "paths": {}}
    paths: dict[str, dict[str, Any]] = {}
    commit_time = None
    for line in completed.stdout.decode("utf-8", "replace").splitlines():
        if not line.strip():
            continue
        if re.match(r"^[0-9a-f]{40}\t[0-9]+$", line):
            commit_time = int(line.split("\t")[1])
            continue
        status_letter, _, name = line.partition("\t")
        if not name:
            continue
        record = paths.setdefault(name, {"first": commit_time, "last": commit_time, "statuses": []})
        if commit_time is not None:
            record["first"] = commit_time if record["first"] is None else min(record["first"], commit_time)
            record["last"] = commit_time if record["last"] is None else max(record["last"], commit_time)
        if status_letter not in record["statuses"]:
            record["statuses"].append(status_letter)
    return {"status": "ok", "paths": paths}


def _open_nofollow(path: Path) -> int:
    return os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0))


def _read_fd(fd: int, limit: int) -> bytes:
    chunks = []
    remaining = limit
    while remaining > 0:
        chunk = os.read(fd, min(1 << 20, remaining))
        if not chunk:
            break
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)


def scan(
    root: Path,
    out_dir: Path,
    *,
    self_prefixes: Sequence[str],
    input_paths: Sequence[str],
    p0_paths: Mapping[str, str] | None,
    size_cap: int,
    max_read_bytes: int,
    deadline: float,
    io_reader: Callable[[], Mapping[str, int]] = read_io_counters,
    git_runner: Callable[..., Any] | None = subprocess.run,
    provenance: Mapping[str, str] | None = None,
) -> dict[str, Any]:
    """H1: read-only walk of ``root``; all output goes to the new directory ``out_dir``."""
    root = root.resolve(strict=True)
    out_dir = out_dir.resolve()
    if out_dir == root or root in out_dir.parents:
        raise AuditError("output directory must be outside the scanned tree")
    budget = Budget(max_read_bytes, deadline, io_reader)
    git_info = git_preflight(root) if git_runner is not None else {"status": "not_run", "bytes": 0}
    budget.extra += git_info["bytes"]  # git reads are outside /proc/self/io; count all of .git before the walk
    budget.check()
    out_dir.mkdir(parents=True, exist_ok=False)
    EXEMPT_KEYS.clear()
    started = time.monotonic()
    containers: list[dict[str, Any]] = []
    hits: list[dict[str, Any]] = []
    uncovered: dict[str, set[str]] = {}
    id_orders: dict[str, list[str]] = {}
    exports: dict[str, str] = {}
    seen_paths: set[str] = set()
    unreadable: list[str] = []

    def add_hit(relative: str, channel: str, kind: str, value: str, context: str, id_field: bool) -> None:
        hits.append({"path": relative, "channel": channel, "kind": kind, "value": value, "context": context, "id_field": id_field})

    def on_error(error: OSError) -> None:
        unreadable.append(str(getattr(error, "filename", "?")))

    for directory, dirnames, filenames in os.walk(root, followlinks=False, onerror=on_error):
        dirnames.sort()
        current = Path(directory)
        if current == root and ".git" in dirnames:
            dirnames.remove(".git")
        for name in list(dirnames):
            candidate = current / name
            try:
                linked = candidate.is_symlink()
            except OSError:
                dirnames.remove(name)
                unreadable.append(candidate.relative_to(root).as_posix() + "/")
                continue
            if linked:
                dirnames.remove(name)
                relative = candidate.relative_to(root).as_posix()
                self_flag = is_self(relative + "/", self_prefixes, p0_paths)
                for kind, value in path_ids(relative):
                    add_hit(relative, "path", kind, value, Ctx(classify_role(relative, input_paths), False, self_flag).path_context(relative), True)
                target = os.path.realpath(candidate)
                if not (target == str(root) or target.startswith(str(root) + os.sep)):
                    uncovered.setdefault(target, set()).add(f"symlinked directory {relative}")
        for name in sorted(filenames):
            budget.check()
            path = current / name
            relative = path.relative_to(root).as_posix()
            seen_paths.add(relative)
            self_flag = is_self(relative, self_prefixes, p0_paths)
            suffix = PurePosixPath(relative).suffix.lower()
            role = classify_role(relative, input_paths)
            ctx = Ctx(role, suffix in ASSET_EXT, self_flag)
            before = len(hits)
            for kind, value in path_ids(relative):
                add_hit(relative, "path", kind, value, ctx.path_context(relative), True)
            record: dict[str, Any] = {
                "path": relative, "size_bytes": None, "mtime_ns": None, "ctime_ns": None, "atime_ns_before": None, "sha256": None,
                "format": None, "scan_status": None, "role": "asset" if ctx.asset else role, "self": self_flag, "hits": 0, "p0": None,
                "has_decimal": False, "parse_failed": False, "structural_bound": False,
            }
            if p0_paths is not None:
                record["p0"] = "unchanged" if relative in p0_paths else "new"
            try:
                metadata = os.lstat(path)
            except OSError as exc:
                record.update(scan_status=f"lstat_failed:{type(exc).__name__}")
                unreadable.append(relative)
                containers.append(record)
                continue
            record.update(size_bytes=metadata.st_size, mtime_ns=metadata.st_mtime_ns, ctime_ns=metadata.st_ctime_ns,
                          atime_ns_before=metadata.st_atime_ns)
            if stat.S_ISLNK(metadata.st_mode):
                target = os.path.realpath(path)
                record.update(format="symlink", scan_status="symlink_not_followed")
                if not target.startswith(str(root) + os.sep):
                    uncovered.setdefault(target, set()).add(f"symlinked file {relative}")
                record["hits"] = len(hits) - before
                containers.append(record)
                continue
            if not stat.S_ISREG(metadata.st_mode):
                record.update(format="special", scan_status="not_regular_file")
                record["hits"] = len(hits) - before
                containers.append(record)
                continue
            digest = hashlib.sha256()
            data = b""
            try:
                fd = _open_nofollow(path)
                try:
                    opened = os.fstat(fd)
                    if (opened.st_dev, opened.st_ino) != (metadata.st_dev, metadata.st_ino):
                        raise OSError("file changed between lstat and open")
                    if metadata.st_size <= size_cap:
                        data = _read_fd(fd, size_cap + 1)
                        digest.update(data)
                    else:
                        while True:
                            chunk = os.read(fd, 1 << 20)
                            if not chunk:
                                break
                            digest.update(chunk)
                            budget.check()
                finally:
                    os.close(fd)
            except OSError as exc:
                record.update(scan_status=f"read_failed:{type(exc).__name__}")
                unreadable.append(relative)
                record["hits"] = len(hits) - before
                containers.append(record)
                continue
            record["sha256"] = digest.hexdigest()
            budget.check()
            if p0_paths is not None and p0_paths.get(relative) not in (None, record["sha256"]):
                record["p0"] = "changed"
            if metadata.st_size > size_cap or len(data) > size_cap:
                record.update(format=sniff_format(relative, b""), scan_status="over_cap_name_only")
                record["hits"] = len(hits) - before
                containers.append(record)
                continue
            result = classify(relative, data, ctx, deadline=deadline, member_cap=size_cap)
            record.update(format=result.get("format"), scan_status=result["status"][:500], has_decimal=result.get("has_decimal", False),
                          parse_failed=result.get("parse_failed", False), structural_bound=result.get("structural_bound", False))
            if result["id_order"]:
                id_orders[relative] = result["id_order"]
            for kind, value, context, id_field, channel in result["hits"]:
                add_hit(relative, channel, kind, value, context, id_field)
            if suffix in (CODE_EXT | TEXT_STRUCT_EXT | PROSE_EXT) - {".pyc"}:
                text = decode_text(data) or ""
                code_or_config = suffix in (".py", ".sh", ".yaml", ".yml") or relative in STEP_A_FILES  # never result content
                shown = (lambda literal: literal) if suffix in (".py", ".sh", ".yaml", ".yml") else mask_digits  # Step-A data files
                for literal in (ABS_PATH_RE.findall(text) if code_or_config else []):
                    resolved = os.path.normpath(os.path.expanduser(literal))
                    if not (resolved == str(root) or resolved.startswith(str(root) + os.sep)):
                        uncovered.setdefault(shown(literal), set()).add(f"literal in {relative}")
                for literal in (REL_PATH_RE.findall(text) if code_or_config else []):
                    resolved = os.path.normpath(os.path.join(str(path.parent), literal))
                    if not (resolved == str(root) or resolved.startswith(str(root) + os.sep)):
                        uncovered.setdefault(shown(literal), set()).add(f"relative literal in {relative}")
                is_entry = suffix in (".py", ".sh") and ENTRY_CALLS.search(text) and ENTRY_DATA.search(text)
                listed = relative in STEP_A_FILES or any(fnmatch(relative, pattern) for pattern in STEP_A_GLOBS)
                if (listed or is_entry) and not self_flag:
                    try:
                        exports[relative] = export_for_step_a(relative, data, out_dir)
                    except Exception as exc:  # an export failure never aborts the scan
                        exports[relative] = f"export_failed:{type(exc).__name__}"
            record["hits"] = len(hits) - before
            containers.append(record)
            budget.check()

    git = {"status": git_info["status"], "paths": {}}
    if git_info["status"] == "ready" and git_runner is not None:
        git = git_path_log(root, deadline, git_runner)
        _deadline_check(deadline)
        for name in git["paths"]:
            if is_self(name, self_prefixes, p0_paths):
                context = "self"
            elif name in seen_paths:
                context = "git_path"  # present files are graded from the walk
            elif PurePosixPath(name).suffix.lower() in MEDIA_EXT:
                context = "media_path"
            elif classify_role(name, input_paths) == "input":
                context = "input_path"
            else:
                context = "git_result_path"
            for kind, value in path_ids(name):
                add_hit(name, "git", kind, value, context, True)

    p0_missing = sorted(set(p0_paths) - seen_paths) if p0_paths is not None else None
    content_hit_paths = {h["path"] for h in hits if h["channel"] not in ("path", "git")}
    unexamined = sorted(c["path"] for c in containers if c["role"] == "result" and not c["self"]
                        and (c["parse_failed"] or c["scan_status"] == "over_cap_name_only") and c["path"] not in content_hit_paths)
    (out_dir / "unexamined_result_files.json").write_text(json.dumps(unexamined, indent=0), encoding="utf-8")
    _write_scan_outputs(out_dir, containers, hits, uncovered, id_orders, exports, git, p0_missing, unreadable)
    (out_dir / "allowlist_exempt_keys.json").write_text(json.dumps(dict(sorted(EXEMPT_KEYS.items())), indent=1), encoding="utf-8")
    summary = {
        "schema": TOOL_ID + "_scan", "contract_id": CONTRACT_ID, "root": str(root), "provenance": dict(provenance or {}),
        "tool_sha256": _tool_sha256(),
        "files": len(containers), "hits": len(hits), "self_files": sum(bool(c["self"]) for c in containers),
        "size_cap_bytes": size_cap, "max_read_bytes": max_read_bytes, "read_bytes_counted_rchar_plus_git": budget.used(),
        "git_dir_bytes_counted": git_info["bytes"], "wall_seconds": round(time.monotonic() - started, 3), "git_status": git["status"],
        "uncovered_paths": len(uncovered), "unreadable": len(unreadable), "exports": len(exports),
        "over_cap_files": sum(c["scan_status"] == "over_cap_name_only" for c in containers),
        "parse_failed_files": sum(bool(c["parse_failed"]) for c in containers),
        "unexamined_result_files": len(unexamined),
        "p0": None if p0_paths is None else {"new": sum(c["p0"] == "new" for c in containers), "changed": sum(c["p0"] == "changed" for c in containers),
                                             "missing": len(p0_missing or [])},
        "numbers_from_file_content_written": False, "content_snippets_written": False,
        "file_names_written_verbatim": True,  # names such as epoch=52-val_loss=0.0449.ckpt appear unchanged
    }
    (out_dir / "scan_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True), encoding="utf-8")
    return summary


def _write_scan_outputs(out_dir, containers, hits, uncovered, id_orders, exports, git, p0_missing, unreadable) -> None:
    fields = ["path", "size_bytes", "mtime_ns", "ctime_ns", "atime_ns_before", "sha256", "format", "scan_status", "role", "self", "hits", "p0",
              "has_decimal", "parse_failed", "structural_bound"]
    with (out_dir / "containers.csv").open("w", encoding="utf-8", errors="backslashreplace", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(containers)
    with (out_dir / "hits.jsonl").open("w", encoding="utf-8", errors="backslashreplace", newline="\n") as stream:
        for hit in hits:
            stream.write(json.dumps(hit, sort_keys=True) + "\n")
    (out_dir / "uncovered_paths.json").write_text(json.dumps({k: sorted(v) for k, v in sorted(uncovered.items())}, indent=1), encoding="utf-8")
    (out_dir / "id_token_order.json").write_text(json.dumps(id_orders, indent=0), encoding="utf-8")
    (out_dir / "exports_index.json").write_text(json.dumps(exports, indent=1, sort_keys=True), encoding="utf-8")
    (out_dir / "git_paths.json").write_text(json.dumps(git, indent=0, sort_keys=True), encoding="utf-8")
    (out_dir / "unreadable.json").write_text(json.dumps(sorted(unreadable), indent=0), encoding="utf-8")
    if p0_missing is not None:
        (out_dir / "p0_missing_paths.json").write_text(json.dumps(p0_missing, indent=0), encoding="utf-8")


# ---------------------------------------------------------------------------
# Mini-map mode (H2)


# The token primary key of every nuPlan table whose tokens belong to one log ("category" tokens are shared by all logs).
MINI_TOKEN_TABLES = ("lidar_pc", "log", "track", "scene", "lidar_box", "ego_pose", "lidar", "camera", "image", "scenario_tag",
                     "traffic_light_status")
MINI_READS = frozenset({(table, "token") for table in MINI_TOKEN_TABLES} | {("log", "logfile")})
SCHEMA_READS = frozenset({("sqlite_master", "type"), ("sqlite_master", "name"), ("sqlite_master", "sql"),
                          ("sqlite_schema", "type"), ("sqlite_schema", "name"), ("sqlite_schema", "sql")})


def _authorizer(allowed: frozenset):
    def check(action, arg1, arg2, _db, _source):
        if action == sqlite3.SQLITE_SELECT:
            return sqlite3.SQLITE_OK
        if action == sqlite3.SQLITE_READ and (arg1, arg2) in allowed:
            return sqlite3.SQLITE_OK
        return sqlite3.SQLITE_DENY
    return check


def _sidecars(path: Path) -> list[str]:
    return [suffix for suffix in ("-journal", "-wal", "-shm") if Path(str(path) + suffix).exists()]


def _identity(meta: os.stat_result) -> tuple:
    return (meta.st_dev, meta.st_ino, meta.st_size, meta.st_mtime_ns, meta.st_ctime_ns)


def _reject_symlink_chain(path: Path) -> None:
    current = Path(path.anchor)
    for component in path.parts[1:]:
        current = current / component
        if current.is_symlink():
            raise AuditError(f"symbolic link in the path is forbidden: {current}")


def read_mini_db(path: Path, deadline: float, keep: Callable[[str], bool] = lambda token: True) -> dict[str, Any]:
    """Exactly one log row, every lidar_pc token, and the tokens of the other MINI_TOKEN_TABLES present that ``keep`` accepts."""
    _deadline_check(deadline)
    if _sidecars(path):
        raise AuditError(f"SQLite sidecar present before the read: {path.name}")
    before = os.stat(path, follow_symlinks=False)
    uri = "file:" + quote(path.as_posix(), safe="/") + "?mode=ro&immutable=1"
    connection = sqlite3.connect(uri, uri=True, timeout=0, isolation_level=None)
    tokens: dict[str, list[str]] = {}
    try:
        if hasattr(connection, "enable_load_extension"):
            connection.enable_load_extension(False)
        connection.execute("PRAGMA query_only=ON")
        connection.execute("PRAGMA temp_store=MEMORY")
        connection.execute("PRAGMA trusted_schema=OFF")
        connection.set_progress_handler(lambda: 1 if time.monotonic() >= deadline else 0, 1000)
        connection.set_authorizer(_authorizer(SCHEMA_READS))
        wanted_names = MINI_TOKEN_TABLES
        placeholders = ", ".join("?" for _ in wanted_names)
        rows = connection.execute(f"SELECT type, name, sql FROM sqlite_master WHERE name IN ({placeholders})", wanted_names).fetchall()
        connection.set_authorizer(None)
        present = {name for kind, name, sql in rows if kind == "table" and " ".join(str(sql or "").upper().split()).startswith("CREATE TABLE ")}
        if any(kind != "table" for kind, _name, _sql in rows) or not {"lidar_pc", "log"} <= present:
            raise AuditError(f"lidar_pc and log must be ordinary tables, and no listed name may be a view, in {path.name}")
        connection.set_authorizer(_authorizer(MINI_READS))
        logs = connection.execute("SELECT logfile FROM log").fetchmany(3)
        for table in MINI_TOKEN_TABLES:
            if table not in present:
                continue
            kept: list[str] = []
            seen_rows = 0
            cursor = connection.execute(f"SELECT token FROM {table}")  # table names come from the fixed list above
            while True:
                chunk = cursor.fetchmany(65536)
                if not chunk:
                    break
                for (token,) in chunk:
                    if isinstance(token, (bytes, bytearray)):
                        value = bytes(token).hex()
                    elif isinstance(token, str):
                        value = token.lower()
                    else:
                        raise AuditError(f"unexpected {table}.token type in {path.name}")
                    if table == "lidar_pc" or keep(value):
                        kept.append(value)
                seen_rows += len(chunk)
                if seen_rows > 100_000_000 or len(kept) > 5_000_000:
                    raise AuditError(f"{table} token count exceeds its bound in {path.name}")
                _deadline_check(deadline)
            tokens[table] = kept
    finally:
        connection.close()
    after = os.stat(path, follow_symlinks=False)
    if _sidecars(path):
        raise AuditError(f"SQLite sidecar present after the read: {path.name}")
    if _identity(before) != _identity(after):
        raise AuditError(f"DB identity changed during the read: {path.name}")
    if len(logs) != 1:
        raise AuditError(f"{path.name} must have exactly one log row, found {len(logs)}")
    return {"logfile": str(logs[0][0]), "tokens": tokens, "tables_missing": [t for t in MINI_TOKEN_TABLES if t not in tokens]}


def mini_map(mini_root: Path, hits_path: Path, out_dir: Path, *, expected_dbs: int, max_read_bytes: int, deadline: float,
             io_reader: Callable[[], Mapping[str, int]] = read_io_counters, provenance: Mapping[str, Any] | None = None) -> dict[str, Any]:
    """H2: logfile-linked token map for the 16-hex tokens and 12-hex prefixes seen in H1."""
    _reject_symlink_chain(Path(os.path.abspath(mini_root)))
    mini_root = mini_root.resolve(strict=True)
    out_resolved = out_dir.resolve()
    if out_resolved == mini_root or mini_root in out_resolved.parents:
        raise AuditError("output directory must be outside the mini root")
    databases = sorted(p for p in mini_root.iterdir() if p.suffix == ".db" and not p.is_symlink() and p.is_file())
    if len(databases) != expected_dbs:
        raise AuditError(f"expected {expected_dbs} mini DBs, found {len(databases)}")
    budget = Budget(max_read_bytes, deadline, io_reader)
    wanted16, wanted12 = set(), set()
    hits_bytes = hits_path.read_bytes()
    hits_sha256 = hashlib.sha256(hits_bytes).hexdigest()
    for line in hits_bytes.decode("utf-8").splitlines():
        if line:
            hit = json.loads(line)
            if hit["kind"] == "tok16":
                wanted16.add(hit["value"])
            elif hit["kind"] == "tok12":
                wanted12.add(hit["value"])
    out_dir.mkdir(parents=True, exist_ok=False)
    token_parent: dict[str, set[str]] = {}
    token_tables: dict[str, set[str]] = {}
    tables_missing: dict[str, int] = {}
    identities = []
    keep = lambda token: token in wanted16 or token[:12] in wanted12  # noqa: E731
    for database in databases:
        result = read_mini_db(database, deadline, keep)
        for table in result["tables_missing"]:
            tables_missing[table] = tables_missing.get(table, 0) + 1
        budget.check()
        match = LOG_RE.match(result["logfile"])
        parent = match.group(1) if match else None
        filename_parent = SHARD_RE.match(database.name)
        identities.append({"database": database.name, "logfile_linked_parent": parent or "",
                           "logfile_format_ok": bool(parent),
                           "filename_parent_candidate": filename_parent.group(1) if filename_parent else "",
                           "filename_matches_logfile": bool(parent and filename_parent and parent == filename_parent.group(1))})
        for table, tokens in result["tokens"].items():
            for token in tokens:
                token_parent.setdefault(token, set()).add(parent or "?")
                token_tables.setdefault(token, set()).add(table)
    prefix_index: dict[str, set[str]] = {}
    for token in list(token_parent) + sorted(wanted16):
        if token[:12] in wanted12:
            prefix_index.setdefault(token[:12], set()).add(token)
    rows = []
    for token in sorted(wanted16):
        parents = token_parent.get(token, set())
        mapped = len(parents) == 1 and "?" not in parents
        rows.append({"kind": "tok16", "value": token, "matches": len(parents),
                     "status": "mapped" if mapped else ("unmapped" if not parents else "ambiguous"), "parent": next(iter(parents)) if mapped else "",
                     "tables": "|".join(sorted(token_tables.get(token, set())))})
    for prefix in sorted(wanted12):
        tokens = prefix_index.get(prefix, set())
        parents = set().union(*(token_parent.get(t, {"?"}) for t in tokens)) if tokens else set()
        unique = len(tokens) == 1 and len(parents) == 1 and "?" not in parents
        rows.append({"kind": "tok12", "value": prefix, "matches": len(tokens),
                     "status": "mapped" if unique else ("unmapped" if not tokens else "ambiguous"), "parent": next(iter(parents)) if unique else "",
                     "tables": "|".join(sorted(set().union(*(token_tables.get(t, set()) for t in tokens))) if tokens else "")})
    with (out_dir / "token_map.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=["kind", "value", "matches", "status", "parent", "tables"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    with (out_dir / "mini_identity.csv").open("w", encoding="utf-8", errors="backslashreplace", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=["database", "logfile_linked_parent", "logfile_format_ok", "filename_parent_candidate",
                                                    "filename_matches_logfile"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(identities)
    summary = {"schema": TOOL_ID + "_mini_map", "provenance": {**(provenance or {}), "hits_sha256": hits_sha256},
               "databases": len(databases), "tokens_indexed": len(token_parent),
               "tok16_requested": len(wanted16), "tok12_requested": len(wanted12), "mapped": sum(r["status"] == "mapped" for r in rows),
               "mini_parents": sorted({i["logfile_linked_parent"] for i in identities if i["logfile_linked_parent"]}),
               "read_bytes_counted_rchar": budget.used(), "columns_read": sorted(f"{t}.{c}" for t, c in MINI_READS),
               "token_tables_missing_by_db_count": dict(sorted(tables_missing.items())),
               "status_by_kind": {kind: {status: sum(1 for r in rows if r["kind"] == kind and r["status"] == status)
                                         for status in ("mapped", "unmapped", "ambiguous")} for kind in ("tok16", "tok12")},
               "mapped_by_table": {kind: {table: sum(1 for r in rows if r["kind"] == kind and r["status"] == "mapped"
                                                     and table in r["tables"].split("|")) for table in MINI_TOKEN_TABLES}
                                   for kind in ("tok16", "tok12")},
               "result_label": "logfile-linked", "tool_sha256": _tool_sha256()}
    (out_dir / "mini_map_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True), encoding="utf-8")
    return summary


# ---------------------------------------------------------------------------
# Grade mode (H3)


def load_config(path: Path, expected_sha256: str) -> dict[str, Any]:
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected_sha256:
        raise AuditError("config does not match the approved SHA-256")
    config = json.loads(data.decode("utf-8"))
    base = path.parent
    for key in ("plan", "parents_csv", "history_exposure", "pilot_ledger", "p0_manifest"):
        ref = config[key]
        target = (base / ref["path"]).resolve()
        if hashlib.sha256(target.read_bytes()).hexdigest() != ref["sha256"]:
            raise AuditError(f"config reference {key} does not match its pinned SHA-256")
        config[key]["resolved"] = str(target)
    config["sha256"] = expected_sha256
    return config


def scope_parents(config: Mapping[str, Any]) -> tuple[list[dict[str, str]], dict[str, set[str]]]:
    with open(config["parents_csv"]["resolved"], encoding="utf-8") as stream:
        allocated = list(csv.DictReader(stream))
    history = json.loads(Path(config["history_exposure"]["resolved"]).read_text(encoding="utf-8"))
    mini = set(history["historical_exclusion_source"]["known_mini_parents"])
    excluded = list(history["formal_role_exclusions"]["B_union"]["parents"])
    panel = set(history["formal_role_exclusions"]["all_roles_D0_V0_A_B"]["parents"])
    pilot = set(history["formal_role_exclusions"]["B_only_from_engineering_exposure"]["parents"])
    parents = [{"recording_id": row["recording_id"], "role": row["role"], "ex": "", "mini": str(row["recording_id"] in mini),
                "panel": "", "pilot": ""} for row in allocated]
    parents += [{"recording_id": rid, "role": "EXCLUDED", "ex": "True", "mini": str(rid in mini), "panel": str(rid in panel),
                 "pilot": str(rid in pilot)} for rid in excluded]
    ids = [p["recording_id"] for p in parents]
    if len(ids) != len(set(ids)):
        raise AuditError("allocated parents and exclusions overlap")
    return parents, {"mini": mini, "panel": panel, "pilot": pilot}


def load_token_map(path: Path | None) -> dict[tuple[str, str], dict[str, str]]:
    if path is None or not path.exists():
        return {}
    with path.open(encoding="utf-8") as stream:
        return {(row["kind"], row["value"]): row for row in csv.DictReader(stream)}


def resolve(hit: Mapping[str, Any], token_map: Mapping[tuple[str, str], Mapping[str, str]]) -> str | None:
    direct = parent_of(hit["kind"], hit["value"])
    if direct:
        return direct
    if hit["kind"] in ("tok16", "tok12"):
        row = token_map.get((hit["kind"], hit["value"]))
        return row["parent"] if row and row.get("status") == "mapped" and row.get("parent") else None
    return None


def candidate_set(container: str, in_scope: set[str], mini: set[str], proven: Sequence[str]) -> set[str]:
    """Plan section 5 / 13.2: mini parents only for containers proved (and pre-registered) to derive from the mini root."""
    if any(container == item or (item.endswith("/") and container.startswith(item)) for item in proven):
        return in_scope & mini
    return set(in_scope)


def index_channel(hits, containers, git_paths, id_orders, pilot_pairs, cache_path, rows_expected) -> dict[str, Any]:
    """Plans 12.6 and 13.2: upstream (E0), cache-mapped (E3 + U on the cache candidates), or U for all."""
    index_files = sorted({h["path"] for h in hits if h["kind"] == "index" and h["channel"] in ("path", "git") and h["context"] != "self"})
    times = {row["path"]: int(row["mtime_ns"]) // 1_000_000_000 for row in containers if row.get("mtime_ns")}
    token_artifacts = {h["path"] for h in hits if h["kind"] in ("tok16", "tok12") and h["channel"] in ("path", "git")
                       and h["context"] in E3_PATH_CONTEXTS}
    candidates = []
    for path in token_artifacts:
        if git_paths.get(path, {}).get("first") is not None:
            candidates.append(git_paths[path]["first"])
        if path in times:
            candidates.append(times[path])
    if cache_path in times:
        candidates.append(times[cache_path])
    earliest_local = min(candidates) if candidates else None
    order = list(id_orders.get(cache_path, []))
    reproduces = (len(order) == rows_expected and bool(pilot_pairs)
                  and all(index < len(order) and order[index] == token for index, token in pilot_pairs.items()))
    decisions = {}
    for path in index_files:
        first = git_paths.get(path, {}).get("first")
        if first is not None and earliest_local is not None and first < earliest_local:
            decisions[path] = "upstream"
        elif reproduces:
            decisions[path] = "cache_mapped"
        else:
            decisions[path] = "u_all"
    return {"earliest_local_token_artifact": earliest_local, "cache_rows": len(order), "cache_rows_expected": rows_expected,
            "cache_order_reproduces_pilot": reproduces, "decisions": decisions, "order": order, "cache_path": cache_path}


def grade(hits, parents, *, token_map, mini: set[str], proven: Sequence[str] = (), index_info: Mapping[str, Any] | None = None,
          e2_parents: Mapping[str, str] | None = None, only_prefixes: Sequence[str] | None = None) -> dict[str, dict[str, Any]]:
    """Per-parent evidence level, E3 subtypes, contexts, channels and U flag; levels can only be raised by e2_parents."""
    in_scope = {row["recording_id"] for row in parents}
    state = {pid: {"level": "E0", "e3_path": False, "e3_content": False, "e3_unparsed": False, "e2": "", "u_flag": False,
                   "u_causes": set(), "evidence": set(), "contexts": set(), "channels": set()} for pid in in_scope}

    def allowed(path: str) -> bool:
        return only_prefixes is None or any(path == p or path.startswith(p.rstrip("/") + "/") for p in only_prefixes)

    def raise_to(pid: str, level: str, hit: Mapping[str, Any], context: str) -> None:
        entry = state[pid]
        if LEVEL_ORDER[level] > LEVEL_ORDER[entry["level"]]:
            entry["level"] = level
        if context in E3_PATH_CONTEXTS:
            entry["e3_path"] = True
        elif context in E3_CONTENT_CONTEXTS:
            entry["e3_content"] = True
        elif context in E3_UNPARSED_CONTEXTS:
            entry["e3_unparsed"] = True
        entry["evidence"].add(hit["path"])
        entry["contexts"].add(context)
        entry["channels"].add(hit["channel"])

    relevant = [h for h in hits if h["context"] != "self" and allowed(h["path"])]
    u_containers: set[str] = set()
    u_all_causes: set[str] = set()
    cache_mapped_used = False
    decisions = (index_info or {}).get("decisions", {})
    order = (index_info or {}).get("order", [])
    for hit in relevant:
        if hit["kind"] == "index":
            decision = decisions.get(hit["path"], "u_all")
            if decision == "upstream":
                continue
            if decision == "cache_mapped":
                cache_mapped_used = True
                position = int(hit["value"])
                if position >= len(order):
                    u_all_causes.add("index_out_of_range")  # never silently ignored (13.2)
                    continue
                row = token_map.get(("tok16", order[position]))
                pid = row["parent"] if row and row.get("status") == "mapped" else None
                if pid in state and hit["context"] in E3_PATH_CONTEXTS:
                    raise_to(pid, "E3", hit, "index_media")
                elif pid is None:
                    u_all_causes.add("index_row_unmapped")
                continue
            u_all_causes.add("index_list_unproven")
            continue
        pid = resolve(hit, token_map)
        if pid is None:
            if hit["kind"] in ("tok16", "tok12") and hit.get("id_field"):
                u_containers.add(hit["path"])
            continue
        if pid not in state:
            continue
        context = hit["context"]
        level = "E3" if context in E3_CONTEXTS else ("E2" if context in E2_CONTEXTS else "E1")
        raise_to(pid, level, hit, context)
    for pid, label in (e2_parents or {}).items():
        if pid in state:
            state[pid]["e2"] = label
            if LEVEL_ORDER[state[pid]["level"]] < LEVEL_ORDER["E2"]:
                state[pid]["level"] = "E2"
    for pid in state:
        state[pid]["u_causes"].update(u_all_causes)
    for container in u_containers:
        for pid in candidate_set(container, in_scope, mini, proven):
            state[pid]["u_causes"].add("unmapped_id_token")
    if cache_mapped_used and index_info is not None:
        for pid in candidate_set(index_info["cache_path"], in_scope, mini, proven):
            state[pid]["u_causes"].add("index_cache_candidates")
    for entry in state.values():
        entry["u_flag"] = bool(entry["u_causes"])
    return state


def controls(*, hits, containers, parents, token_map, mini, config, pilot_tokens, id_orders, git_status, unreadable, graded,
             index_info) -> dict[str, Any]:
    """Pre-registered controls (plan 6.1, 11.3, 12.5, 13.2); all must pass for a complete audit."""
    proven = config.get("mini_proven_containers", [])
    pilot_parents = sorted(set(pilot_tokens.values()))
    pc1 = sum(1 for token, parent in pilot_tokens.items()
              if token_map.get(("tok16", token), {}).get("status") == "mapped" and token_map[("tok16", token)]["parent"] == parent)
    restricted = grade(hits, parents, token_map=token_map, mini=mini, proven=proven, only_prefixes=config["pc2_dirs"])
    pc2_channels: dict[str, int] = {}
    for parent in pilot_parents:
        for channel in restricted.get(parent, {}).get("channels", set()):
            pc2_channels[channel] = pc2_channels.get(channel, 0) + 1
    pc2 = sum(1 for parent in pilot_parents if restricted.get(parent, {}).get("level") == "E3")
    cache_tokens = set(id_orders.get(config["cache_path"], []))
    dir_tokens = {h["value"] for h in hits if h["kind"] == "tok16" and h["channel"] == "path"
                  and any(h["path"].startswith(d) for d in config["token_dirs"])}
    media = []
    for prefix in config["media_prefixes"]:
        row = token_map.get(("tok12", prefix), {})
        parent = row.get("parent") if row.get("status") == "mapped" else None
        media_hit = any(h["kind"] == "tok12" and h["value"] == prefix and h["context"] == "media_path" for h in hits)
        media.append({"prefix": prefix, "parent": parent, "media_hit": media_hit,
                      "ok": bool(parent and media_hit and graded.get(parent, {}).get("e3_path"))})
    panel = {p["recording_id"] for p in parents if p.get("panel") == "True"}
    decimal_results = {row["path"] for row in containers if str(row.get("has_decimal")) == "True" and row.get("role") == "result"
                       and str(row.get("self")) != "True"}
    panel_checked: set[tuple[str, str]] = set()
    panel_failures: set[tuple[str, str]] = set()
    for h in hits:  # per file (13.2): a weak context in one file is not masked by E3 elsewhere
        pid = parent_of(h["kind"], h["value"])
        if pid in panel and h["path"] in decimal_results and not h["channel"].endswith("path") and h["channel"] not in ("path", "git"):
            panel_checked.add((pid, h["path"]))
            if h["context"] not in E3_CONTEXTS:
                panel_failures.add((pid, h["path"]))
    channel_counts: dict[str, int] = {}
    for h in hits:
        channel_counts[h["channel"]] = channel_counts.get(h["channel"], 0) + 1
    result = {
        "pc1_pilot_token_map": {"matched": pc1, "required": len(pilot_tokens), "pass": pc1 == len(pilot_tokens) > 0},
        "pc2_pilot_parents_e3_from_history_only": {"e3": pc2, "required": len(pilot_parents), "by_channel": pc2_channels,
                                                   "pass": pc2 == len(pilot_parents) > 0},
        "cache_channel": {"pilot_tokens_recovered": len(cache_tokens & set(pilot_tokens)), "required": len(pilot_tokens),
                          "cache_rows": len(id_orders.get(config["cache_path"], [])), "cache_rows_expected": config["cache_rows_expected"],
                          "cache_minus_token_dirs": len(cache_tokens - dir_tokens), "token_dirs_minus_cache": len(dir_tokens - cache_tokens),
                          "order_reproduces_pilot": bool(index_info.get("cache_order_reproduces_pilot")),
                          "pass": (bool(pilot_tokens) and set(pilot_tokens) <= cache_tokens
                                   and len(id_orders.get(config["cache_path"], [])) == config["cache_rows_expected"]
                                   and bool(index_info.get("cache_order_reproduces_pilot")))},
        "media_channel": {"prefixes": media, "pass": bool(media) and all(item["ok"] for item in media)},
        "index_channel": {k: v for k, v in index_info.items() if k not in ("order",)} | {"pass": True},
        "panel_classifier": {"checked_file_pairs": len(panel_checked), "failures": sorted(f"{p} @ {f}" for p, f in panel_failures),
                             "pass": not panel_failures},
        "git": {"status": git_status, "pass": git_status in ("ok", "no_git_directory")},
        "walk": {"unreadable": len(unreadable), "pass": not unreadable},
        "hits_by_channel": {"counts": dict(sorted(channel_counts.items())), "pass": True},
    }
    result["complete"] = all(item["pass"] for item in result.values() if isinstance(item, dict))
    return result


def _sha(path: Path | None) -> str | None:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path is not None and path.exists() else None


def run_grade(config_path: Path, config_sha256: str, scan_dir: Path, map_dir: Path | None, out_dir: Path,
              e2_path: Path | None = None) -> dict[str, Any]:
    config = load_config(config_path, config_sha256)
    scan_summary = json.loads((scan_dir / "scan_summary.json").read_text(encoding="utf-8"))
    if scan_summary.get("provenance", {}).get("config_sha256") != config_sha256:
        raise AuditError("the scan was produced under a different config")
    if scan_summary.get("tool_sha256") != _tool_sha256():
        raise AuditError("the scan was produced by a different tool version")
    map_summary = None
    if map_dir is not None:
        map_summary = json.loads((map_dir / "mini_map_summary.json").read_text(encoding="utf-8"))
        if map_summary.get("tool_sha256") != _tool_sha256():
            raise AuditError("the mini map was produced by a different tool version")
        if map_summary.get("provenance", {}).get("config_sha256") != config_sha256:
            raise AuditError("the mini map was produced under a different config")
        if map_summary.get("provenance", {}).get("hits_sha256") != _sha(scan_dir / "hits.jsonl"):
            raise AuditError("the mini map was built from a different scan")
    parents, groups = scope_parents(config)
    hits = [json.loads(line) for line in (scan_dir / "hits.jsonl").read_text(encoding="utf-8").splitlines() if line]
    with (scan_dir / "containers.csv").open(encoding="utf-8") as stream:
        containers = list(csv.DictReader(stream))
    git = json.loads((scan_dir / "git_paths.json").read_text(encoding="utf-8"))
    id_orders = json.loads((scan_dir / "id_token_order.json").read_text(encoding="utf-8"))
    unreadable = json.loads((scan_dir / "unreadable.json").read_text(encoding="utf-8"))
    token_map = load_token_map(map_dir / "token_map.csv" if map_dir else None)
    ledger = json.loads(Path(config["pilot_ledger"]["resolved"]).read_text(encoding="utf-8"))
    pilot_tokens = {r["scenario_token"]: r["parent"] for r in ledger["records"]}
    pilot_pairs = {int(r["index"]): r["scenario_token"] for r in ledger["records"]}
    e2 = json.loads(e2_path.read_text(encoding="utf-8")) if e2_path else {}
    if any(label not in ("E2", "E2-inferred") for label in e2.values()):
        raise AuditError("E2 labels must be E2 or E2-inferred")
    static_proven = list(config.get("mini_proven_containers", []))
    conditional = []
    for container in config.get("mini_proven_if_all_rows_map", []):
        rows = id_orders.get(container, [])
        linked = sum(1 for token in rows
                     if token_map.get(("tok16", token), {}).get("status") == "mapped"
                     and token_map[("tok16", token)].get("parent") in groups["mini"]
                     and "lidar_pc" in (token_map[("tok16", token)].get("tables") or "").split("|"))
        complete = any(row["path"] == container and str(row.get("parse_failed")) != "True" and str(row.get("structural_bound")) != "True"
                       and "ItemBound" not in (row.get("scan_status") or "") for row in containers)  # a partly read container proves nothing
        conditional.append({"container": container, "rows": len(rows), "rows_linked_to_mini_through_lidar_pc": linked,
                            "read_completely": complete, "proven": complete and bool(rows) and linked == len(rows)})
    proven = static_proven + [item["container"] for item in conditional if item["proven"]]
    config = {**config, "mini_proven_containers": proven}  # controls see the same effective list
    info = index_channel(hits, containers, git.get("paths", {}), id_orders, pilot_pairs, config["cache_path"], config["cache_rows_expected"])
    graded = grade(hits, parents, token_map=token_map, mini=groups["mini"], proven=proven, index_info=info, e2_parents=e2)
    control = controls(hits=hits, containers=containers, parents=parents, token_map=token_map, mini=groups["mini"], config=config,
                       pilot_tokens=pilot_tokens, id_orders=id_orders, git_status=git.get("status"), unreadable=unreadable,
                       graded=graded, index_info=info)
    provenance = {"tool_sha256": _tool_sha256(), "config_sha256": config_sha256,
                  "mini_map_summary_sha256": _sha(map_dir / "mini_map_summary.json") if map_dir else None,
                  "hits_sha256": _sha(scan_dir / "hits.jsonl"), "containers_sha256": _sha(scan_dir / "containers.csv"),
                  "scan_summary_sha256": _sha(scan_dir / "scan_summary.json"),
                  "token_map_sha256": _sha(map_dir / "token_map.csv") if map_dir else None, "e2_file_sha256": _sha(e2_path)}
    bound = sorted(row["path"] for row in containers
                   if str(row.get("structural_bound")) == "True" or "ItemBound" in (row.get("scan_status") or ""))
    return write_grade_outputs(out_dir, parents, graded, control, info, provenance,
                               extra={"structural_bound_files": bound,
                                      "mini_proven_containers_effective": {"static": static_proven, "conditional": conditional}})


def write_grade_outputs(out_dir: Path, parents, graded, control, index_info=None, provenance=None, extra=None) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=False)
    fields = ["recording_id", "role", "ex", "mini", "panel", "pilot", "level", "e3_path", "e3_content", "e3_unparsed", "e2", "u_flag",
              "u_causes", "contexts", "channels", "evidence_files", "evidence_examples"]
    u_by_cause: dict[str, dict[str, int]] = {}
    summary: dict[str, dict[str, int]] = {}
    with (out_dir / "parent_exposure.csv").open("w", encoding="utf-8", errors="backslashreplace", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for row in parents:
            state = graded[row["recording_id"]]
            evidence = sorted(state["evidence"])
            writer.writerow({"recording_id": row["recording_id"], "role": row["role"], "ex": row.get("ex", ""), "mini": row.get("mini", ""),
                             "panel": row.get("panel", ""), "pilot": row.get("pilot", ""), "level": state["level"], "e3_path": state["e3_path"],
                             "e3_content": state["e3_content"], "e3_unparsed": state["e3_unparsed"], "e2": state["e2"], "u_flag": state["u_flag"],
                             "u_causes": "|".join(sorted(state.get("u_causes", ()))),
                             "contexts": "|".join(sorted(state["contexts"])), "channels": "|".join(sorted(state["channels"])),
                             "evidence_files": len(evidence), "evidence_examples": " | ".join(evidence[:3])})
            cell = summary.setdefault(row["role"], {})
            key = state["level"] + ("+U" if state["u_flag"] else "")
            cell[key] = cell.get(key, 0) + 1
            for cause in state.get("u_causes", ()):
                causes = u_by_cause.setdefault(row["role"], {})
                causes[cause] = causes.get(cause, 0) + 1
    (out_dir / "controls.json").write_text(json.dumps(control, indent=2, sort_keys=True, default=sorted), encoding="utf-8")
    if index_info is not None:
        (out_dir / "index_channel.json").write_text(json.dumps({k: v for k, v in index_info.items() if k != "order"}, indent=2, sort_keys=True),
                                                    encoding="utf-8")
    report = {"schema": TOOL_ID + "_grade", "by_role": summary, "u_by_cause": u_by_cause, "audit_complete": control["complete"],
              "provenance": provenance or {},
              "disclosed_limitations": list(DISCLOSED_LIMITATIONS), **(extra or {})}
    (out_dir / "grade_summary.json").write_text(json.dumps(report, indent=2, sort_keys=True), encoding="utf-8")
    return report


# ---------------------------------------------------------------------------
# CLI


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    for mode in ("scan", "mini-map", "grade"):
        p = sub.add_parser(mode)
        p.add_argument("--config", type=Path, required=True)
        p.add_argument("--config-sha256", required=True)
        p.add_argument("--out", type=Path, required=True)
    sub.choices["scan"].add_argument("--root", type=Path, required=True)
    sub.choices["mini-map"].add_argument("--mini-root", type=Path, required=True)
    sub.choices["mini-map"].add_argument("--hits", type=Path, required=True)
    sub.choices["grade"].add_argument("--scan-dir", type=Path, required=True)
    sub.choices["grade"].add_argument("--map-dir", type=Path)
    sub.choices["grade"].add_argument("--e2-file", type=Path)
    for mode in ("scan", "mini-map", "grade"):
        sub.choices[mode].add_argument("--tool-sha256", required=True, help="SHA-256 of this script, checked before any work")
        sub.choices[mode].add_argument("--tool-path", type=Path, help="the script file; when given, it must match as well")
    args = parser.parse_args(argv)
    global TOOL_SHA256
    declared = args.tool_sha256.lower()
    if not re.fullmatch(r"[0-9a-f]{64}", declared):
        raise AuditError("--tool-sha256 must be 64 hex digits")
    here = globals().get("__file__") or ""  # "<stdin>" (or absent) when the script arrives on stdin
    if here != "<stdin>" and os.path.isfile(here):
        running = Path(here).read_bytes()
    else:  # plan 4: the script was redirected from a file; hash the bytes Python read from it
        if not stat.S_ISREG(os.fstat(0).st_mode):
            raise AuditError("the script must be redirected from a file (stdin is not a regular file)")
        os.lseek(0, 0, os.SEEK_SET)
        chunks = []
        while True:
            chunk = os.read(0, 1 << 20)
            if not chunk:
                break
            chunks.append(chunk)
        running = b"".join(chunks)
    if hashlib.sha256(running).hexdigest() != declared:
        raise AuditError("the running script differs from --tool-sha256")
    if args.tool_path is not None and hashlib.sha256(args.tool_path.read_bytes()).hexdigest() != declared:
        raise AuditError("--tool-path differs from --tool-sha256")
    TOOL_SHA256 = declared
    config = load_config(args.config, args.config_sha256)
    out_real = os.path.normcase(os.path.realpath(args.out))
    for protected in (config["project_root_wsl"], config["mini_root_wsl"]):
        for candidate in {os.path.normcase(os.path.abspath(protected)), os.path.normcase(os.path.realpath(protected))}:
            try:
                inside = os.path.commonpath([out_real, candidate]) == candidate
            except ValueError:  # different drives
                inside = False
            if inside:
                raise AuditError("output directory must be outside the project and mini roots")
    if args.mode == "grade":
        report = run_grade(args.config, args.config_sha256, args.scan_dir, args.map_dir, args.out, args.e2_file)
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0
    if args.mode == "scan" and str(args.root) != config["project_root_wsl"]:
        raise AuditError("scan root differs from the configured project root")
    if args.mode == "mini-map" and str(args.mini_root) != config["mini_root_wsl"]:
        raise AuditError("mini root differs from the configured mini root")
    if not Path("/proc/self/io").exists():
        raise AuditError("/proc/self/io is required; run on the declared Linux host")
    if args.mode == "scan":
        limits = config["scan_limits"]
        manifest = json.loads(Path(config["p0_manifest"]["resolved"]).read_text(encoding="utf-8"))
        p0 = {item["path"]: item.get("sha256") for item in manifest["files"]}
        summary = scan(args.root, args.out, self_prefixes=config["self_prefixes"], input_paths=config["input_paths"], p0_paths=p0,
                       size_cap=limits["size_cap_mib"] * 1024 * 1024, max_read_bytes=limits["max_read_mib"] * 1024 * 1024,
                       deadline=time.monotonic() + limits["timeout_seconds"] - 5,
                       provenance={"config_sha256": args.config_sha256, "p0_manifest_sha256": config["p0_manifest"]["sha256"]})
    else:
        limits = config["mini_limits"]
        summary = mini_map(args.mini_root, args.hits, args.out, expected_dbs=config["mini_expected_dbs"],
                           max_read_bytes=limits["max_read_mib"] * 1024 * 1024, deadline=time.monotonic() + limits["timeout_seconds"] - 5,
                           provenance={"config_sha256": args.config_sha256})
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, sqlite3.Error, AuditError, ValueError, KeyError) as exc:
        print(f"BLOCKED: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(2)
