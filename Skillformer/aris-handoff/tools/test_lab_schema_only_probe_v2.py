#!/usr/bin/env python3
"""Local-only tests for lab_schema_only_probe_v2; no SSH or nuPlan data."""

from __future__ import annotations

import importlib.util
import hashlib
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest import mock


MODULE_PATH = Path(__file__).with_name("lab_schema_only_probe_v2.py")
SPEC = importlib.util.spec_from_file_location("lab_schema_only_probe_v2", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
PROBE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PROBE)


class SchemaOnlyProbeTests(unittest.TestCase):
    def test_schema_reader_reports_columns_without_rows(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "sample.db"
            connection = sqlite3.connect(path)
            try:
                connection.execute(
                    "CREATE TABLE sample (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)"
                )
                connection.execute("INSERT INTO sample(payload) VALUES ('must_not_emit')")
                connection.commit()
            finally:
                connection.close()

            result = PROBE.inspect_schema(path, "sample.db")
            self.assertEqual(result["schema_object_count"], 1)
            self.assertEqual(result["objects"][0]["name"], "sample")
            self.assertEqual(
                [column["name"] for column in result["objects"][0]["columns"]],
                ["id", "payload"],
            )
            self.assertNotIn("must_not_emit", str(result))

    def test_validation_rejects_relative_and_unapproved_paths(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            target = root / "unapproved.db"
            target.write_bytes(b"not-empty")
            with self.assertRaises(PROBE.ProbeError):
                PROBE.validate_target(root, Path("relative.db"))
            with self.assertRaises(PROBE.ProbeError):
                PROBE.validate_target(root, target)

    def test_parser_rejects_missing_db(self) -> None:
        with self.assertRaises(SystemExit):
            PROBE.build_parser().parse_args([])

    def test_payload_is_json_serializable_and_uses_booleans(self) -> None:
        payload = PROBE.build_payload({"schema_object_count": 0, "objects": []})
        encoded = json.dumps(payload, allow_nan=False)
        self.assertIn('"query_only": true', encoded)
        self.assertIs(payload["constraints"]["query_only"], True)

    def test_view_is_rejected_before_column_introspection(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "view.db"
            connection = sqlite3.connect(path)
            try:
                connection.execute("CREATE TABLE base (id INTEGER)")
                connection.execute("CREATE VIEW exposed AS SELECT id FROM base")
                connection.commit()
            finally:
                connection.close()
            with self.assertRaisesRegex(PROBE.ProbeError, "views are forbidden"):
                PROBE.inspect_schema(path, "view.db")

    def test_virtual_table_is_rejected_before_column_introspection(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "virtual.db"
            connection = sqlite3.connect(path)
            try:
                try:
                    connection.execute("CREATE VIRTUAL TABLE ft USING fts5(body)")
                except sqlite3.OperationalError as exc:
                    self.skipTest(f"local SQLite has no FTS5: {exc}")
                connection.execute("INSERT INTO ft(body) VALUES ('must_not_read')")
                connection.commit()
            finally:
                connection.close()
            with self.assertRaisesRegex(PROBE.ProbeError, "non-ordinary table"):
                PROBE.inspect_schema(path, "virtual.db")

    def test_authorizer_denies_direct_business_row_read(self) -> None:
        connection = sqlite3.connect(":memory:")
        try:
            connection.execute("CREATE TABLE sample(secret TEXT)")
            connection.execute("INSERT INTO sample VALUES ('hidden')")
            connection.set_authorizer(PROBE._xinfo_authorizer("sample"))
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute("SELECT secret FROM sample").fetchall()
        finally:
            connection.close()

    def test_output_bound_is_fail_closed(self) -> None:
        with mock.patch.object(PROBE, "MAX_OUTPUT_BYTES", 8):
            with self.assertRaisesRegex(PROBE.ProbeError, "output exceeds"):
                PROBE.serialize_payload({"too": "large"})

    def test_validation_rejects_noncanonical_lexical_path(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            folder = root / "folder"
            folder.mkdir()
            target = folder / "sample.db"
            target.write_bytes(b"not-empty")
            with mock.patch.object(
                PROBE,
                "APPROVED_RELATIVE_TARGETS",
                frozenset({"folder/sample.db"}),
            ):
                valid, relative = PROBE.validate_target(root, target)
                self.assertEqual(valid, target)
                self.assertEqual(relative, "folder/sample.db")
                noncanonical = root / "folder" / ".." / "folder" / "sample.db"
                with self.assertRaisesRegex(PROBE.ProbeError, "lexical"):
                    PROBE.validate_target(root, noncanonical)

    def test_registration_bytes_are_hash_bound_before_parsing(self) -> None:
        content = b"recording_id,member_path\nr1,data/cache/sample.db\n"
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            path = root / "sample.csv"
            path.write_bytes(content)
            with (
                mock.patch.object(PROBE, "REGISTRATION_SPLITS", root),
                mock.patch.object(
                    PROBE,
                    "REGISTRATION_SHA256",
                    {"sample.csv": hashlib.sha256(content).hexdigest()},
                ),
            ):
                rows = PROBE._read_registration("sample.csv")
                self.assertEqual(rows[0]["recording_id"], "r1")
                path.write_bytes(content + b"r2,data/cache/other.db\n")
                with self.assertRaisesRegex(PROBE.ProbeError, "hash mismatch"):
                    PROBE._read_registration("sample.csv")

    def test_sqlite_sidecar_is_rejected_before_open(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "sample.db"
            connection = sqlite3.connect(path)
            connection.execute("CREATE TABLE sample(id INTEGER)")
            connection.commit()
            connection.close()
            Path(str(path) + "-wal").write_bytes(b"stale")
            with self.assertRaisesRegex(PROBE.ProbeError, "sidecar"):
                PROBE.inspect_schema(path, "sample.db")


if __name__ == "__main__":
    unittest.main()
