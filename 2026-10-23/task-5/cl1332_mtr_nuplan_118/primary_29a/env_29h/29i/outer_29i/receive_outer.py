"""Offline receipt check for the separately authorized P06 observation only.
Inputs are original wrapper bytes. Channel authentication and all issuance
decisions stay outside. No program or candidate from these inputs is run.
"""
from datetime import datetime, timedelta
import hashlib
import json
import re

REQUEST = "ecac1d6bb6e00bc26b57cc259d5232e9f2d541f8fdccb12f31eeb6085da8539a"
ROOTS = ("/home/thsxw/cl131/cl149_gate", "/home/thsxw/cl131/formal_s20261007/code")
NAMES = ("cl149_gate", "cl131", "cl131.common", "cl131.scoring")
ORIGIN = "P06_29I_241_OUTER_118"
STOPS = frozenset(("NOT_DIRECTORY", "CHANGED", "LINK", "NOT_SINGLE_SOURCE", "ROOT_ALIAS",
                   "MISSING", "AMBIGUOUS", "PARENT", "ALIAS", "SHORT", "LONG",
                   "OS_ERROR", "UNKNOWN", "CLOSE"))


class Hold(Exception):
    """Stop at the first invalid administrative fact."""


def need(ok, reason):
    if not ok:
        raise Hold(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def unique(fields):
    result = dict(fields)
    need(len(result) == len(fields), "duplicate")
    return result


def receive(request, logged_request, stdout, stderr, metadata, *, number, meta_sha, start, until):
    """number, metadata digest and authorized Taipei window come from the holder."""
    try:
        return _verify(request, logged_request, stdout, stderr, metadata,
                       number, meta_sha, start, until)
    except (ValueError, TypeError, KeyError, OverflowError, UnicodeError, RecursionError):
        raise Hold("format") from None


def _verify(request, logged, so, se, meta, number, pin, start, until):
    need(all(type(b) is bytes for b in (request, logged, so, se, meta)), "bytes")
    need(type(number) is int and number > 0 and sha(meta) == pin, "receipt")
    need(sha(request) == REQUEST and logged == request.replace(b"\n", b"\r\n"), "request")
    m = json.loads(meta.decode("utf-8"), object_pairs_hook=unique)
    need(type(m) is dict and set(m) == set("n host start end rc request_sha256 stdout_sha256 stderr_sha256".split()), "fields")
    need(m["request_sha256"] == REQUEST and m["stdout_sha256"] == sha(so)
         and m["stderr_sha256"] == sha(se) and se == b"", "streams")
    need(type(m["n"]) is int and m["n"] == number and m["host"] == "10.4.42.241", "channel")
    times = [datetime.fromisoformat(t) for t in (start, m["start"], m["end"], until)]
    need(all(t.utcoffset() == timedelta(hours=8) for t in times)
         and times[0] <= times[1] <= times[2] < times[3], "window")
    need(type(m["rc"]) is int and m["rc"] in (0, 1), "exit")
    frame = json.loads(so.decode("ascii"), object_pairs_hook=unique)
    need(type(frame) is dict and set(frame) == {"origin", "state", "records"}
         and frame["origin"] == ORIGIN and so == (json.dumps(frame, sort_keys=True,
             separators=(",", ":"), allow_nan=False) + "\n").encode("ascii"), "frame")
    data, state = frame["records"], frame["state"]
    if m["rc"] == 1:
        need(data is None and state in STOPS, "stop")
        return dict(state="HOLD", reason=state, sources=None)
    need(state == "SOURCE_BYTES" and type(data) is list and len(data) == len(NAMES), "incomplete")
    records = {}
    for name, row in zip(NAMES, data):
        need(type(row) is list and len(row) == 4, "row")
        root, form, size, digest = row
        need(all(type(i) is int and i in (0, 1) for i in (root, form)), "location")
        need(type(size) is int and size >= 0 and type(digest) is str
             and re.fullmatch("[0-9a-f]{64}", digest)
             and (size == 0) == (digest == sha(b"")), "identity")
        file = ROOTS[root] + "/" + name.replace(".", "/") + (".py", "/__init__.py")[form]
        records[name] = dict(path=file, size=size, sha256=digest)
    need(data[1][1] == 1 and data[1][0] == data[2][0] == data[3][0], "parent")
    return dict(state="STATIC_SOURCES_ONLY", reason=None, sources=records)
