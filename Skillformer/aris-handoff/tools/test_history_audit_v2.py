#!/usr/bin/env python3
"""Synthetic tests for history_audit_v2 (version 1 tests plus amendment A2 and A3); no real project tree, nuPlan data, server or network."""

from __future__ import annotations

import csv
import gzip
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import pickle
import re
import shutil
import sqlite3
import struct
import subprocess
import tarfile
import tempfile
import bz2
import lzma
import sys
import time
import types
import unittest
import zlib
from unittest import mock
import zipfile

try:
    import numpy as np  # only to build realistic synthetic pickles; the tool never imports it
except ImportError:  # pragma: no cover - WSL system Python without numpy
    np = None
try:
    import pandas as pd
except ImportError:  # pragma: no cover
    pd = None


def _load():
    spec = importlib.util.spec_from_file_location("history_audit_v2", Path(__file__).with_name("history_audit_v2.py"))
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


H = _load()
SENTINEL = 0.3333333333333333  # its digits must never reach an output
SENTINEL_DIGITS = "3333333333333333"
TOK_A = "005fd0f78d2c5056"
TOK_B = "1a2b3c4d5e6f7081"
TOK_C = "c5fb9629a6ee0001"
TOK_D = "c5fb9629a6ee0002"  # shares the 12-hex prefix with TOK_C
TOK_E = "deadbeef00112233"  # never in the mini map
LOG_A = "2021.08.17.16.57.11_veh-08"
LOG_B = "2021.06.09.17.23.18_veh-38"
LOG_C = "2021.07.16.18.06.21_veh-38"
LOG_P = "2021.05.12.22.28.35_veh-35"  # a panel parent in the grade fixtures


def counter_reader():
    state = {"read_bytes": 0, "rchar": 0}

    def reader():
        state["read_bytes"] += 10
        state["rchar"] += 10
        return dict(state)
    return reader


def read_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def all_output_text(directory: Path) -> str:
    return "\n".join(p.read_bytes().decode("utf-8", "ignore") for p in sorted(directory.rglob("*")) if p.is_file())


def _without_numbers(node):
    if isinstance(node, dict):
        return {k: _without_numbers(v) for k, v in node.items()}
    if isinstance(node, list):
        return [_without_numbers(v) for v in node]
    return None if isinstance(node, (int, float)) and not isinstance(node, bool) else node


def content_output_text(directory: Path) -> str:
    """Output text minus the run's own metadata (file sizes, times, wall time, hashes), which may contain any digits."""
    parts = []
    for path in sorted(directory.rglob("*")):
        if not path.is_file():
            continue
        if path.name == "containers.csv":
            drop = ("size_bytes", "mtime_ns", "ctime_ns", "atime_ns_before", "sha256")
            parts.append(json.dumps([{k: v for k, v in row.items() if k not in drop} for row in read_csv(path)]))
        elif path.name == "scan_summary.json":
            parts.append(json.dumps(_without_numbers(json.loads(path.read_text(encoding="utf-8")))))
        else:
            parts.append(path.read_bytes().decode("utf-8", "ignore"))
    return re.sub(r"[0-9a-f]{64}", "", "\n".join(parts))


def npy_bytes(descr, shape, payload: bytes) -> bytes:
    header = repr({"descr": descr, "fortran_order": False, "shape": shape}).encode("latin-1")
    header += b" " * ((64 - (10 + len(header) + 1) % 64) % 64) + b"\n"
    return b"\x93NUMPY\x01\x00" + struct.pack("<H", len(header)) + header + payload


def ctx(role="result", asset=False, is_self=False):
    return H.Ctx(role, asset, is_self)


def contexts(result):
    return {(k, v): c for k, v, c, _f, _ch in result["hits"]}


def classify(name, data, **kw):
    return H.classify(name, data if isinstance(data, bytes) else data.encode("utf-8"), kw.pop("c", ctx()), deadline=None,
                      member_cap=kw.pop("cap", 1 << 20))


class IdentifierTests(unittest.TestCase):
    def test_forms_lengths_and_no_digit_only_tokens(self):
        self.assertEqual(H.find_ids(f"x/{TOK_A}__0/result.json"), [("tok16", TOK_A)])
        self.assertEqual(H.find_ids("rolling_367739b91917_skills.csv"), [("tok12", "367739b91917")])
        self.assertEqual(H.find_ids("a" * 64), [])
        self.assertEqual(H.find_ids(f"mean ade {SENTINEL!r} and 1.234567890123"), [])  # plan 12.4
        self.assertIn(("log", LOG_B), H.find_ids(f"{LOG_B}_00005_00103.db"))
        self.assertEqual(H.path_ids("assets/demo_index37.gif"), [("index", "37")])
        self.assertEqual([v for k, v in H.find_ids(LOG_B + LOG_C, fixed=True) if k == "log"], [LOG_B, LOG_C])
        self.assertEqual([v for k, v in H.find_ids(TOK_A + TOK_B + TOK_C + TOK_E, fixed=True) if k == "tok16"][-4:], [TOK_A, TOK_B, TOK_C, TOK_E])

    def test_decimals_plan_13_2(self):
        for line in ("ADE was 0.41.", "1.23m", "0.5s", "ade_0.31", ".41", f"{LOG_B} ade 0.31", f"{TOK_A}: 1e-3", "v1.2"):
            self.assertTrue(H.line_has_metric(line), line)
        for line in ("2021.06.09", "1.2.3", "10.4.42.243", "frames 120", LOG_B, "17.23.18"):
            self.assertFalse(H.line_has_metric(line), line)


class JsonRuleTests(unittest.TestCase):
    def ctxmap(self, doc):
        return {(k, v): c for k, v, c, _f in H.json_hits(doc)}

    def test_e3_shapes_including_record_scope(self):
        cases = [
            {"scenario_token": TOK_A, "metrics": {"ade": SENTINEL}},
            {"scenario_token": TOK_A, "pred": [[SENTINEL, SENTINEL]]},
            {TOK_A: [SENTINEL, SENTINEL]},
            {TOK_A: {"metrics": {"fde": SENTINEL}}},
            {"columns": ["token", "ade"], "data": [[TOK_A, SENTINEL]]},
            [[TOK_A, SENTINEL]],
            {"scenario": {"token": TOK_A}, "metrics": {"ade": SENTINEL}},  # 13.1 wrapper
            [{"meta": {"scenario_token": TOK_A}, "ade": SENTINEL}],  # 13.1 wrapper in a record list
            {"scenario_token": TOK_A, "ade": "0.31"},  # numbers stored as strings (13.2)
            {"scenario_tokens": [TOK_A, TOK_B], "pred": [[[1.0, 2.0]], [[1.0, 2.0]]]},  # per-token by column
            {"tokens": [TOK_A, TOK_B], "metrics": {"ade": [SENTINEL, None]}},
            {"tokens": [TOK_A, TOK_B], "curve": [0.1, 0.2, 0.3]},  # non-scalar metric: not an aggregate
        ]
        for case in cases:
            found = self.ctxmap(case)
            self.assertTrue(found and all(c == "struct_metric" for c in found.values()), case)

    def test_record_isolation_aggregates_and_metadata(self):
        doc = {"results": [{"token": TOK_A, "ade": SENTINEL}, {"token": TOK_B, "note": "n"}], "summary": {"mean": SENTINEL}}
        found = self.ctxmap(doc)
        self.assertEqual((found[("tok16", TOK_A)], found[("tok16", TOK_B)]), ("struct_metric", "aggregate_metric"))  # 13.1 + 12.2
        found = self.ctxmap({"results": [{"token": TOK_A, "ade": SENTINEL}, {"token": TOK_B, "note": "n"}]})
        self.assertEqual((found[("tok16", TOK_A)], found[("tok16", TOK_B)]), ("struct_metric", "id_list"))  # 13.1
        self.assertEqual(set(self.ctxmap({"tokens": [TOK_A, TOK_B], "mean_ade": SENTINEL}).values()), {"aggregate_metric"})
        self.assertEqual(self.ctxmap({"scenario_token": TOK_A, "timestamp_us": 1, "count": 3})[("tok16", TOK_A)], "id_list")
        self.assertEqual(self.ctxmap([LOG_A, LOG_B])[("log", LOG_A)], "id_list")

    def test_id_field_flags(self):
        hits = {(k, v): f for k, v, _c, f in H.json_hits({"scene_token": TOK_A, "note": TOK_B, TOK_C: 1})}
        self.assertEqual((hits[("tok16", TOK_A)], hits[("tok16", TOK_B)], hits[("tok16", TOK_C)]), (True, False, True))

    def test_exempt_keys_are_recorded_masked(self):
        H.EXEMPT_KEYS.clear()
        H.json_hits({"scenario_token": TOK_A, "endpoint_error": SENTINEL, "start2": 1})
        self.assertIn("endpoint_error", H.EXEMPT_KEYS)
        self.assertIn("start#", H.EXEMPT_KEYS)


class TextFormatTests(unittest.TestCase):
    def test_text_like_formats(self):
        self.assertEqual(contexts(classify("a.jsonl", json.dumps({"scenario_token": TOK_A, "ade": SENTINEL}) + "\n"))[("tok16", TOK_A)], "struct_metric")
        self.assertEqual(contexts(classify("b.json", "﻿" + json.dumps({"scenario_token": TOK_A, "ade": SENTINEL})))[("tok16", TOK_A)], "struct_metric")
        self.assertEqual(contexts(classify("c.json", "\n".join(json.dumps({"t": TOK_A, "ade": SENTINEL}) for _ in range(2))))[("tok16", TOK_A)],
                         "struct_metric")
        found = contexts(classify("d.md", f"Scene {LOG_A} ADE was 0.41.\n{LOG_B} done\n"))
        self.assertEqual((found[("log", LOG_A)], found[("log", LOG_B)]), ("struct_metric", "id_list"))
        self.assertEqual(contexts(classify("e.log", f"{TOK_A} 0.5".encode("utf-16")))[("tok16", TOK_A)], "struct_metric")
        self.assertEqual(contexts(classify("e2.log", f"{TOK_A} 0.5".encode("utf-16-le")))[("tok16", TOK_A)], "struct_metric")  # no BOM
        notebook = {"cells": [{"outputs": [{"text": [f"{TOK_A} ade=0.4\n"]}]}]}
        self.assertEqual(contexts(classify("f.ipynb", json.dumps(notebook)))[("tok16", TOK_A)], "struct_metric")
        self.assertEqual(contexts(classify("g.tsv", f"token\tade\n{TOK_A}\t0.2\n"))[("tok16", TOK_A)], "struct_metric")
        self.assertEqual(contexts(classify("h.csv", f"token;ade\n{TOK_A};0.2\n"))[("tok16", TOK_A)], "struct_metric")
        self.assertEqual(contexts(classify("h2.csv", f"{TOK_A},0.2\n{TOK_B},0.3\n"))[("tok16", TOK_A)], "struct_metric")  # headerless
        self.assertEqual(contexts(classify("i.py", f"X = '{TOK_A}'  # 0.5"))[("tok16", TOK_A)], "code")

    def test_unparseable_and_failing_files_are_strict_not_fatal(self):
        broken = classify("j.json", '{"scenario_token": "' + TOK_A + '", "ade": ')
        self.assertTrue(broken["parse_failed"])
        self.assertEqual(contexts(broken)[("tok16", TOK_A)], "unparsed_result")
        self.assertTrue(classify("k.json", "[" * 100000 + json.dumps(TOK_A) + "]" * 100000)["parse_failed"])
        self.assertIn(("tok16", TOK_A), contexts(classify("l.csv", b"a,b\n" + TOK_A.encode() + b",\x00x\n")))
        with mock.patch.object(H, "MAX_NODES", 5):
            bounded = classify("m.json", json.dumps([{"scenario_token": TOK_A, "x": [1, 2, 3, 4, 5, 6]}] * 5))
        self.assertEqual(contexts(bounded)[("tok16", TOK_A)], "unparsed_result")
        self.assertTrue(classify("n.npy", b"\x93NUMPY\x01\x00\xff")["parse_failed"])
        self.assertFalse(any(c == "unparsed_result" for c in contexts(classify("o.json", b'{"x": 1', c=ctx(role="input"))).values()))
        with mock.patch.object(H, "classify_text", side_effect=LookupError("boom")):
            self.assertTrue(classify("q.txt", f"{TOK_A}")["parse_failed"])  # any unexpected per-file error is not fatal
        sqlite_like = b"SQLite format 3\x00" + b"\0" * 100 + LOG_A.encode()
        self.assertEqual(contexts(classify("r.sqlite", sqlite_like))[("log", LOG_A)], "id_list")  # DB container: E1 (13.2)

    def test_deadline_aborts_whole_run(self):
        with self.assertRaises(H.AuditError):
            H.classify("p.json", json.dumps([{"a": 1}] * 70000).encode(), ctx(), deadline=time.monotonic() - 1, member_cap=1 << 30)


