"""In-memory NDPNet T1 training adapter for the frozen K31 parent.

No credentials, file access, dispatch or scoring. The original registrar verifies
the admission independently, including the formal inventory -> source map link.
Supply the three methods on the original runtime. Supply only immutable bytes
from the original authenticated 241 receiver via load_once, after release.
"""
import hashlib
import io
import json
import re
import zipfile

import numpy as np

SEEDS = (20261006, 20261007, 20261008)
KEYS = tuple(map(str, SEEDS))
TRAIN = "6bded4adb96276c17adfe82783b4007253efda4cb0ecec0df2b25c3ce51ed706"
MATCH = "265e7ea7f9b6b16b7f2f27366dadbfc281419300707457eb0ee1ef5a2da0537e"
SOURCE_MAP = "72a19d104199d4acf80bda8c727ce51a40a96c73906b92a615231c8d15c144ef"
READER = "710656ec98e4f919e961687d5b7f179099fa06933a0c17a1ec05d8943b70014e"
SIGN = "fde20764bbc627d63b91b5f3103d26d6399508d6ae219927220ad1e90f174b6a"
ROOT = "/home/thsxw/womd_recv_v1/ctrain/"
FRAME = "heading frame at raw frame 20: +x forward, +y left; frames raw 21..50; metres"
RULE = "quantile linear; searchsorted side right; median; v0 >= 0.5; fewer than 5 stops"


def need(ok):
    if not ok:
        raise ValueError("NDPNet training binding rejected")


def sha(raw):
    need(type(raw) is bytes)
    return hashlib.sha256(raw).hexdigest()


def token(h):
    need(type(h) is str and re.fullmatch("[0-9a-f]{64}", h) and int(h, 16))
    return h


def _unique(items):
    obj = dict(items)
    need(len(obj) == len(items))
    return obj


def _names(s):
    return (f"C_TRAIN_ndpnet_{s}_META.json", f"C_TRAIN_ndpnet_{s}.npz",
            f"RECORDS_ndpnet_{s}.npz")


def catalog(train_refs, source_match):
    """PC-safe identity reconciliation. Neither source is an authorization."""
    need(sha(train_refs) == TRAIN and sha(source_match) == MATCH)
    refs = json.loads(train_refs, object_pairs_hook=_unique)
    match = json.loads(source_match, object_pairs_hook=_unique)
    need(refs["signed"] == SIGN and refs["root"] == match["calibration_root"] == ROOT)
    need(refs["marker"] == match["landed_marker_sha"])
    need(match["model"] == "NDPNet" and set(match["by_seed"]) == set(KEYS))
    files = {}
    for s in KEYS:
        row = match["by_seed"][s]
        need(row["historical_241"]["checkpoint"] == row["producer243"]["checkpoint_sha256"])
        need(set(row["calibration_files"]) == set(_names(s)))
        for name, item in row["calibration_files"].items():
            need(item["sha256"] == refs["files"][name] and item["bytes"] > 0)
            files[name] = token(item["sha256"])
    need(len(files) == 9)
    return match["by_seed"], files, token(refs["marker"])


def _profile(row):
    if row == {"status": "pending"}:
        return dict(row)
    need(set(row) == {"status", "origin_verified", "summary_only", "reference"})
    need(row["status"] == "accepted_aggregate")
    need(row["origin_verified"] is True and row["summary_only"] is True)
    token(row["reference"])
    return dict(row)


def _join(cfg, pin, admission, rows, files, marker):
    need(admission["binding"] == token(pin))
    need(admission["source_map_sha256"] == SOURCE_MAP)
    need(token(cfg["numeric_inventory_sha256"]) != SOURCE_MAP)
    need(admission["marker_sha256"] == marker and admission["files"] == files)
    need(set(admission["profiles"]) == set(cfg["ledgers"]) == set(KEYS))
    need(cfg["training_status"] == {s: "available" for s in KEYS})
    profiles = {}
    for s in KEYS:
        need(cfg["ledgers"][s] == rows[s]["historical_241"])
        profiles[s] = _profile(admission["profiles"][s])
    return profiles