class PickleTests(unittest.TestCase):
    def test_numbers_discarded_order_kept_and_appended_pickles(self):
        data = pickle.dumps([{"scenario_token": TOK_A, "ade": SENTINEL}, {"scenario_token": TOK_B, "ade": SENTINEL}], protocol=4)
        result = H.scan_pickle_bytes(data)
        self.assertEqual(result["id_order"], [TOK_A, TOK_B])
        self.assertTrue(result["numeric"])
        self.assertTrue(all(flag for _k, _v, flag in result["hits"]))
        self.assertNotIn(SENTINEL_DIGITS, json.dumps(result))
        appended = data + pickle.dumps({"scenario_token": TOK_C}, protocol=4) + b"tail " + TOK_E.encode()
        result = H.scan_pickle_bytes(appended)
        self.assertEqual(result["id_order"], [TOK_A, TOK_B, TOK_C])
        self.assertIn(("tok16", TOK_E, False), result["hits"])
        self.assertIn("trailing_raw", result["status"])
        self.assertNotIn(("tok16", TOK_E, False), H.scan_pickle_bytes(appended, scan_trailing=False)["hits"])  # legacy torch storage

    def test_counts_are_not_metrics_and_nothing_executes(self):
        self.assertFalse(H.scan_pickle_bytes(pickle.dumps({"scenario_token": TOK_A, "count": 3, "timestamp": 1.5}, protocol=4))["numeric"])

        class Boom:
            def __reduce__(self):
                return (os.system, ("echo should-not-run",))
        evil = pickle.dumps(Boom(), protocol=4)
        with mock.patch.object(os, "system", side_effect=AssertionError("executed")):
            H.scan_pickle_bytes(evil)

    def test_protocol0_parse_errors_and_utf32_fallback(self):
        p0 = pickle.dumps({"scenario_token": TOK_A, "ade": SENTINEL}, protocol=0)
        self.assertEqual(contexts(classify("cache.pkl", p0))[("tok16", TOK_A)], "struct_metric")
        self.assertEqual(contexts(classify("cache.dat", p0))[("tok16", TOK_A)], "struct_metric")  # no pickle suffix
        broken = pickle.dumps({"scenario_token": TOK_A}, protocol=4)[:-1]
        result = classify("x.pkl", broken)
        self.assertTrue(result["parse_failed"])
        self.assertIn("unparsed_result", set(contexts(result).values()))
        corrupt = pickle.dumps({"a": 1}, protocol=4)[:5] + b"\xff\xff" + b"\x00" + (TOK_C + TOK_E).encode("utf-32-le")
        found = {v for k, v, _f in H.scan_pickle_bytes(corrupt)["hits"] if k == "tok16"}
        self.assertTrue({TOK_C, TOK_E} <= found)

    @unittest.skipIf(np is None, "numpy not available to build synthetic arrays")
    def test_numpy_arrays_in_pickles_all_protocols(self):
        four = np.array([TOK_A, TOK_B, TOK_C, TOK_E])
        for protocol in (2, 4, 5):
            for doc in ({"scene_tokens": four}, {"ade": np.array([SENTINEL] * 4), "scene_tokens": four}, {"n": np.arange(4), "scene_tokens": four}):
                result = H.scan_pickle_bytes(pickle.dumps(doc, protocol=protocol))
                found = {(k, v, f) for k, v, f in result["hits"]}
                for token in (TOK_A, TOK_B, TOK_C, TOK_E):
                    self.assertIn(("tok16", token, True), found, (protocol, list(doc), token))
            self.assertFalse(H.scan_pickle_bytes(pickle.dumps({"scene_tokens": four}, protocol=protocol))["numeric"], protocol)
            for doc in ({"scene_tokens": four, "ade": np.array([SENTINEL] * 4)}, {"ade": np.array([SENTINEL] * 4), "scene_tokens": four}):
                self.assertTrue(H.scan_pickle_bytes(pickle.dumps(doc, protocol=protocol))["numeric"], (protocol, list(doc)))
            stamps = H.scan_pickle_bytes(pickle.dumps({"scene_tokens": four, "timestamps": np.arange(4.0)}, protocol=protocol))
            self.assertFalse(stamps["numeric"], protocol)
            as_bytes = np.array([TOK_A.encode(), TOK_B.encode(), TOK_C.encode()])
            self.assertEqual({v for k, v, _f in H.scan_pickle_bytes(pickle.dumps({"scenario_token": as_bytes}, protocol=protocol))["hits"]
                              if k == "tok16"}, {TOK_A, TOK_B, TOK_C}, protocol)
            for logs in (np.array([LOG_B, LOG_C]), np.array([LOG_B.encode(), LOG_C.encode()])):
                self.assertEqual({v for k, v, _f in H.scan_pickle_bytes(pickle.dumps({"log_names": logs}, protocol=protocol))["hits"]
                                  if k == "log"}, {LOG_B, LOG_C}, protocol)
            records = np.array([(TOK_A, SENTINEL), (TOK_B, SENTINEL)], dtype=[("token", "U16"), ("ade", "f8")])
            result = H.scan_pickle_bytes(pickle.dumps({"rows": records}, protocol=protocol))
            self.assertTrue({TOK_A, TOK_B} <= {v for k, v, _f in result["hits"] if k == "tok16"}, protocol)
            self.assertTrue(result["numeric"], protocol)
            self.assertNotIn(SENTINEL_DIGITS, json.dumps(result))

    @unittest.skipIf(pd is None, "pandas not available")
    def test_pandas_frames(self):
        for protocol in (4, 5):
            for columns in (["scenario_token", "ade"], ["ade", "scenario_token"]):
                frame = pd.DataFrame({"scenario_token": [TOK_A, TOK_B], "ade": [SENTINEL, SENTINEL]})[columns]
                result = classify("frame.pkl", pickle.dumps(frame, protocol=protocol))
                self.assertEqual(contexts(result).get(("tok16", TOK_A)), "struct_metric", (protocol, columns))

    @unittest.skipIf(np is None, "numpy not available to build synthetic arrays")
    def test_npy_and_npz_from_numpy(self):
        with tempfile.TemporaryDirectory() as tmp:
            records = np.array([(TOK_A, SENTINEL)], dtype=[("token", "U16"), ("ade", "f8")])
            np.save(Path(tmp) / "r.npy", records)
            self.assertEqual(contexts(classify("r.npy", (Path(tmp) / "r.npy").read_bytes()))[("tok16", TOK_A)], "struct_metric")
            np.savez(Path(tmp) / "v.npz", scenario_tokens=np.array([TOK_A, TOK_B]), ade=np.array([SENTINEL, SENTINEL]))
            self.assertEqual(contexts(classify("v.npz", (Path(tmp) / "v.npz").read_bytes()))[("tok16", TOK_B)], "struct_metric")
            np.save(Path(tmp) / "o.npy", np.array([TOK_C, 1], dtype=object), allow_pickle=True)
            self.assertIn(("tok16", TOK_C), contexts(classify("o.npy", (Path(tmp) / "o.npy").read_bytes())))

    def test_manual_npy_members(self):
        unicode_member = npy_bytes("<U16", (2,), (TOK_A + TOK_B).encode("utf-32-le"))
        self.assertEqual({v for k, v, _f in H.scan_npy(unicode_member, "scenario_tokens.npy")["hits"]}, {TOK_A, TOK_B})
        self.assertEqual(H.scan_npy(npy_bytes("<f8", (1,), struct.pack("<d", SENTINEL)), "ade.npy")["status"], "npy_numeric_not_read")
        self.assertTrue(H.scan_npy(npy_bytes("<f8", (1,), b"\0" * 8), "ade.npy")["numeric"])
        self.assertFalse(H.scan_npy(npy_bytes("<f8", (1,), b"\0" * 8), "timestamps.npy")["numeric"])


class ArchiveTests(unittest.TestCase):
    def zip_bytes(self, members: dict, compression=zipfile.ZIP_DEFLATED) -> bytes:
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w", compression=compression) as archive:
            for name, data in members.items():
                archive.writestr(name, data)
        return buffer.getvalue()

    def test_member_paths_content_channels_and_compression(self):
        data = self.zip_bytes({f"runs/{TOK_A}__0/result.json": json.dumps({"ok": True}), "notes/x.txt": f"{TOK_B} ade 0.2\n",
                               f"vis/rolling_{TOK_C[:12]}.png": b"\x89PNG"})
        result = classify("bundle.zip", data)
        found = contexts(result)
        self.assertEqual(found[("tok16", TOK_A)], "archive_member_path")
        self.assertEqual(found[("tok16", TOK_B)], "struct_metric")
        self.assertEqual(found[("tok12", TOK_C[:12])], "media_path")
        self.assertEqual({ch for _k, v, _c, _f, ch in result["hits"] if v == TOK_B}, {"zip>text"})
        tar_buffer = io.BytesIO()
        with tarfile.open(fileobj=tar_buffer, mode="w:gz") as archive:
            payload = json.dumps({"scenario_token": TOK_E, "fde": SENTINEL}).encode()
            info = tarfile.TarInfo(f"out/{LOG_A}.json")
            info.size = len(payload)
            archive.addfile(info, io.BytesIO(payload))
        found = contexts(classify("results.tar.gz", tar_buffer.getvalue()))
        self.assertEqual((found[("log", LOG_A)], found[("tok16", TOK_E)]), ("archive_member_path", "struct_metric"))
        self.assertEqual(contexts(classify("log.txt.gz", gzip.compress(f"{TOK_A}\t0.7\n".encode())))[("tok16", TOK_A)], "struct_metric")
        self.assertTrue(classify("bundle.zip", data, cap=10)["parse_failed"])
        two = self.zip_bytes({"a.zip": self.zip_bytes({"b.zip": self.zip_bytes({f"{TOK_A}.json": "{}"})})})
        self.assertFalse(classify("n.zip", two)["parse_failed"])
        deep = self.zip_bytes({"a.zip": self.zip_bytes({"b.zip": self.zip_bytes({"c.zip": self.zip_bytes({f"{TOK_A}.json": "{}"})})})})
        self.assertTrue(classify("n.zip", deep)["parse_failed"])

    def test_corrupt_lzma_member_is_not_fatal(self):
        data = bytearray(self.zip_bytes({f"{TOK_A}.txt": f"{TOK_B} 0.5\n" * 50}, compression=zipfile.ZIP_LZMA))
        data[60:80] = b"\xff" * 20
        result = classify("bad.zip", bytes(data))
        self.assertTrue(result["parse_failed"])

    def test_checkpoint_zip_is_asset_content_and_storage_is_not_read(self):
        data = self.zip_bytes({"archive/data.pkl": pickle.dumps({"hyper_parameters": {"val": f"/data/{TOK_B}", "lr": SENTINEL}}, protocol=4),
                               "archive/data/0": (TOK_E * 4).encode()})
        result = classify("last.ckpt", data, c=ctx(asset=True))
        self.assertEqual(contexts(result)[("tok16", TOK_B)], "asset_content")
        self.assertNotIn(("tok16", TOK_E), contexts(result))
        self.assertTrue(all(ch.startswith("checkpoint>") for *_rest, ch in result["hits"]))


def make_tree(base: Path) -> Path:
    root = base / "project"
    (root / "diag" / f"{TOK_A}__0").mkdir(parents=True)
    (root / "diag" / f"{TOK_A}__0" / "result.json").write_text(json.dumps({"ade": SENTINEL}), encoding="utf-8")
    (root / "vis").mkdir()
    (root / "vis" / f"rolling_{TOK_C[:12]}_a.png").write_bytes(b"\x89PNG....")
    (root / "assets").mkdir()
    (root / "assets" / "demo_index3.gif").write_bytes(b"GIF89a")
    (root / "temp_config").mkdir()
    (root / "temp_config" / "cache.pkl").write_bytes(pickle.dumps([{"scenario_token": t, "labels": SENTINEL} for t in (TOK_A, TOK_B, TOK_E)], protocol=4))
    (root / "results").mkdir()
    (root / "results" / "per_scene.json").write_text(json.dumps([{"scenario_token": TOK_B, "fde": SENTINEL}]), encoding="utf-8")
    (root / "results" / "summary.txt").write_text(f"mean ade {SENTINEL}\n{LOG_P} ade 0.4\n", encoding="utf-8")
    (root / "results" / "meta.json").write_text(json.dumps({"scenario_token": TOK_D, "run": {"end_time": 1.5, "endpoint_error": SENTINEL}}),
                                                encoding="utf-8")
    (root / "mine").mkdir()
    (root / "mine" / "parents.csv").write_text(f"recording_id\n{LOG_A}\n", encoding="utf-8")
    (root / "listed_old.json").write_text(json.dumps({"scenario_token": TOK_C, "ade": SENTINEL}), encoding="utf-8")
    (root / "train_VAE.py").write_text("DATA='/home/someone/data/cache'\nREL='../outside/data'\nmodel.fit(x)\n", encoding="utf-8")
    (root / "pth").mkdir()
    (root / "pth" / "vae_loss.csv").write_text(f"epoch,loss\n1,{SENTINEL}\n", encoding="utf-8")
    (root / "mini_training_assets_v1").mkdir()
    (root / "mini_training_assets_v1" / "DESIGN.md").write_text(f"Result was {SENTINEL} on val.\n", encoding="utf-8")
    (root / "mini_training_assets_v1" / "VALIDATION.json").write_text(json.dumps({"0.4123": 1, "ade_2": SENTINEL}), encoding="utf-8")
    (root / "big.bin").write_bytes(b"\0" * 20000 + TOK_E.encode())
    return root


def tree_state(root: Path) -> dict:
    return {p.relative_to(root).as_posix(): (p.stat().st_size, p.stat().st_mtime_ns, hashlib.sha256(p.read_bytes()).hexdigest())
            for p in root.rglob("*") if p.is_file()}


class ScanTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        self.root = make_tree(self.base)
        self.out = self.base / "out"

    def tearDown(self):
        self.tmp.cleanup()

    def run_scan(self, **overrides):
        kwargs = dict(self_prefixes=["mine/", "listed_old.json"], input_paths=["temp_config/"],
                      p0_paths={"listed_old.json": "0" * 64, "train_VAE.py": "1" * 64, "gone.py": "2" * 64},
                      size_cap=16384, max_read_bytes=10**9, deadline=time.monotonic() + 60, io_reader=counter_reader(), git_runner=None)
        kwargs.update(overrides)
        return H.scan(self.root, kwargs.pop("out", self.out), **kwargs)

    def hits(self, out=None):
        return [json.loads(line) for line in ((out or self.out) / "hits.jsonl").read_text(encoding="utf-8").splitlines()]

    def test_contexts_exports_self_rule_and_no_values_written(self):
        before = tree_state(self.root)
        summary = self.run_scan()
        self.assertEqual(tree_state(self.root), before)
        by = {(h["path"], h["kind"], h["value"]): h for h in self.hits()}
        self.assertEqual(by[(f"diag/{TOK_A}__0/result.json", "tok16", TOK_A)]["context"], "result_path")
        self.assertEqual(by[(f"vis/rolling_{TOK_C[:12]}_a.png", "tok12", TOK_C[:12])]["context"], "media_path")
        self.assertEqual(by[("assets/demo_index3.gif", "index", "3")]["context"], "media_path")
        self.assertEqual(by[("temp_config/cache.pkl", "tok16", TOK_E)]["context"], "input_container")
        self.assertEqual(by[("temp_config/cache.pkl", "tok16", TOK_E)]["channel"], "pickle")
        self.assertEqual(by[("results/per_scene.json", "tok16", TOK_B)]["context"], "struct_metric")
        self.assertEqual(by[("results/summary.txt", "log", LOG_P)]["context"], "struct_metric")
        self.assertEqual(by[("mine/parents.csv", "log", LOG_A)]["context"], "self")
        self.assertEqual(by[("listed_old.json", "tok16", TOK_C)]["context"], "struct_metric")  # listed but present at P0: not self
        containers = {row["path"]: row for row in read_csv(self.out / "containers.csv")}
        self.assertEqual(containers["big.bin"]["scan_status"], "over_cap_name_only")
        self.assertEqual(containers["train_VAE.py"]["p0"], "changed")
        exports = json.loads((self.out / "exports_index.json").read_text())
        self.assertEqual(exports["pth/vae_loss.csv"], "csv_skeleton")
        self.assertEqual(exports["mini_training_assets_v1/VALIDATION.json"], "json_skeleton")
        self.assertIn("/home/someone/data/cache", json.loads((self.out / "uncovered_paths.json").read_text()))
        self.assertEqual(json.loads((self.out / "id_token_order.json").read_text())["temp_config/cache.pkl"], [TOK_A, TOK_B, TOK_E])
        self.assertIn("endpoint_error", json.loads((self.out / "allowlist_exempt_keys.json").read_text()))
        text = content_output_text(self.out)
        self.assertNotIn(SENTINEL_DIGITS, text)
        self.assertNotIn("0.4", text.replace("train_VAE.py", ""))
        self.assertNotIn("4123", text)
        self.assertEqual(len(summary["tool_sha256"]), 64)

    def test_guards_and_budget_on_rchar(self):
        with self.assertRaises(H.AuditError):
            self.run_scan(out=self.root / "inside")
        with self.assertRaises(H.AuditError):
            self.run_scan(out=self.base / "o1", max_read_bytes=5)
        with self.assertRaises(H.AuditError):
            self.run_scan(out=self.base / "o2", deadline=time.monotonic() - 1)
        self.run_scan()
        with self.assertRaises(FileExistsError):
            self.run_scan()

    def test_read_failures_are_recorded_not_fatal(self):
        real_open = H._open_nofollow

        def flaky(path):
            if path.name == "per_scene.json":
                raise PermissionError("denied")
            return real_open(path)
        with mock.patch.object(H, "_open_nofollow", flaky):
            self.run_scan()
        self.assertIn("results/per_scene.json", json.loads((self.out / "unreadable.json").read_text()))

    def test_symlinks_are_not_followed_but_their_names_are_scanned(self):
        outside = self.base / "outside"
        outside.mkdir()
        (outside / "secret.json").write_text(json.dumps({"scenario_token": TOK_E}), encoding="utf-8")
        try:
            os.symlink(outside, self.root / f"link_{TOK_D}", target_is_directory=True)
            os.symlink(outside / "secret.json", self.root / "link.json")
        except (OSError, NotImplementedError):
            self.skipTest("symlinks unavailable")
        self.run_scan()
        hits = self.hits()
        self.assertFalse(any(h["path"].startswith(f"link_{TOK_D}/") for h in hits))  # the linked directory is not entered
        self.assertFalse(any(h["path"] == "link.json" and h["channel"] != "path" for h in hits))  # the linked file is not read
        self.assertTrue(any(h["value"] == TOK_D and h["path"] == f"link_{TOK_D}" and h["channel"] == "path" for h in hits))
        self.assertTrue(any("outside" in key for key in json.loads((self.out / "uncovered_paths.json").read_text())))

    def test_git_preflight_and_fake_history(self):
        (self.root / ".git").mkdir()
        (self.root / ".git" / "config").write_text("[core]\n", encoding="utf-8")
        canned = f"{'a' * 40}\t1700000000\nA\tdiag/{TOK_E}__0/result.json\nD\tdiag/{TOK_E}__0/result.json\nA\tmine/x.json\n".encode()
        calls = []

        def runner(command, **kwargs):
            calls.append((command, kwargs))
            return types.SimpleNamespace(returncode=0, stdout=canned)
        self.run_scan(git_runner=runner)
        command, kwargs = calls[0]
        self.assertIn("-m", command)
        self.assertEqual((kwargs["env"]["GIT_OPTIONAL_LOCKS"], kwargs["env"]["GIT_CONFIG_GLOBAL"]), ("0", "/dev/null"))
        self.assertTrue(any(h["value"] == TOK_E and h["context"] == "git_result_path" for h in self.hits() if h["channel"] == "git"))
        for name, text, status in (("config", "[extensions]\n\tpartialclone = origin\n", "skipped_partial_or_promisor_clone"),
                                   ("config.worktree", "[include]\n\tpath = ../x\n", "skipped_config_include")):
            (self.root / ".git" / "config").write_text("[core]\n", encoding="utf-8")
            (self.root / ".git" / name).write_text(text, encoding="utf-8")
            out = self.base / ("o_" + status)
            calls.clear()
            self.run_scan(out=out, git_runner=runner)
            self.assertEqual(calls, [])
            self.assertEqual(json.loads((out / "git_paths.json").read_text())["status"], status)
            if name != "config":
                (self.root / ".git" / name).unlink()

    @unittest.skipIf(shutil.which("git") is None, "git not available")
    def test_real_git_in_temporary_repository(self):
        repo = self.base / "repo"
        repo.mkdir()
        target = repo / f"diag_{TOK_D}"
        target.mkdir()
        (target / "result.json").write_text("{}", encoding="utf-8")
        git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false"]
        try:
            subprocess.run(["git", "init", "-q", str(repo)], check=True, capture_output=True)
            subprocess.run(git + ["-C", str(repo), "add", "."], check=True, capture_output=True)
            subprocess.run(git + ["-C", str(repo), "commit", "-q", "-m", "a"], check=True, capture_output=True)
            subprocess.run(git + ["-C", str(repo), "rm", "-q", "-r", f"diag_{TOK_D}"], check=True, capture_output=True)
            subprocess.run(git + ["-C", str(repo), "commit", "-q", "-m", "b"], check=True, capture_output=True)
        except (OSError, subprocess.CalledProcessError):
            self.skipTest("git could not create a temporary repository")
        out = self.base / "o_git"
        H.scan(repo, out, self_prefixes=[], input_paths=[], p0_paths=None, size_cap=16384, max_read_bytes=10**9,
               deadline=time.monotonic() + 60, io_reader=counter_reader())
        status = json.loads((out / "git_paths.json").read_text())["status"]
        if status != "ok":
            self.skipTest(f"git log unavailable here: {status}")
        self.assertTrue(any(h["value"] == TOK_D and h["context"] == "git_result_path" for h in self.hits(out)))


def make_mini(base: Path) -> Path:
    mini = base / "mini"
    mini.mkdir()
    shards = {
        f"{LOG_A}_00005_00100.db": (LOG_A + "_00005_00100", [TOK_A, TOK_C]),
        f"{LOG_B}_00005_00100.db": (LOG_B + "_00005_00100", [TOK_B, TOK_D]),
        f"{LOG_C}_00005_00100.db": (LOG_C + "_00005_00100", ["0a11223344556677"]),
    }
    for name, (logfile, tokens) in shards.items():
        connection = sqlite3.connect(mini / name)
        connection.executescript("""
            CREATE TABLE log (token BLOB PRIMARY KEY, logfile TEXT, location TEXT);
            CREATE TABLE lidar_pc (token BLOB PRIMARY KEY, timestamp INTEGER, filename TEXT);
            CREATE TABLE ego_pose (token BLOB PRIMARY KEY, x REAL);
        """)
        connection.execute("INSERT INTO log VALUES (?, ?, ?)", (b"\x01", logfile, "boston"))
        for index, token in enumerate(tokens):
            connection.execute("INSERT INTO lidar_pc VALUES (?, ?, ?)", (bytes.fromhex(token), index, "secret_filename"))
            connection.execute("INSERT INTO ego_pose VALUES (?, ?)", (bytes.fromhex(token), SENTINEL))
        connection.commit()
        connection.close()
    return mini


class MiniMapTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        self.mini = make_mini(self.base)
        self.hits = self.base / "hits.jsonl"
        lines = [{"kind": k, "value": v} for k, v in (("tok16", TOK_A), ("tok16", TOK_B), ("tok16", TOK_E), ("tok12", TOK_C[:12]), ("tok12", TOK_A[:12]))]
        self.hits.write_text("\n".join(json.dumps(x) for x in lines) + "\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def run_map(self, out="map", **overrides):
        kwargs = dict(expected_dbs=3, max_read_bytes=10**9, deadline=time.monotonic() + 60, io_reader=counter_reader())
        kwargs.update(overrides)
        return H.mini_map(self.mini, self.hits, self.base / out, **kwargs)

    def test_logfile_linked_map_ambiguity_and_no_positions(self):
        summary = self.run_map()
        rows = {(r["kind"], r["value"]): r for r in read_csv(self.base / "map" / "token_map.csv")}
        self.assertEqual((rows[("tok16", TOK_A)]["status"], rows[("tok16", TOK_A)]["parent"]), ("mapped", LOG_A))
        self.assertEqual(rows[("tok16", TOK_E)]["status"], "unmapped")
        self.assertEqual(rows[("tok12", TOK_C[:12])]["status"], "ambiguous")
        self.assertEqual(rows[("tok12", TOK_A[:12])]["parent"], LOG_A)
        self.assertEqual(summary["columns_read"], sorted([f"{t}.token" for t in H.MINI_TOKEN_TABLES] + ["log.logfile"]))
        text = all_output_text(self.base / "map")
        self.assertNotIn(SENTINEL_DIGITS, text)
        self.assertNotIn("secret_filename", text)
        self.assertTrue(all(row["filename_matches_logfile"] == "True" for row in read_csv(self.base / "map" / "mini_identity.csv")))

    def test_authorizer_and_fail_closed_checks(self):
        db = sorted(self.mini.glob("*.db"))[0]
        connection = sqlite3.connect(f"file:{db.as_posix()}?mode=ro&immutable=1", uri=True)
        connection.set_authorizer(H._authorizer(H.MINI_READS))
        for query in ("SELECT x FROM ego_pose", "SELECT filename FROM lidar_pc", "SELECT timestamp FROM lidar_pc", "SELECT * FROM log"):
            with self.assertRaises(sqlite3.DatabaseError, msg=query):
                connection.execute(query).fetchall()
        connection.close()
        with self.assertRaises(H.AuditError):
            self.run_map(out="c1", expected_dbs=64)
        with self.assertRaises(H.AuditError):
            H.mini_map(self.mini, self.hits, self.mini / "inside", expected_dbs=3, max_read_bytes=10**9, deadline=time.monotonic() + 60,
                       io_reader=counter_reader())
        with self.assertRaises(H.AuditError):
            self.run_map(out="c2", deadline=time.monotonic() - 1)
        real_stat = os.stat
        calls = {"n": 0}

        def changed(path, *args, **kwargs):
            result = real_stat(path, *args, **kwargs)
            if str(path).endswith(".db"):
                calls["n"] += 1
                if calls["n"] == 2:
                    return types.SimpleNamespace(**{k: getattr(result, k) for k in ("st_dev", "st_ino", "st_size", "st_ctime_ns", "st_mode")},
                                                 st_mtime_ns=result.st_mtime_ns + 1)
            return result
        with mock.patch.object(H.os, "stat", changed):
            with self.assertRaises(H.AuditError):
                self.run_map(out="c3")

    def test_view_two_log_rows_odd_tokens_and_symlinked_root(self):
        view_db = self.mini / f"{LOG_A}_00200_00300.db"
        connection = sqlite3.connect(view_db)
        connection.executescript("CREATE TABLE raw (token BLOB, logfile TEXT); CREATE VIEW log AS SELECT logfile FROM raw;"
                                 "CREATE TABLE lidar_pc (token BLOB);")
        connection.commit()
        connection.close()
        with self.assertRaises(H.AuditError):
            self.run_map(out="v1", expected_dbs=4)
        view_db.unlink()
        odd = self.mini / f"{LOG_A}_00300_00400.db"
        connection = sqlite3.connect(odd)
        connection.executescript("CREATE TABLE log (token BLOB, logfile TEXT); CREATE TABLE lidar_pc (token);")
        connection.execute("INSERT INTO log VALUES (?, ?)", (b"\x01", LOG_A))
        connection.execute("INSERT INTO lidar_pc VALUES (?)", (12345,))
        connection.commit()
        connection.close()
        with self.assertRaises(H.AuditError):
            self.run_map(out="v2", expected_dbs=4)  # a non-str, non-bytes token fails closed
        odd.unlink()
        link = self.base / "minilink"
        try:
            os.symlink(self.mini, link, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("symlinks unavailable")
        with self.assertRaises(H.AuditError):
            H.mini_map(link, self.hits, self.base / "v3", expected_dbs=3, max_read_bytes=10**9, deadline=time.monotonic() + 60,
                       io_reader=counter_reader())


class GradeTests(unittest.TestCase):
    def setUp(self):
        self.parents = [
            {"recording_id": LOG_A, "role": "EXCLUDED", "ex": "True", "mini": "True", "panel": "", "pilot": "True"},
            {"recording_id": LOG_B, "role": "B", "ex": "", "mini": "True", "panel": "", "pilot": ""},
            {"recording_id": LOG_C, "role": "B", "ex": "", "mini": "False", "panel": "", "pilot": ""},
            {"recording_id": LOG_P, "role": "EXCLUDED", "ex": "True", "mini": "False", "panel": "True", "pilot": ""},
        ]
        self.mini = {LOG_A, LOG_B}
        self.token_map = {("tok16", TOK_A): {"status": "mapped", "parent": LOG_A}, ("tok16", TOK_B): {"status": "mapped", "parent": LOG_B},
                          ("tok12", TOK_A[:12]): {"status": "mapped", "parent": LOG_A}, ("tok16", TOK_E): {"status": "unmapped", "parent": ""}}

    def hit(self, path, kind, value, context, channel="path", id_field=True):
        return {"path": path, "kind": kind, "value": value, "context": context, "channel": channel, "id_field": id_field}

    def test_levels_subtypes_and_candidate_rule(self):
        hits = [
            self.hit(f"diag/{TOK_A}__0/result.json", "tok16", TOK_A, "result_path"),
            self.hit("results/per_scene.json", "tok16", TOK_B, "struct_metric", "text"),
            self.hit("results/agg.json", "log", LOG_C, "aggregate_metric", "text"),
            self.hit("mine/parents.csv", "log", LOG_C, "self", "text"),
            self.hit("temp_config/cache.pkl", "tok16", TOK_A, "input_container", "pickle"),
            self.hit("temp_config/cache.pkl", "tok16", TOK_E, "input_container", "pickle"),
            self.hit("broken.json", "log", LOG_P, "unparsed_result", "raw", False),
        ]
        graded = H.grade(hits, self.parents, token_map=self.token_map, mini=self.mini)
        self.assertEqual((graded[LOG_A]["level"], graded[LOG_A]["e3_path"]), ("E3", True))
        self.assertEqual((graded[LOG_B]["level"], graded[LOG_B]["e3_content"], graded[LOG_B]["u_flag"]), ("E3", True, True))
        self.assertEqual((graded[LOG_C]["level"], graded[LOG_C]["u_flag"]), ("E2", True))  # section 5: unproven container -> all parents
        self.assertEqual((graded[LOG_P]["level"], graded[LOG_P]["e3_unparsed"]), ("E3", True))
        proven = H.grade(hits, self.parents, token_map=self.token_map, mini=self.mini, proven=["temp_config/"])
        self.assertEqual((proven[LOG_C]["u_flag"], proven[LOG_B]["u_flag"]), (False, True))  # only a pre-registered proof narrows
        e2 = H.grade([], self.parents, token_map={}, mini=self.mini, e2_parents={LOG_C: "E2-inferred"})
        self.assertEqual((e2[LOG_C]["level"], e2[LOG_C]["e2"]), ("E2", "E2-inferred"))

    def test_index_channel_rules(self):
        hits = [self.hit("assets/demo_index1.gif", "index", "1", "media_path"),
                self.hit(f"diag/{TOK_A}__0/result.json", "tok16", TOK_A, "result_path")]
        containers = [{"path": f"diag/{TOK_A}__0/result.json", "mtime_ns": str(2_000 * 10**9)}, {"path": "temp_config/cache.pkl", "mtime_ns": str(3_000 * 10**9)}]
        orders = {"temp_config/cache.pkl": [TOK_A, TOK_B]}
        upstream = H.index_channel(hits, containers, {"assets/demo_index1.gif": {"first": 1_000}}, orders, {0: TOK_A}, "temp_config/cache.pkl", 2)
        self.assertEqual(upstream["decisions"]["assets/demo_index1.gif"], "upstream")
        mapped = H.index_channel(hits, containers, {"assets/demo_index1.gif": {"first": 5_000}}, orders, {0: TOK_A}, "temp_config/cache.pkl", 2)
        self.assertEqual(mapped["decisions"]["assets/demo_index1.gif"], "cache_mapped")
        graded = H.grade(hits, self.parents, token_map=self.token_map, mini=self.mini, index_info=mapped)
        self.assertEqual(graded[LOG_B]["level"], "E3")
        self.assertIn("index_media", graded[LOG_B]["contexts"])
        self.assertTrue(graded[LOG_C]["u_flag"])  # cache candidates are all parents unless proven
        wrong_rows = H.index_channel(hits, containers, {}, orders, {0: TOK_A}, "temp_config/cache.pkl", 265)
        self.assertEqual(wrong_rows["decisions"]["assets/demo_index1.gif"], "u_all")
        far = [self.hit("assets/demo_index9.gif", "index", "9", "media_path")]
        graded = H.grade(far, self.parents, token_map=self.token_map, mini=self.mini,
                         index_info=dict(mapped, decisions={"assets/demo_index9.gif": "cache_mapped"}))
        self.assertTrue(all(state["u_flag"] for state in graded.values()))  # out of range: U, never ignored

    def test_controls_pass_and_fail_per_file(self):
        config = {"pc2_dirs": ["diag/", "vis/"], "token_dirs": ["diag/"], "media_prefixes": [TOK_A[:12]], "cache_path": "temp_config/cache.pkl",
                  "cache_rows_expected": 1, "mini_proven_containers": []}
        hits = [self.hit(f"diag/{TOK_A}__0/result.json", "tok16", TOK_A, "result_path"),
                self.hit(f"vis/rolling_{TOK_A[:12]}.png", "tok12", TOK_A[:12], "media_path"),
                self.hit("results/summary.txt", "log", LOG_P, "struct_metric", "text")]
        containers = [{"path": "results/summary.txt", "has_decimal": "True", "role": "result", "self": "False"},
                      {"path": "results/list.txt", "has_decimal": "True", "role": "result", "self": "False"}]
        info = {"decisions": {}, "cache_order_reproduces_pilot": True, "order": [], "cache_path": "temp_config/cache.pkl"}
        orders = {"temp_config/cache.pkl": [TOK_A]}
        graded = H.grade(hits, self.parents, token_map=self.token_map, mini=self.mini)
        result = H.controls(hits=hits, containers=containers, parents=self.parents, token_map=self.token_map, mini=self.mini, config=config,
                            pilot_tokens={TOK_A: LOG_A}, id_orders=orders, git_status="ok", unreadable=[], graded=graded, index_info=info)
        self.assertTrue(result["complete"], result)
        both = hits + [self.hit("results/list.txt", "log", LOG_P, "id_list", "text")]  # E3 elsewhere must not mask this file
        graded = H.grade(both, self.parents, token_map=self.token_map, mini=self.mini)
        result = H.controls(hits=both, containers=containers, parents=self.parents, token_map=self.token_map, mini=self.mini, config=config,
                            pilot_tokens={TOK_A: LOG_A}, id_orders=orders, git_status="skipped_alternates", unreadable=["x"],
                            graded=graded, index_info=info)
        self.assertEqual(result["panel_classifier"]["failures"], [f"{LOG_P} @ results/list.txt"])
        self.assertFalse(result["git"]["pass"])
        self.assertFalse(result["walk"]["pass"])
        self.assertFalse(result["complete"])


class ConfigAndCliTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        files = {
            "plan.md": "plan",
            "parents.csv": f"role,recording_id\nB,{LOG_B}\nD0,{LOG_C}\n",
            "history.json": json.dumps({"historical_exclusion_source": {"known_mini_parents": [LOG_A, LOG_B]},
                                        "formal_role_exclusions": {"B_union": {"parents": [LOG_A, LOG_P]}, "all_roles_D0_V0_A_B": {"parents": [LOG_P]},
                                                                   "B_only_from_engineering_exposure": {"parents": [LOG_A]}}}),
            "pilot.json": json.dumps({"records": [{"index": 0, "scenario_token": TOK_A, "parent": LOG_A}]}),
            "p0.json": json.dumps({"files": []}),
        }
        for name, text in files.items():
            (self.base / name).write_text(text, encoding="utf-8")

        def ref(name):
            return {"path": name, "sha256": hashlib.sha256((self.base / name).read_bytes()).hexdigest()}
        config = {"plan": ref("plan.md"), "parents_csv": ref("parents.csv"), "history_exposure": ref("history.json"),
                  "pilot_ledger": ref("pilot.json"), "p0_manifest": ref("p0.json"), "project_root_wsl": "/nowhere/project",
                  "mini_root_wsl": "/nowhere/mini", "self_prefixes": [], "input_paths": ["temp_config/"], "pc2_dirs": ["diag/"],
                  "token_dirs": ["diag/"], "media_prefixes": [], "cache_path": "temp_config/cache.pkl", "mini_expected_dbs": 3,
                  "cache_rows_expected": 1, "mini_proven_containers": [],
                  "scan_limits": {"timeout_seconds": 60, "max_read_mib": 64, "size_cap_mib": 1}, "mini_limits": {"timeout_seconds": 60, "max_read_mib": 64}}
        self.config = self.base / "config.json"
        self.config.write_text(json.dumps(config), encoding="utf-8")
        self.sha = hashlib.sha256(self.config.read_bytes()).hexdigest()
        scan_dir = self.base / "scan"
        scan_dir.mkdir()
        hits = [{"path": f"diag/{TOK_A}__0/result.json", "kind": "tok16", "value": TOK_A, "context": "result_path", "channel": "path", "id_field": True},
                {"path": "results/x.json", "kind": "log", "value": LOG_B, "context": "struct_metric", "channel": "text", "id_field": True}]
        (scan_dir / "hits.jsonl").write_text("\n".join(json.dumps(h) for h in hits) + "\n", encoding="utf-8")
        (scan_dir / "containers.csv").write_text("path,mtime_ns,has_decimal,role,self\n", encoding="utf-8")
        (scan_dir / "git_paths.json").write_text(json.dumps({"status": "no_git_directory", "paths": {}}), encoding="utf-8")
        (scan_dir / "id_token_order.json").write_text(json.dumps({"temp_config/cache.pkl": [TOK_A]}), encoding="utf-8")
        (scan_dir / "unreadable.json").write_text("[]", encoding="utf-8")
        self.tool_sha = hashlib.sha256(Path(H.__file__).read_bytes()).hexdigest()
        (scan_dir / "scan_summary.json").write_text(json.dumps({"provenance": {"config_sha256": self.sha}, "tool_sha256": self.tool_sha}),
                                                    encoding="utf-8")
        map_dir = self.base / "map"
        map_dir.mkdir()
        (map_dir / "token_map.csv").write_text(f"kind,value,matches,status,parent\ntok16,{TOK_A},1,mapped,{LOG_A}\n", encoding="utf-8")
        self.write_map_summary()

    def write_map_summary(self, **changes):
        summary = {"tool_sha256": self.tool_sha, "provenance": {"config_sha256": self.sha,
                   "hits_sha256": hashlib.sha256((self.base / "scan" / "hits.jsonl").read_bytes()).hexdigest()}}
        summary.update(changes)
        (self.base / "map" / "mini_map_summary.json").write_text(json.dumps(summary), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def cli(self, argv):
        return H.main(list(argv) + ["--tool-sha256", self.tool_sha])

    def test_grade_end_to_end_and_hash_binding(self):
        report = H.run_grade(self.config, self.sha, self.base / "scan", self.base / "map", self.base / "g")
        rows = {r["recording_id"]: r for r in read_csv(self.base / "g" / "parent_exposure.csv")}
        self.assertEqual(len(rows), 4)
        self.assertEqual((rows[LOG_A]["level"], rows[LOG_A]["ex"]), ("E3", "True"))
        self.assertEqual(rows[LOG_B]["level"], "E3")
        self.assertEqual(rows[LOG_C]["level"], "E0")
        self.assertTrue(json.loads((self.base / "g" / "controls.json").read_text())["pc1_pilot_token_map"]["pass"])
        self.assertEqual(report["provenance"]["config_sha256"], self.sha)
        with self.assertRaises(H.AuditError):
            H.run_grade(self.config, "0" * 64, self.base / "scan", self.base / "map", self.base / "g2")
        (self.base / "scan" / "scan_summary.json").write_text(json.dumps({"provenance": {"config_sha256": "f" * 64}, "tool_sha256": self.tool_sha}),
                                                              encoding="utf-8")
        with self.assertRaises(H.AuditError):
            H.run_grade(self.config, self.sha, self.base / "scan", self.base / "map", self.base / "g3")
        (self.base / "scan" / "scan_summary.json").write_text(json.dumps({"provenance": {"config_sha256": self.sha}, "tool_sha256": "e" * 64}),
                                                              encoding="utf-8")
        with self.assertRaises(H.AuditError):
            H.run_grade(self.config, self.sha, self.base / "scan", self.base / "map", self.base / "g3b")  # another tool version
        (self.base / "scan" / "scan_summary.json").write_text(json.dumps({"provenance": {"config_sha256": self.sha}, "tool_sha256": self.tool_sha}),
                                                              encoding="utf-8")
        for changes in ({"tool_sha256": "e" * 64}, {"provenance": {"config_sha256": "0" * 64}},
                        {"provenance": {"config_sha256": self.sha, "hits_sha256": "0" * 64}}):
            self.write_map_summary(**changes)
            with self.assertRaises(H.AuditError, msg=changes):
                H.run_grade(self.config, self.sha, self.base / "scan", self.base / "map", self.base / "g3c")  # another version, config or scan
        self.write_map_summary()
        (self.base / "pilot.json").write_text("{}", encoding="utf-8")
        with self.assertRaises(H.AuditError):
            H.run_grade(self.config, self.sha, self.base / "scan", self.base / "map", self.base / "g4")

    def test_cli_checks_config_roots_and_output_location_first(self):
        with self.assertRaises(H.AuditError):
            self.cli(["scan", "--config", str(self.config), "--config-sha256", "0" * 64, "--out", str(self.base / "o"), "--root", "/nowhere/project"])
        with self.assertRaises(H.AuditError):
            self.cli(["scan", "--config", str(self.config), "--config-sha256", self.sha, "--out", str(self.base / "o"), "--root", str(self.base)])
        with self.assertRaises(H.AuditError):
            self.cli(["mini-map", "--config", str(self.config), "--config-sha256", self.sha, "--out", str(self.base / "o"),
                    "--mini-root", str(self.base), "--hits", str(self.base / "x")])
        with self.assertRaises(H.AuditError):
            self.cli(["scan", "--config", str(self.config), "--config-sha256", self.sha, "--out", "/nowhere/mini/out", "--root", "/nowhere/project"])
        with self.assertRaises(H.AuditError):
            self.cli(["grade", "--config", str(self.config), "--config-sha256", self.sha, "--out", "/nowhere/project/g",
                    "--scan-dir", str(self.base / "scan")])
        self.assertFalse((self.base / "o").exists())
        with mock.patch("sys.stdout", new=io.StringIO()):
            self.assertEqual(self.cli(["grade", "--config", str(self.config), "--config-sha256", self.sha, "--out", str(self.base / "g5"),
                                     "--scan-dir", str(self.base / "scan"), "--map-dir", str(self.base / "map")]), 0)



    def test_cli_tool_hash_is_checked_before_any_work(self):
        base = ["grade", "--config", str(self.config), "--config-sha256", self.sha, "--scan-dir", str(self.base / "scan")]
        for extra in (["--tool-sha256", "f" * 64], ["--tool-sha256", "xyz"],
                      ["--tool-sha256", self.tool_sha, "--tool-path", str(self.config)]):
            with self.assertRaises(H.AuditError, msg=extra):
                H.main(base + ["--out", str(self.base / "gx")] + extra)
        self.assertFalse((self.base / "gx").exists())

    def test_grade_reports_limitations_and_survives_odd_paths(self):
        hits = [{"path": "results/bad\udcff.json", "kind": "log", "value": LOG_B, "context": "struct_metric", "channel": "text", "id_field": True}]
        (self.base / "scan" / "hits.jsonl").write_text("\n".join(json.dumps(h) for h in hits) + "\n", encoding="utf-8")
        self.write_map_summary()
        report = H.run_grade(self.config, self.sha, self.base / "scan", self.base / "map", self.base / "g6")
        self.assertTrue(any("13.4" in item for item in report["disclosed_limitations"]))
        self.assertIn("\\udcff", (self.base / "g6" / "parent_exposure.csv").read_text(encoding="utf-8"))
        self.assertEqual(report["provenance"]["mini_map_summary_sha256"],
                         hashlib.sha256((self.base / "map" / "mini_map_summary.json").read_bytes()).hexdigest())

    def test_grade_runs_from_stdin_as_plan_4_says(self):
        tool = Path(H.__file__)
        argv = [sys.executable, "-I", "-S", "-B", "-", "grade", "--config", str(self.config), "--config-sha256", self.sha,
                "--scan-dir", str(self.base / "scan"), "--map-dir", str(self.base / "map"), "--tool-sha256", self.tool_sha]
        with tool.open("rb") as stdin:
            done = subprocess.run(argv + ["--out", str(self.base / "g7")], stdin=stdin, capture_output=True, timeout=120)
        self.assertEqual(done.returncode, 0, done.stderr.decode("utf-8", "replace"))
        summary = json.loads((self.base / "g7" / "grade_summary.json").read_text(encoding="utf-8"))
        self.assertEqual(summary["provenance"]["tool_sha256"], self.tool_sha)
        other = self.base / "tool_copy.py"
        other.write_bytes(tool.read_bytes() + b"\n# changed\n")
        for name, kwargs in (("g8", {"input": tool.read_bytes()}), ("g9", {"stdin_path": other}), ("g10", {"tool_path": other})):
            extra = ["--tool-path", str(kwargs.pop("tool_path"))] if "tool_path" in kwargs else []
            if "stdin_path" in kwargs:
                with kwargs.pop("stdin_path").open("rb") as stdin:
                    refused = subprocess.run(argv + ["--out", str(self.base / name)], stdin=stdin, capture_output=True, timeout=120)
            elif "input" in kwargs:  # a pipe: the bytes run cannot be re-read
                refused = subprocess.run(argv + ["--out", str(self.base / name)], input=kwargs["input"], capture_output=True, timeout=120)
            else:
                with tool.open("rb") as stdin:
                    refused = subprocess.run(argv + ["--out", str(self.base / name)] + extra, stdin=stdin, capture_output=True, timeout=120)
            self.assertEqual(refused.returncode, 2, name)
            self.assertIn(b"BLOCKED", refused.stderr)
            self.assertFalse((self.base / name).exists())


    def test_grade_lists_files_that_hit_a_structural_bound(self):
        (self.base / "scan" / "containers.csv").write_text(
            "path,mtime_ns,has_decimal,role,self,scan_status\nresults/huge.json,1,False,result,False,parse_failed:ItemBound\n"
            "results/ok.json,1,False,result,False,json\n", encoding="utf-8")
        report = H.run_grade(self.config, self.sha, self.base / "scan", self.base / "map", self.base / "g11")
        self.assertEqual(report["structural_bound_files"], ["results/huge.json"])
        self.assertTrue(any("40-85 MB" in item for item in report["disclosed_limitations"]))
        (self.base / "scan" / "containers.csv").write_text(
            "path,mtime_ns,has_decimal,role,self,scan_status,structural_bound\n"
            "results/a.zip,1,False,result,False,zip:m1:json;m2:json,True\nresults/ok.json,1,False,result,False,json,False\n", encoding="utf-8")
        report = H.run_grade(self.config, self.sha, self.base / "scan", self.base / "map", self.base / "g12")
        self.assertEqual(report["structural_bound_files"], ["results/a.zip"])  # a bounded member beyond the status text


class Review034Tests(unittest.TestCase):
    """Cases from review 034."""

    def test_scientific_mantissas_are_never_tokens(self):
        for value in ("1.234567890123456e-05", "1.23456789012e-05", "12345678901234e5", "-9.876543210987654E+12"):
            self.assertEqual(H.find_ids(value), [], value)
        found = contexts(classify("k.log", f"{TOK_A} kl 1.234567890123456e-05\n"))
        self.assertEqual(found, {("tok16", TOK_A): "struct_metric"})
        rows = H.csv_hits(f"scenario_token,kl_logvar\n{TOK_A},1.234567890123456e-05\n")
        self.assertEqual({(k, v) for k, v, _c, _f in rows}, {("tok16", TOK_A)})
        self.assertEqual(H.find_ids("a3e5bcd0f78d2c50"), [("tok16", "a3e5bcd0f78d2c50")])  # a real token with an e stays

    def test_wide_csv_and_column_wise_json(self):
        for text in (f",{TOK_A},{TOK_B}\nade,0.31,0.42\n", f"\t{TOK_A}\t{TOK_B}\nade\t0.31\t0.42\n"):
            found = {}
            for k, v, c, _f in H.csv_hits(text):
                found.setdefault(v, set()).add(c)
            self.assertIn("struct_metric", found[TOK_A], text)
        for doc in ({"scenario_tokens": [TOK_A, None, TOK_B], "ade": [SENTINEL, None, SENTINEL]},
                    {"batches": [[TOK_A, TOK_B], [TOK_C, TOK_E]], "ade": [[SENTINEL, SENTINEL], [SENTINEL, SENTINEL]]},
                    [[TOK_A, TOK_B], [SENTINEL, SENTINEL]]):
            self.assertEqual({c for _k, _v, c, _f in H.json_hits(doc)}, {"struct_metric"}, doc)

    def test_token_named_checkpoint_paths_are_results(self):
        self.assertEqual(ctx(asset=True).path_context(f"output/{TOK_A}/last.ckpt"), "result_path")

    def test_single_compressed_files(self):
        self.assertEqual(contexts(classify("log.txt.bz2", bz2.compress(f"{TOK_A}\t0.7\n".encode())))[("tok16", TOK_A)], "struct_metric")
        self.assertEqual(contexts(classify("log.txt.xz", lzma.compress(f"{TOK_A}\t0.7\n".encode())))[("tok16", TOK_A)], "struct_metric")

    def test_legacy_asset_storage_is_never_raw_scanned(self):
        data = pickle.dumps({"a": 1}, protocol=2) + b"\x80" + b"\xff" * 8 + TOK_E.encode()
        result = H.scan_pickle_bytes(data, scan_trailing=False)
        self.assertNotIn(TOK_E, {v for _k, v, _f in result["hits"]})

    def test_trial_scans_do_not_feed_exempt_keys(self):
        good = pickle.dumps({"end_x": 1.5, TOK_A: 1}, protocol=0)
        rejected = good + b"\nextra words ."  # the trial scan sees end_x, then is rejected for trailing data
        H.EXEMPT_KEYS.clear()
        H.scan_pickle_bytes(rejected, suffix_hint=True)
        self.assertEqual(H.EXEMPT_KEYS, {"end_x": 1})  # the trial does record it ...
        H.EXEMPT_KEYS.clear()
        self.assertEqual(classify("notes.txt", rejected)["format"], "text_or_raw")
        self.assertEqual(H.EXEMPT_KEYS, {})  # ... and classify discards it
        classify("notes.txt", good)
        self.assertEqual(H.EXEMPT_KEYS, {"end_x": 1})  # an accepted pickle counts once, not trial plus real scan

    @unittest.skipIf(np is None, "numpy not available to build synthetic arrays")
    def test_memoized_dtypes_scalars_readonly_and_structured(self):
        four = np.array([TOK_A, TOK_B, TOK_C, TOK_E])
        for protocol in (2, 4, 5):
            doc = {"timestamps": np.arange(4.0), "ade": np.array([SENTINEL] * 4), "scene_tokens": four}
            self.assertTrue(H.scan_pickle_bytes(pickle.dumps(doc, protocol=protocol))["numeric"], protocol)
            scalars = [{"scenario_token": TOK_A, "timestamp": np.float64(1.0), "ade": np.float64(SENTINEL)}]
            self.assertTrue(H.scan_pickle_bytes(pickle.dumps(scalars, protocol=protocol))["numeric"], protocol)
            self.assertTrue(H.scan_pickle_bytes(pickle.dumps({"scenario_token": TOK_A, "ade": np.float32(SENTINEL)}, protocol=protocol))["numeric"])
            readonly, floats = np.array([TOK_A, TOK_B, TOK_C, TOK_E]), np.array([SENTINEL] * 4)
            readonly.setflags(write=False)
            floats.setflags(write=False)
            found = {v for k, v, _f in H.scan_pickle_bytes(pickle.dumps({"ade": np.array([SENTINEL] * 4), "scene_tokens": readonly},
                                                                         protocol=protocol))["hits"] if k == "tok16"}
            self.assertTrue({TOK_A, TOK_B, TOK_C, TOK_E} <= found, protocol)
            self.assertTrue(H.scan_pickle_bytes(pickle.dumps({"scene_tokens": four, "ade": floats}, protocol=protocol))["numeric"], protocol)
            for dtype, rows in (([("valid", "?"), ("token", "U16")], [(True, TOK_A), (False, TOK_B)]),
                                ([("token", "U16"), ("valid", "?")], [(TOK_A, True), (TOK_B, False)])):
                result = H.scan_pickle_bytes(pickle.dumps({"rows": np.array(rows, dtype=dtype)}, protocol=protocol))
                self.assertTrue({TOK_A, TOK_B} <= {v for k, v, _f in result["hits"] if k == "tok16"}, (protocol, dtype))
            mixed = np.array([(TOK_A, SENTINEL, 1.0)], dtype=[("token", "U16"), ("ade", "f8"), ("timestamp", "f8")])
            self.assertTrue(H.scan_pickle_bytes(pickle.dumps({"rows": mixed}, protocol=protocol))["numeric"], protocol)
            self.assertNotIn(SENTINEL_DIGITS, json.dumps(H.scan_pickle_bytes(pickle.dumps(doc, protocol=protocol))))
        with tempfile.TemporaryDirectory() as tmp:
            packed = np.array([(True, TOK_A), (False, TOK_B)], dtype=[("valid", "?"), ("token", "U16")])
            np.save(Path(tmp) / "p.npy", packed)
            self.assertIn(("tok16", TOK_B), contexts(classify("p.npy", (Path(tmp) / "p.npy").read_bytes())))

    @unittest.skipIf(sys.platform.startswith("win"), "non-UTF-8 file names need a POSIX file system")
    def test_non_utf8_file_names_do_not_abort(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "project"
            root.mkdir()
            fd = os.open(os.path.join(os.fsencode(root), b"bad\xff_" + TOK_A.encode() + b".json"), os.O_WRONLY | os.O_CREAT, 0o644)
            os.write(fd, b"{}")
            os.close(fd)
            summary = H.scan(root, Path(tmp) / "out", self_prefixes=[], input_paths=[], p0_paths=None, size_cap=16384,
                             max_read_bytes=10**9, deadline=time.monotonic() + 60, io_reader=counter_reader(), git_runner=None)
            self.assertEqual(summary["files"], 1)

    def test_unexamined_and_literal_scope(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "project"
            root.mkdir()
            (root / "blob.parquet").write_bytes(b"PAR1" + bytes(range(1, 200)) + b"PAR1")  # opaque columnar file, no IDs
            (root / "result.json").write_text(json.dumps({"path": "/home/x/12.345/data"}), encoding="utf-8")
            (root / "run.py").write_text("ROOT = '/home/someone/data'\n", encoding="utf-8")
            out = Path(tmp) / "out"
            H.scan(root, out, self_prefixes=[], input_paths=[], p0_paths=None, size_cap=16384, max_read_bytes=10**9,
                   deadline=time.monotonic() + 60, io_reader=counter_reader(), git_runner=None)
            unexamined = json.loads((out / "unexamined_result_files.json").read_text())
            self.assertIn("blob.parquet", unexamined)
            self.assertNotIn("result.json", unexamined)
            uncovered = json.loads((out / "uncovered_paths.json").read_text())
            self.assertIn("/home/someone/data", uncovered)
            self.assertNotIn("/home/x/12.345/data", uncovered)  # literals come only from code and config


class Review035Tests(unittest.TestCase):
    """Cases from review 035."""

    def ctxmap(self, doc):
        return {(k, v): c for k, v, c, _f in H.json_hits(doc)}

    def test_lists_of_id_objects(self):
        objects = [{"token": TOK_A}, {"token": TOK_B}]
        for doc in ({"scenarios": objects, "ade": [SENTINEL, SENTINEL]},
                    {"scenarios": objects, "metrics": {"ade": [SENTINEL, SENTINEL]}},
                    {"scenarios": [{"token": TOK_A, "timestamp": 1}, {"token": TOK_B, "timestamp": 2}], "ade": [SENTINEL, SENTINEL]},
                    {"scenarios": [{"meta": {"token": TOK_A}}, {"meta": {"token": TOK_B}}], "ade": [SENTINEL, SENTINEL]},
                    [objects, [SENTINEL, SENTINEL]]):
            self.assertEqual(set(self.ctxmap(doc).values()), {"struct_metric"}, doc)
        self.assertEqual(set(self.ctxmap({"scenarios": objects, "mean_ade": SENTINEL}).values()), {"aggregate_metric"})
        self.assertEqual(set(self.ctxmap({"scenarios": objects, "count": 2}).values()), {"id_list"})
        self.assertEqual(set(self.ctxmap(objects).values()), {"id_list"})
        mixed = {"results": [{"token": TOK_A, "ade": SENTINEL}, {"token": TOK_B, "note": "n"}], "summary": {"mean": SENTINEL}}
        self.assertEqual((self.ctxmap(mixed)[("tok16", TOK_A)], self.ctxmap(mixed)[("tok16", TOK_B)]), ("struct_metric", "aggregate_metric"))

    def test_row_arrays_count_numeric_strings(self):
        self.assertEqual(self.ctxmap([TOK_A, "0.31", True])[("tok16", TOK_A)], "struct_metric")
        self.assertEqual(self.ctxmap([TOK_A, "n", True])[("tok16", TOK_A)], "id_list")

    def test_numbers_are_rejected_only_in_numeric_context(self):
        for text in (f"v1.{TOK_A}.json", f"run3.{TOK_A}", f"{TOK_B}-0.png", f"scene_{TOK_A}-12.json", f"{TOK_C}.5"):
            self.assertTrue(H.find_ids(text), text)  # tokens with a letter are never numbers
        for text in ("scene_1234567890123e45-12.json", "x_123456789012345e.json", "1234e56789012345.png"):
            self.assertTrue(H.find_ids(text), text)  # digits with one e outside a numeric context stay tokens
        for text in ("1.234567890123456e-05", "-9.876543210987654E+12", "1.23456789012e-05", "x 12345678901234e5 y", "0.1234567890123e45",
                     "1234567890123456", "123456789012345e-05"):
            self.assertEqual(H.find_ids(text), [], text)
        self.assertTrue(H.line_has_metric(f"{TOK_A} 0.12345678901234567890123456789012345"))  # long digit runs stay numbers
        self.assertEqual([v for k, v in H.find_ids("1234567890123456" + "123456789012345e", fixed=True) if k == "tok16"], [])

    def test_dtype_strings_count_only_inside_arrays(self):
        for protocol in (2, 3, 4, 5):
            for flag in ("f8", "float64", "S16"):
                result = H.scan_pickle_bytes(pickle.dumps({"flag": flag, "names": (TOK_A + TOK_B).encode()}, protocol=protocol))
                self.assertTrue({TOK_A, TOK_B} <= {v for k, v, _f in result["hits"] if k == "tok16"}, (protocol, flag))
        for single in ("f", "c", "u", "S"):
            self.assertIsNone(H.DTYPE_RE.match(single))

    def test_non_ascii_text_is_text_in_every_protocol(self):
        for protocol in range(6):
            data = pickle.dumps({"scenario_token": TOK_A, "note": "é说明文字超过八个字符 " + TOK_B}, protocol=protocol)
            hits = {(h[1], h[3]) for h in classify("x.pkl", data)["hits"] if h[0] == "tok16"}
            self.assertIn((TOK_A, True), hits, protocol)
            self.assertIn(TOK_B, {v for v, _f in hits}, protocol)

    @unittest.skipIf(np is None, "numpy not available to build synthetic arrays")
    def test_arrays_still_resolve_after_the_dtype_gate(self):
        four = np.array([TOK_A, TOK_B, TOK_C, TOK_E])
        for protocol in (2, 3, 4, 5):
            doc = {"timestamps": np.arange(4.0), "ade": np.array([SENTINEL] * 4), "scene_tokens": four}
            result = H.scan_pickle_bytes(pickle.dumps(doc, protocol=protocol))
            self.assertTrue(result["numeric"], protocol)
            self.assertTrue({TOK_A, TOK_B, TOK_C, TOK_E} <= {v for k, v, _f in result["hits"]}, protocol)
            self.assertFalse(H.scan_pickle_bytes(pickle.dumps({"scene_tokens": four, "valid": np.array([True] * 4)}, protocol=protocol))["numeric"])
            self.assertFalse(H.scan_pickle_bytes(pickle.dumps({"scenario_token": TOK_A, "valid": np.bool_(True), "flag": "f8"},
                                                              protocol=protocol))["numeric"], protocol)

    def test_unreadable_directory_entry_is_recorded(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_tree(Path(tmp))
            (root / "locked").mkdir()
            real = Path.is_symlink

            def is_symlink(path):
                if path.name == "locked":
                    raise PermissionError("denied")
                return real(path)
            with mock.patch.object(Path, "is_symlink", is_symlink):
                H.scan(root, Path(tmp) / "out", self_prefixes=[], input_paths=[], p0_paths=None, size_cap=16384, max_read_bytes=10**9,
                       deadline=time.monotonic() + 60, io_reader=counter_reader(), git_runner=None)
            self.assertIn("locked/", json.loads((Path(tmp) / "out" / "unreadable.json").read_text()))

    def test_step_a_exports_and_literals_keep_to_11_5(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "project"
            (root / "mini_training_assets_v1").mkdir(parents=True)
            (root / "mini_training_assets_v1" / "VALIDATION.json").write_text('{"ade": 0.4123, broken /home/u/run_7/x', encoding="utf-8")
            (root / "mini_training_assets_v1" / "reference.json").write_text(json.dumps({"root": "/data/v1.2/run7"}), encoding="utf-8")
            out = Path(tmp) / "out"
            H.scan(root, out, self_prefixes=[], input_paths=[], p0_paths=None, size_cap=16384, max_read_bytes=10**9,
                   deadline=time.monotonic() + 60, io_reader=counter_reader(), git_runner=None)
            exports = json.loads((out / "exports_index.json").read_text())
            self.assertEqual(exports["mini_training_assets_v1/VALIDATION.json"], "json_unparsed_no_content")
            uncovered = json.loads((out / "uncovered_paths.json").read_text())
            self.assertIn("/data/v#.#/run#", uncovered)
            self.assertNotIn("/data/v1.2/run7", uncovered)
            self.assertNotIn("4123", content_output_text(out))

    @unittest.skipUnless(Path("/proc/self/io").exists(), "scan and mini-map need /proc/self/io (the declared Linux host)")
    def test_full_chain_from_stdin_on_linux(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            root, mini = make_tree(base), make_mini(base)
            files = {
                "plan.md": "plan",
                "parents.csv": f"role,recording_id\nB,{LOG_B}\nD0,{LOG_C}\n",
                "history.json": json.dumps({"historical_exclusion_source": {"known_mini_parents": [LOG_A, LOG_B]},
                                            "formal_role_exclusions": {"B_union": {"parents": [LOG_A, LOG_P]},
                                                                       "all_roles_D0_V0_A_B": {"parents": [LOG_P]},
                                                                       "B_only_from_engineering_exposure": {"parents": [LOG_A]}}}),
                "pilot.json": json.dumps({"records": [{"index": 0, "scenario_token": TOK_A, "parent": LOG_A}]}),
                "p0.json": json.dumps({"files": []}),
            }
            for name, text in files.items():
                (base / name).write_text(text, encoding="utf-8")
            ref = {name: {"path": name, "sha256": hashlib.sha256((base / name).read_bytes()).hexdigest()} for name in files}
            config = {"plan": ref["plan.md"], "parents_csv": ref["parents.csv"], "history_exposure": ref["history.json"],
                      "pilot_ledger": ref["pilot.json"], "p0_manifest": ref["p0.json"], "project_root_wsl": str(root),
                      "mini_root_wsl": str(mini), "self_prefixes": [], "input_paths": ["temp_config/"], "pc2_dirs": ["diag/"],
                      "token_dirs": ["diag/"], "media_prefixes": [], "cache_path": "temp_config/cache.pkl", "mini_expected_dbs": 3,
                      "cache_rows_expected": 3, "mini_proven_containers": [],
                      "scan_limits": {"timeout_seconds": 60, "max_read_mib": 64, "size_cap_mib": 1},
                      "mini_limits": {"timeout_seconds": 60, "max_read_mib": 64}}
            (base / "config.json").write_text(json.dumps(config), encoding="utf-8")
            sha = hashlib.sha256((base / "config.json").read_bytes()).hexdigest()
            tool = Path(H.__file__)
            tool_sha = hashlib.sha256(tool.read_bytes()).hexdigest()
            common = ["--config", str(base / "config.json"), "--config-sha256", sha, "--tool-sha256", tool_sha, "--tool-path", str(tool)]
            for argv in (["scan", "--out", str(base / "s"), "--root", str(root)],
                         ["mini-map", "--out", str(base / "m"), "--mini-root", str(mini), "--hits", str(base / "s" / "hits.jsonl")],
                         ["grade", "--out", str(base / "g"), "--scan-dir", str(base / "s"), "--map-dir", str(base / "m")]):
                with tool.open("rb") as stdin:
                    done = subprocess.run([sys.executable, "-I", "-S", "-B", "-"] + argv + common, stdin=stdin, capture_output=True, timeout=300)
                self.assertEqual(done.returncode, 0, (argv[0], done.stderr.decode("utf-8", "replace")))
            self.assertEqual(json.loads((base / "s" / "scan_summary.json").read_text())["tool_sha256"], tool_sha)
            self.assertEqual(json.loads((base / "m" / "mini_map_summary.json").read_text())["tool_sha256"], tool_sha)
            self.assertEqual(json.loads((base / "g" / "grade_summary.json").read_text())["provenance"]["tool_sha256"], tool_sha)
            self.assertNotIn(SENTINEL_DIGITS, content_output_text(base / "s") + content_output_text(base / "m") + content_output_text(base / "g"))


class Review036Tests(unittest.TestCase):
    """Cases from review 036."""

    def dist(self, doc):
        found: dict[str, int] = {}
        for _k, _v, context, _f in H.json_hits(doc):
            found[context] = found.get(context, 0) + 1
        return found

    def test_column_wise_ids_whatever_the_elements_hold(self):
        tokens = [f"{i:04x}" + TOK_A[4:] for i in range(30)]
        scenes = [{"scenario_token": t, "agents": [TOK_B, TOK_C]} for t in tokens]
        self.assertEqual(set(self.dist({"scenes": scenes, "ade": [SENTINEL] * 30})), {"struct_metric"})
        scenes[3]["agents"][1] = "12345678e1234567"  # a valid token that reads like a number
        self.assertEqual(set(self.dist({"scenes": scenes, "ade": [SENTINEL] * 30})), {"struct_metric"})
        found = {(k, v): c for k, v, c, _f in H.json_hits({"scenarios": [{"token": TOK_A}, {"token": TOK_B, "rank": 2}], "ade": [SENTINEL, SENTINEL]})}
        self.assertEqual(set(found.values()), {"struct_metric"})
        optional = [{"scenario_token": t, "collision_step": (5 if i % 3 == 0 else None)} for i, t in enumerate(tokens)]
        self.assertEqual(set(self.dist({"scenes": optional, "ade": [SENTINEL] * 30})), {"struct_metric"})
        self.assertEqual(set(self.dist({"scenes": optional, "mean_ade": SENTINEL})), {"struct_metric", "aggregate_metric"})

    def test_index_keyed_dicts_count_as_lists(self):
        self.assertEqual(set(self.dist({"tokens": [TOK_A, TOK_B], "ade": {"0": SENTINEL, "1": SENTINEL}})), {"struct_metric"})
        self.assertEqual(set(self.dist({"tokens": [TOK_A, TOK_B], "timestamp_us": {"0": 1, "1": 2}})), {"id_list"})

    def test_strings_holding_ids_are_never_numbers(self):
        self.assertFalse(H._is_number("12345678e1234567"))
        self.assertTrue(H._is_number("0.31"))
        self.assertEqual(self.dist({"scenario_token": "12345678e1234567", "note": "n"}), {"id_list": 1})

    def test_type_suffixed_fractions_are_numbers(self):
        for text in ("0.123456789012345f", "0.333333333333333d", "1.23456789012b"):
            self.assertEqual(H.find_ids(text), [], text)
        self.assertEqual(H.find_ids(f"v1.{TOK_A}"), [("tok16", TOK_A)])

    @unittest.skipIf(np is None, "numpy not available to build synthetic arrays")
    def test_protocol_5_arrays_close_at_their_order_argument(self):
        four = np.array([TOK_A, TOK_B, TOK_C, TOK_E])
        for protocol in (4, 5):
            for flag in ("U16", "bool", "S16"):
                result = H.scan_pickle_bytes(pickle.dumps({"ade": np.array([SENTINEL] * 4), "note_kind": flag, "tokens": four}, protocol=protocol))
                self.assertTrue(result["numeric"], (protocol, flag))
                self.assertTrue({TOK_A, TOK_B, TOK_C, TOK_E} <= {v for k, v, _f in result["hits"]}, (protocol, flag))
            rows = np.array([(TOK_A, SENTINEL, 1.0)], dtype=[("token", "U16"), ("ade", "f8"), ("timestamp", "f8")])
            self.assertTrue(H.scan_pickle_bytes(pickle.dumps({"rows": rows, "kind": "S16"}, protocol=protocol))["numeric"], protocol)

    def test_mini_map_records_its_scan_and_summary_flags_are_exact(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            mini = make_mini(base)
            hits = base / "hits.jsonl"
            hits.write_text(json.dumps({"kind": "tok16", "value": TOK_A}) + "\n", encoding="utf-8")
            summary = H.mini_map(mini, hits, base / "map", expected_dbs=3, max_read_bytes=10**9, deadline=time.monotonic() + 60,
                                 io_reader=counter_reader(), provenance={"config_sha256": "c" * 64})
            self.assertEqual(summary["provenance"], {"config_sha256": "c" * 64, "hits_sha256": hashlib.sha256(hits.read_bytes()).hexdigest()})
            root = make_tree(base)
            scan = H.scan(root, base / "out", self_prefixes=[], input_paths=[], p0_paths=None, size_cap=16384, max_read_bytes=10**9,
                          deadline=time.monotonic() + 60, io_reader=counter_reader(), git_runner=None)
            self.assertEqual((scan["numbers_from_file_content_written"], scan["file_names_written_verbatim"]), (False, True))
            self.assertNotIn("numeric_values_written", scan)


class Review037Tests(unittest.TestCase):
    """Cases from review 037."""

    def contexts(self, doc):
        return {c for _k, _v, c, _f in H.json_hits(doc)}

    def test_one_element_lists_keep_single_id_metrics_at_e3(self):
        for doc in ({"db_files": [LOG_B + "_00005_00010.db"], "ade": SENTINEL},  # a shard name is also a log name: still one ID
                    {"scenes": [{"token": TOK_A, "log_name": LOG_B}], "ade": SENTINEL},
                    {"scenes": [{"scenario_token": TOK_A, "agents": [TOK_B, TOK_C]}], "minADE": SENTINEL},
                    {"tokens": [TOK_A, "x"], "mean_ade": SENTINEL}):
            self.assertEqual(self.contexts(doc), {"struct_metric"}, doc)
        self.assertEqual(self.contexts({"scenes": [{"token": TOK_A}, {"token": TOK_B}], "mean_ade": SENTINEL}), {"aggregate_metric"})
        self.assertEqual(self.contexts({"tokens": [TOK_A, TOK_B], "mean_ade": SENTINEL}), {"aggregate_metric"})

    def test_index_keyed_children_take_the_parent_key(self):
        self.assertEqual(self.contexts({"frames": {"0": [{"token": TOK_A}, SENTINEL]}, "mean_ade": SENTINEL}), {"struct_metric"})
        flags = {v: f for _k, v, _c, f in H.json_hits({"scenario_tokens": {"0": TOK_A, "1": TOK_B}})}
        self.assertEqual(flags, {TOK_A: True, TOK_B: True})


class PlanV6Tests(unittest.TestCase):
    """Plan v6 section 14 (decided 2026-10-28 by the user's delegation)."""

    def contexts(self, doc):
        return {(k, v): c for k, v, c, _f in H.json_hits(doc)}

    def levels(self, doc):
        return set(self.contexts(doc).values())

    def test_14_1_one_identified_thing_takes_metrics_in_its_list(self):
        for doc in ({"results": [{"token": TOK_A}, {"mean_ade": SENTINEL}]},
                    [[{"token": TOK_A}, SENTINEL]],
                    [{"scenario_token": TOK_A, "log_name": LOG_B}, {"ade": SENTINEL, "fde": SENTINEL}],
                    {"results": [{"token": TOK_A}], "mean_ade": SENTINEL}):
            self.assertEqual(self.levels(doc), {"struct_metric"}, doc)
        self.assertEqual(self.levels({"results": [{"token": TOK_A}, {"note": "n"}]}), {"id_list"})
        self.assertEqual(self.levels({"results": [{"token": TOK_A}, {"timestamp": 3}]}), {"id_list"})  # metadata only

    def test_14_2_repeats_and_one_log_count_as_one_thing(self):
        for doc in ({"frames": [{"token": TOK_A, "timestamp": 1}, {"token": TOK_A, "timestamp": 2}], "ade": SENTINEL},
                    {"db_files": [LOG_B + "_00005_00010.db", LOG_B + "_00010_00020.db"], "ade": SENTINEL},
                    {"tokens": [TOK_A, TOK_A], "mean_ade": SENTINEL},
                    {"scenes": [{"token": TOK_A}, {"token": TOK_A, "log": LOG_B}], "mean_ade": SENTINEL},
                    {"scenes": [{"token": TOK_A, "log": LOG_B}, {"token": TOK_C, "log": LOG_B}], "mean_ade": SENTINEL}):
            self.assertEqual(self.levels(doc), {"struct_metric"}, doc)
        self.assertEqual(self.levels({"scenes": [{"token": TOK_A}, {"token": TOK_B}], "mean_ade": SENTINEL}), {"aggregate_metric"})
        self.assertEqual(self.levels({"db_files": [LOG_A + "_00005_00010.db", LOG_B + "_00005_00010.db"], "ade": SENTINEL}),
                         {"aggregate_metric"})

    def test_13_1_isolation_is_kept(self):
        found = self.contexts({"results": [{"token": TOK_A, "ade": SENTINEL}, {"token": TOK_B, "note": "n"}]})
        self.assertEqual((found[("tok16", TOK_A)], found[("tok16", TOK_B)]), ("struct_metric", "id_list"))
        found = self.contexts([{"token": TOK_A, "children": [{"token": TOK_B, "ade": SENTINEL}, {"token": TOK_C}]}])
        self.assertEqual(found[("tok16", TOK_C)], "id_list")  # B's metric never reaches its sibling C
        found = self.contexts({"results": [{"token": TOK_A, "ade": SENTINEL}, {"token": TOK_B}], "summary": {"mean": SENTINEL}})
        self.assertEqual(found[("tok16", TOK_B)], "aggregate_metric")

    def test_14_3_archive_members_that_hit_a_bound_are_flagged(self):
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as archive:
            archive.writestr("small.json", json.dumps({"scenario_token": TOK_A, "ade": SENTINEL}))
            archive.writestr("big.json", json.dumps({"scenes": [{"scenario_token": TOK_B, "tags": ["x"] * 20} for _ in range(50)]}))
        with mock.patch.object(H, "MAX_NODES", 200):
            result = classify("bundle.zip", buffer.getvalue())
        self.assertTrue(result["structural_bound"])
        self.assertFalse(classify("plain.json", json.dumps({"scenario_token": TOK_A})).get("structural_bound", False))


def compressed_rows(rows, protocol=4):
    """A scenario cache as wf_dataset writes it: a pickled list of zlib-compressed pickles."""
    return pickle.dumps([zlib.compress(pickle.dumps(row, protocol=protocol)) for row in rows], protocol=protocol)


class AmendmentA3Tests(unittest.TestCase):
    """Compressed pickles inside pickles (amendment A3)."""

    def test_compressed_cache_rows_are_read_in_row_order(self):
        for protocol in (2, 4, 5):
            for key in ("token", "scenario_token"):
                rows = [{key: t, "agent_tokens": ["ego", a], "labels": [SENTINEL, SENTINEL]}
                        for t, a in ((TOK_A, TOK_C), (TOK_B, TOK_D), (TOK_E, TOK_C))]
                result = classify("temp_config/ex_list_nuplan_val.pkl", compressed_rows(rows, protocol), c=ctx(role="input"))
                self.assertEqual(result["id_order"], [TOK_A, TOK_B, TOK_E], (protocol, key))
                found = {(k, v) for k, v, _c, _f, _ch in result["hits"]}
                self.assertTrue({("tok16", TOK_C), ("tok16", TOK_D)} <= found, (protocol, key))
                self.assertFalse(any(f for k, v, _c, f, _ch in result["hits"] if v in (TOK_C, TOK_D)))  # after "ego": disclosed limitation
                self.assertNotIn(SENTINEL_DIGITS, json.dumps(result))
                self.assertIn("nested_compressed_pickles:3", result["status"])

    def test_a_token_only_list_in_a_row_is_an_id_field(self):
        rows = [{"token": TOK_A, "agent_tokens": [TOK_C, TOK_D]}]
        result = classify("temp_config/ex_list_nuplan_val.pkl", compressed_rows(rows), c=ctx(role="input"))
        self.assertTrue(all(f for k, v, _c, f, _ch in result["hits"] if v in (TOK_C, TOK_D)))
        self.assertEqual(result["id_order"], [TOK_A])

    def test_scan_writes_the_cache_row_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "project"
            (root / "temp_config").mkdir(parents=True)
            rows = [{"token": t, "agent_tokens": ["ego"]} for t in (TOK_B, TOK_A, TOK_E)]
            (root / "temp_config" / "ex_list_nuplan_val.pkl").write_bytes(compressed_rows(rows))
            out = Path(tmp) / "out"
            H.scan(root, out, self_prefixes=[], input_paths=["temp_config/"], p0_paths=None, size_cap=1 << 20, max_read_bytes=10**9,
                   deadline=time.monotonic() + 60, io_reader=counter_reader(), git_runner=None)
            order = json.loads((out / "id_token_order.json").read_text(encoding="utf-8"))
            self.assertEqual(order["temp_config/ex_list_nuplan_val.pkl"], [TOK_B, TOK_A, TOK_E])

    def test_other_compressed_payloads_and_corrupt_streams(self):
        text = zlib.compress(f"note {TOK_A} end".encode())
        result = H.scan_pickle_bytes(pickle.dumps({"blob": text}, protocol=4))
        self.assertIn(("tok16", TOK_A, False), result["hits"])  # inflated text is raw-scanned
        corrupt = b"\x78\x9c" + b"\x00\xff" * 20 + TOK_B.encode()
        result = H.scan_pickle_bytes(pickle.dumps({"blob": corrupt}, protocol=4))
        self.assertIn(TOK_B, {v for _k, v, _f in result["hits"]})  # not a zlib stream: scanned as before
        self.assertFalse(result["parse_failed"])

    def test_nesting_depth_is_bounded(self):
        inner = pickle.dumps({"token": TOK_A}, protocol=4)
        level2 = pickle.dumps([zlib.compress(inner)], protocol=4)
        level3 = pickle.dumps([zlib.compress(level2)], protocol=4)
        outer = pickle.dumps([zlib.compress(level3)], protocol=4)
        result = H.scan_pickle_bytes(outer)
        self.assertNotIn(("tok16", TOK_A, True), result["hits"])  # beyond MAX_NESTED_PICKLE the payload stays compressed
        self.assertTrue(result["parse_failed"])  # ... and the result is graded strictly (12.3)
        self.assertIn("nested_depth_exceeded", result["status"])
        self.assertTrue(H.scan_pickle_bytes(level3)["hits"])  # two levels are read
        self.assertFalse(H.scan_pickle_bytes(level3)["parse_failed"])

    def test_inflate_bounds_are_per_file_failures(self):
        rows = [{"token": TOK_A, "pad": "x" * 5000}, {"token": TOK_B, "pad": "y" * 5000}]
        with mock.patch.object(H, "MAX_INFLATE_PAYLOAD", 1000):
            result = classify("temp_config/ex_list_nuplan_val.pkl", compressed_rows(rows), c=ctx(role="input"))
        self.assertTrue(result["parse_failed"] and result["structural_bound"])
        with mock.patch.object(H, "MAX_INFLATE_FILE", 6000):
            result = classify("temp_config/ex_list_nuplan_val.pkl", compressed_rows(rows), c=ctx(role="input"))
        self.assertTrue(result["parse_failed"] and result["structural_bound"])


def make_token_tables_mini(base: Path) -> Path:
    mini = base / "mini_tables"
    mini.mkdir()
    for logname, scene, track, box, shared in ((LOG_A, TOK_A, TOK_C, "0b0b0b0b0b0b0b0b", "0c0c0c0c0c0c0c0c"),
                                               (LOG_B, TOK_B, TOK_D, "0d0d0d0d0d0d0d0d", "0c0c0c0c0c0c0c0c")):
        connection = sqlite3.connect(mini / f"{logname}_00005_00100.db")
        connection.executescript("""
            CREATE TABLE log (token BLOB PRIMARY KEY, logfile TEXT, location TEXT);
            CREATE TABLE lidar_pc (token BLOB PRIMARY KEY, timestamp INTEGER);
            CREATE TABLE scene (token BLOB PRIMARY KEY, name TEXT);
            CREATE TABLE track (token BLOB PRIMARY KEY, width REAL);
            CREATE TABLE lidar_box (token BLOB PRIMARY KEY, track_token BLOB, x REAL);
            CREATE TABLE category (token BLOB PRIMARY KEY, name TEXT);
        """)
        connection.execute("INSERT INTO log VALUES (?, ?, ?)", (b"\x01", logname + "_00005_00100", "boston"))
        connection.execute("INSERT INTO lidar_pc VALUES (?, ?)", (bytes.fromhex("0a" * 8), 1))
        connection.execute("INSERT INTO scene VALUES (?, ?)", (bytes.fromhex(scene), "s"))
        connection.execute("INSERT INTO track VALUES (?, ?)", (bytes.fromhex(track), SENTINEL))
        connection.execute("INSERT INTO lidar_box VALUES (?, ?, ?)", (bytes.fromhex(box), bytes.fromhex(track), SENTINEL))
        connection.execute("INSERT INTO category VALUES (?, ?)", (bytes.fromhex(shared), "vehicle"))
        connection.commit()
        connection.close()
    return mini


class AmendmentA2Tests(unittest.TestCase):
    """Token columns of every token table (amendment A2)."""

    def test_tokens_of_other_tables_map_to_their_log(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            mini = make_token_tables_mini(base)
            hits = base / "hits.jsonl"
            wanted = [TOK_A, TOK_C, "0b0b0b0b0b0b0b0b", "0c0c0c0c0c0c0c0c", TOK_E]
            hits.write_text("\n".join(json.dumps({"kind": "tok16", "value": v}) for v in wanted) + "\n", encoding="utf-8")
            summary = H.mini_map(mini, hits, base / "map", expected_dbs=2, max_read_bytes=10**9, deadline=time.monotonic() + 60,
                                 io_reader=counter_reader())
            rows = {r["value"]: r for r in read_csv(base / "map" / "token_map.csv")}
            self.assertEqual((rows[TOK_A]["status"], rows[TOK_A]["parent"], rows[TOK_A]["tables"]), ("mapped", LOG_A, "scene"))
            self.assertEqual((rows[TOK_C]["status"], rows[TOK_C]["parent"], rows[TOK_C]["tables"]), ("mapped", LOG_A, "track"))
            self.assertEqual((rows["0b0b0b0b0b0b0b0b"]["status"], rows["0b0b0b0b0b0b0b0b"]["tables"]), ("mapped", "lidar_box"))
            self.assertEqual(rows["0c0c0c0c0c0c0c0c"]["status"], "unmapped")  # category is never read
            self.assertEqual(rows[TOK_E]["status"], "unmapped")
            self.assertEqual(summary["mapped_by_table"]["tok16"]["track"], 1)
            self.assertEqual(summary["status_by_kind"]["tok16"], {"mapped": 3, "unmapped": 2, "ambiguous": 0})
            self.assertEqual(summary["token_tables_missing_by_db_count"]["ego_pose"], 2)
            self.assertNotIn(SENTINEL_DIGITS, all_output_text(base / "map"))

    def test_a_view_named_like_a_token_table_stops_the_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            mini = make_token_tables_mini(base)
            db = next(mini.glob("*.db"))
            connection = sqlite3.connect(db)
            connection.execute("CREATE VIEW ego_pose AS SELECT token FROM track")
            connection.commit()
            connection.close()
            with self.assertRaises(H.AuditError):
                H.read_mini_db(db, time.monotonic() + 60)

    def test_the_authorizer_still_refuses_other_columns(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = next(make_token_tables_mini(Path(tmp)).glob("*.db"))
            connection = sqlite3.connect("file:" + db.as_posix() + "?mode=ro", uri=True)
            try:
                connection.set_authorizer(H._authorizer(H.MINI_READS))
                for sql in ("SELECT x FROM lidar_box", "SELECT track_token FROM lidar_box", "SELECT token FROM category", "SELECT width FROM track"):
                    with self.assertRaises(sqlite3.DatabaseError, msg=sql):
                        connection.execute(sql).fetchall()
            finally:
                connection.close()


class Round2Tests(unittest.TestCase):
    """Review 043 items and the conditional mini-proven rule (user decision 2026-10-28)."""

    def test_nested_parse_errors_are_strict_and_keep_the_outer_key(self):
        truncated = pickle.dumps({"scenario_token": TOK_A, "ade": SENTINEL}, protocol=4)[:-6]
        result = classify("results/rows.pkl", pickle.dumps([zlib.compress(truncated)], protocol=4))
        self.assertTrue(result["parse_failed"])
        self.assertTrue(all(c == "unparsed_result" for _k, _v, c, _f, _ch in result["hits"]))
        text = H.scan_pickle_bytes(pickle.dumps({"scenario_token": zlib.compress(TOK_B.encode())}, protocol=4))
        self.assertIn(("tok16", TOK_B, True), text["hits"])  # inflated text under an ID key is an ID field
        lst = H.scan_pickle_bytes(pickle.dumps({"scene_tokens": zlib.compress(pickle.dumps([TOK_C, TOK_D], protocol=4))}, protocol=4))
        self.assertTrue({("tok16", TOK_C, True), ("tok16", TOK_D, True)} <= set(lst["hits"]))

    @unittest.skipIf(np is None, "numpy not available to build synthetic arrays")
    def test_numpy_rows_inside_compressed_rows(self):
        rows = [{"token": t, "agent_tokens": ["ego", TOK_C], "agents": np.full((3, 4), SENTINEL, dtype="f4"),
                 "labels": np.full((30, 3), SENTINEL, dtype="f4")} for t in (TOK_A, TOK_B)]
        for protocol in (2, 4, 5):
            result = classify("temp_config/ex_list_nuplan_val.pkl", compressed_rows(rows, protocol), c=ctx(role="input"))
            self.assertEqual(result["id_order"], [TOK_A, TOK_B], protocol)
            self.assertNotIn(SENTINEL_DIGITS, json.dumps(result))

    def test_log_tokens_and_ambiguous_tokens_in_other_tables(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            mini = make_token_tables_mini(base)
            for db in mini.glob("*.db"):  # the same scene token in both logs: ambiguous
                connection = sqlite3.connect(db)
                connection.execute("INSERT INTO scene VALUES (?, ?)", (bytes.fromhex("0e" * 8), "shared"))
                connection.commit()
                connection.close()
            hits = base / "hits.jsonl"
            hits.write_text("\n".join(json.dumps({"kind": "tok16", "value": v}) for v in ("0e" * 8, "01" + "00" * 7)) + "\n", encoding="utf-8")
            H.mini_map(mini, hits, base / "map", expected_dbs=2, max_read_bytes=10**9, deadline=time.monotonic() + 60, io_reader=counter_reader())
            rows = {r["value"]: r for r in read_csv(base / "map" / "token_map.csv")}
            self.assertEqual((rows["0e" * 8]["status"], rows["0e" * 8]["tables"]), ("ambiguous", "scene"))
            self.assertEqual(rows["01" + "00" * 7]["status"], "unmapped")  # log.token b"\x01" is one byte, not a 16-hex token


class ConditionalMiniProvenTests(unittest.TestCase):
    """Index media mapped through a cache that is, or is not, proven to come from the mini."""

    def build(self, base: Path, cache_rows, token_map_rows, parse_failed=False):
        files = {
            "plan.md": "plan",
            "parents.csv": f"role,recording_id\nB,{LOG_C}\nD0,{LOG_P}\n",
            "history.json": json.dumps({"historical_exclusion_source": {"known_mini_parents": [LOG_A, LOG_B]},
                                        "formal_role_exclusions": {"B_union": {"parents": [LOG_A, LOG_B]}, "all_roles_D0_V0_A_B": {"parents": []},
                                                                   "B_only_from_engineering_exposure": {"parents": [LOG_A]}}}),
            "pilot.json": json.dumps({"records": [{"index": 0, "scenario_token": TOK_A, "parent": LOG_A}]}),
            "p0.json": json.dumps({"files": []}),
        }
        for name, text in files.items():
            (base / name).write_text(text, encoding="utf-8")
        ref = {name: {"path": name, "sha256": hashlib.sha256((base / name).read_bytes()).hexdigest()} for name in files}
        config = {"plan": ref["plan.md"], "parents_csv": ref["parents.csv"], "history_exposure": ref["history.json"],
                  "pilot_ledger": ref["pilot.json"], "p0_manifest": ref["p0.json"], "project_root_wsl": "/nowhere/project",
                  "mini_root_wsl": "/nowhere/mini", "self_prefixes": [], "input_paths": ["temp_config/"], "pc2_dirs": ["diag/"],
                  "token_dirs": ["diag/"], "media_prefixes": [], "cache_path": "temp_config/cache.pkl", "mini_expected_dbs": 2,
                  "cache_rows_expected": len(cache_rows), "mini_proven_containers": [], "mini_proven_if_all_rows_map": ["temp_config/cache.pkl"],
                  "scan_limits": {"timeout_seconds": 60, "max_read_mib": 64, "size_cap_mib": 1}, "mini_limits": {"timeout_seconds": 60, "max_read_mib": 64}}
        (base / "config.json").write_text(json.dumps(config), encoding="utf-8")
        sha = hashlib.sha256((base / "config.json").read_bytes()).hexdigest()
        tool_sha = hashlib.sha256(Path(H.__file__).read_bytes()).hexdigest()
        scan, mapd = base / "scan", base / "map"
        scan.mkdir()
        mapd.mkdir()
        hits = [{"path": "assets/demo_index0.gif", "kind": "index", "value": "0", "context": "media_path", "channel": "path", "id_field": True}]
        (scan / "hits.jsonl").write_text("\n".join(json.dumps(h) for h in hits) + "\n", encoding="utf-8")
        (scan / "containers.csv").write_text("path,mtime_ns,has_decimal,role,self,parse_failed\n"
                                             f"temp_config/cache.pkl,1000000000000,False,input,False,{parse_failed}\n", encoding="utf-8")
        (scan / "git_paths.json").write_text(json.dumps({"status": "ok", "paths": {}}), encoding="utf-8")
        (scan / "id_token_order.json").write_text(json.dumps({"temp_config/cache.pkl": cache_rows}), encoding="utf-8")
        (scan / "unreadable.json").write_text("[]", encoding="utf-8")
        (scan / "scan_summary.json").write_text(json.dumps({"provenance": {"config_sha256": sha}, "tool_sha256": tool_sha}), encoding="utf-8")
        with (mapd / "token_map.csv").open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(["kind", "value", "matches", "status", "parent", "tables"])
            writer.writerows(token_map_rows)
        (mapd / "mini_map_summary.json").write_text(json.dumps({"tool_sha256": tool_sha, "provenance": {
            "config_sha256": sha, "hits_sha256": hashlib.sha256((scan / "hits.jsonl").read_bytes()).hexdigest()}}), encoding="utf-8")
        return base / "config.json", sha

    def grade(self, cache_rows, token_map_rows, parse_failed=False):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name)
        config, sha = self.build(base, cache_rows, token_map_rows, parse_failed)
        report = H.run_grade(config, sha, base / "scan", base / "map", base / "grade")
        rows = {r["recording_id"]: r for r in read_csv(base / "grade" / "parent_exposure.csv")}
        return report, rows

    def test_a_fully_linked_cache_limits_index_u_to_mini_parents(self):
        report, rows = self.grade([TOK_A, TOK_B], [["tok16", TOK_A, "1", "mapped", LOG_A, "lidar_pc"], ["tok16", TOK_B, "1", "mapped", LOG_B, "lidar_pc"]])
        self.assertTrue(report["mini_proven_containers_effective"]["conditional"][0]["proven"])
        self.assertEqual((rows[LOG_C]["role"], rows[LOG_C]["u_flag"], rows[LOG_C]["u_causes"]), ("B", "False", ""))
        self.assertEqual((rows[LOG_A]["level"], rows[LOG_A]["u_causes"]), ("E3", "index_cache_candidates"))
        self.assertTrue(report["u_by_cause"]["EXCLUDED"]["index_cache_candidates"] >= 1)

    def test_one_unlinked_row_keeps_all_parents_as_candidates(self):
        for rows_map in ([["tok16", TOK_A, "1", "mapped", LOG_A, "lidar_pc"], ["tok16", TOK_B, "0", "unmapped", "", ""]],
                         [["tok16", TOK_A, "1", "mapped", LOG_A, "lidar_pc"], ["tok16", TOK_B, "1", "mapped", LOG_B, "track"]]):
            report, rows = self.grade([TOK_A, TOK_B], rows_map)
            self.assertFalse(report["mini_proven_containers_effective"]["conditional"][0]["proven"])
            self.assertEqual(rows[LOG_C]["u_flag"], "True")
            self.assertIn("index_cache_candidates", rows[LOG_C]["u_causes"])

    def test_a_partly_read_cache_proves_nothing(self):
        report, rows = self.grade([TOK_A, TOK_B], [["tok16", TOK_A, "1", "mapped", LOG_A, "lidar_pc"], ["tok16", TOK_B, "1", "mapped", LOG_B, "lidar_pc"]],
                                  parse_failed=True)
        item = report["mini_proven_containers_effective"]["conditional"][0]
        self.assertEqual((item["read_completely"], item["proven"]), (False, False))
        self.assertEqual(rows[LOG_C]["u_flag"], "True")

    def test_cache_control_requires_rows_and_order(self):
        report, _rows = self.grade([TOK_A, TOK_B], [["tok16", TOK_A, "1", "mapped", LOG_A, "lidar_pc"], ["tok16", TOK_B, "1", "mapped", LOG_B, "lidar_pc"]])
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(lambda: shutil.rmtree(tmp, ignore_errors=True))
        config, sha = self.build(tmp, [TOK_B, TOK_A], [["tok16", TOK_A, "1", "mapped", LOG_A, "lidar_pc"], ["tok16", TOK_B, "1", "mapped", LOG_B, "lidar_pc"]])
        H.run_grade(config, sha, tmp / "scan", tmp / "map", tmp / "grade")
        controls = json.loads((tmp / "grade" / "controls.json").read_text(encoding="utf-8"))
        self.assertFalse(controls["cache_channel"]["pass"])  # pilot index 0 is not TOK_A in this order
        self.assertFalse(controls["cache_channel"]["order_reproduces_pilot"])


if __name__ == "__main__":
    unittest.main()