def bind(cfg, pin, *, train_refs, source_match, admission, load_once):
    """No table fetch here. Both approvals and the one-use boundary stay external."""
    need(cfg["scope"] == "T1" and cfg["model"] == "NDPNet" and cfg["review_only"] is False)
    need(sha(json.dumps(cfg, sort_keys=True, ensure_ascii=False, allow_nan=False).encode()) == token(pin))
    code = json.dumps(cfg["code"], sort_keys=True, separators=(",", ":")).encode() + b"\n"
    need(sha(code) == READER and cfg["train_sha"] == TRAIN and callable(load_once))
    rows, files, marker = catalog(train_refs, source_match)
    profiles = _join(cfg, pin, admission, rows, files, marker)
    return _Training(pin, rows, profiles, load_once)


def _decode(seed, row, fetch):
    meta_name, table_name, record_name = _names(seed)
    expected = row["calibration_files"]
    ck = row["historical_241"]["checkpoint"]

    def take(name):
        raw = fetch(name)
        need(sha(raw) == expected[name]["sha256"] and len(raw) == expected[name]["bytes"])
        return raw

    meta = json.loads(take(meta_name), object_pairs_hook=_unique)
    need(meta["model"] == "ndpnet" and type(meta["seed"]) is int and meta["seed"] == seed)
    need(meta["weight_sha256"] == ck and meta["table_sha256"] == expected[table_name]["sha256"])
    need(meta["records_sha256"] == expected[record_name]["sha256"])
    need(meta["frame"] == FRAME and meta["rule"] == RULE)
    hist = row["counts_evidence_only"]
    for k, n in (("roots", 100), ("records", hist["selected"]),
                 ("selected", hist["selected"]), ("used", hist["used"])):
        need(type(meta[k]) is int and meta[k] == n)
    support = meta["per_stratum"]
    need(type(support) is list and len(support) == 10)
    need(all(type(n) is int and n >= 5 for n in support))
    need(sum(support) == meta["used"] and support == hist["per_stratum"])
    bins = meta["v0_counts_1mps"]
    need(type(bins) is list and len(bins) == 31 and all(type(n) is int and n >= 0 for n in bins))
    need(sum(bins) == meta["used"])
    raw = take(table_name)
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        need(sorted(z.namelist()) == ["cuts.npy", "values.npy"])
        need(all(item.compress_type == zipfile.ZIP_STORED for item in z.infolist()))
    with np.load(io.BytesIO(raw), allow_pickle=False) as pack:
        cuts, values = pack["cuts"], pack["values"]
    for a, shape in ((cuts, (9,)), (values, (10, 30, 2))):
        need(a.dtype == np.dtype("<f8") and a.shape == shape and np.isfinite(a).all())
        a.setflags(write=False)
    need(cuts[0] >= 0.5 and not np.any(np.diff(cuts) < 0) and np.any(values))
    return dict(model="NDPNet", seed=seed, checkpoint=ck, support=tuple(support),
                cuts=cuts, values=values)


class _Training:
    """Same order as main.execute. A failed call cannot be retried on this object."""
    def __init__(self, pin, rows, profiles, load_once):
        self._pin, self._rows, self._profiles = pin, rows, profiles
        self._fetch = load_once
        self._next = 0

    def _enter(self, phase, seed):
        index, self._next = self._next, -1
        need(0 <= index < 9 and index % 3 == phase)
        need(type(seed) is int and seed == SEEDS[index // 3])
        return index, self._rows[str(seed)]

    def training_disposition(self, pin, seed, status):
        i, _ = self._enter(0, seed)
        need(pin == self._pin and status == "available")
        self._next = i + 1
        return True

    def bound_table(self, train_sha, model, seed, checkpoint):
        i, row = self._enter(1, seed)
        need(train_sha == TRAIN and model == "NDPNet" and checkpoint == row["historical_241"]["checkpoint"])
        try:
            table = _decode(seed, row, self._fetch)
        except Exception:
            raise ValueError("NDPNet training table rejected") from None
        need(self._next == -1)
        self._next = i + 1
        return table

    def training_profile_disposition(self, pin, seed, checkpoint):
        i, row = self._enter(2, seed)
        need(pin == self._pin and checkpoint == row["historical_241"]["checkpoint"])
        result = dict(self._profiles[str(seed)], binding=pin, seed=seed, checkpoint=checkpoint)
        self._next = i + 1
        return result

    def finish(self):
        need(self._next == 9)
        return True
