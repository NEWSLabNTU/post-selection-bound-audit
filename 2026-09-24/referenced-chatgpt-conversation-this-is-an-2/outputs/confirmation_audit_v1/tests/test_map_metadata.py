"""Map-bearing cache fixtures that never import or construct a real SDK map."""
from contextlib import contextmanager
import importlib
import io
from pathlib import Path
import pickle
import sys
import tempfile
import types
import unittest
from unittest import mock
import zlib

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from confirmation_audit_v1.caches import inspect_cache, metadata_load, trajectory_hash
from confirmation_audit_v1.common import sha


MAP_GLOBAL = ("nuplan.common.maps.nuplan_map.nuplan_map", "NuPlanMap")
DB_GLOBAL = ("nuplan.database.maps_db.gpkg_mapsdb", "GPKGMapsDB")
DISCARDED = sorted("%s.%s" % item for item in (MAP_GLOBAL, DB_GLOBAL))


@contextmanager
def fake_sdk_modules(with_state=False, unknown=False):
    """Serialize SDK-shaped REDUCE objects, then remove every fake SDK module."""
    modules = sorted({".".join(module.split(".")[:i])
                      for module, _ in (MAP_GLOBAL, DB_GLOBAL)
                      for i in range(1, len(module.split(".")) + 1)}, key=len)
    prior = {name: sys.modules.get(name) for name in modules}
    parent_attrs = {}
    constructor_calls, state_calls = [], []
    try:
        for name in modules:
            module = types.ModuleType(name)
            module.__path__ = []
            sys.modules[name] = module
            if "." in name:
                parent, child = name.rsplit(".", 1)
                parent_module = sys.modules[parent]
                old_parent = prior.get(parent)
                parent_attrs[(parent, child)] = (old_parent is not None and hasattr(old_parent, child),
                                                getattr(old_parent, child, None) if old_parent is not None else None)
                setattr(parent_module, child, module)

        def forbidden_init(self, *args):
            constructor_calls.append(args)
            raise AssertionError("Original SDK constructor executed")

        def forbidden_state(self, state):
            state_calls.append(state)
            raise AssertionError("Original SDK state restoration executed")

        def db_reduce(self):
            reduced = (type(self), ("nuplan-maps-v1.0", "/missing/read-only/maps"))
            return reduced + ({"native_map_state": {"paths": ["missing.gpkg"]}},) if with_state else reduced

        def map_reduce(self):
            reduced = (type(self), (self.db, "sg-one-north"))
            return reduced + ({"native_map_state": {"cache": [1, 2, 3]}},) if with_state else reduced

        db_class = type(DB_GLOBAL[1], (), {"__module__": DB_GLOBAL[0], "__init__": forbidden_init,
                                         "__setstate__": forbidden_state, "__reduce__": db_reduce})
        map_class = type(MAP_GLOBAL[1], (), {"__module__": MAP_GLOBAL[0], "__init__": forbidden_init,
                                           "__setstate__": forbidden_state, "__reduce__": map_reduce})
        setattr(sys.modules[DB_GLOBAL[0]], DB_GLOBAL[1], db_class)
        setattr(sys.modules[MAP_GLOBAL[0]], MAP_GLOBAL[1], map_class)
        db = object.__new__(db_class)
        map_object = object.__new__(map_class)
        map_object.db = db
        if unknown:
            unknown_class = type("UnexpectedMap", (), {"__module__": MAP_GLOBAL[0],
                                                       "__init__": forbidden_init,
                                                       "__reduce__": lambda self: (type(self), ())})
            setattr(sys.modules[MAP_GLOBAL[0]], "UnexpectedMap", unknown_class)
            map_object = object.__new__(unknown_class)
        row = {"token": "0123456789abcdef", "labels": np.arange(60, dtype=np.float32).reshape(30, 2),
               "map_api": map_object}
        raw = pickle.dumps([row, row], protocol=4)
        compressed = pickle.dumps([zlib.compress(pickle.dumps(row, protocol=4))], protocol=4)
        yield {"raw": raw, "compressed": compressed, "labels": row["labels"],
               "constructor_calls": constructor_calls, "state_calls": state_calls}
    finally:
        for name, old in prior.items():
            if old is None:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = old
        for (parent, child), (existed, old) in parent_attrs.items():
            # Fake parents have already been removed; only restore pre-existing parents.
            if prior.get(parent) is not None:
                if existed:
                    setattr(sys.modules[parent], child, old)
                elif hasattr(sys.modules[parent], child):
                    delattr(sys.modules[parent], child)


@contextmanager
def no_sdk_imports():
    original_import = importlib.import_module
    attempted = []

    def guard(module, *args, **kwargs):
        if module.startswith("nuplan"):
            attempted.append(module)
            raise AssertionError("SDK import attempted: " + module)
        return original_import(module, *args, **kwargs)

    with mock.patch("confirmation_audit_v1.caches.importlib.import_module", side_effect=guard):
        yield attempted


class MapMetadataTests(unittest.TestCase):
    def fixture(self, **kwargs):
        with fake_sdk_modules(**kwargs) as data:
            # The bytes outlive fake modules, so the reader cannot resolve native SDK classes.
            return data

    def check_read(self, data, payload):
        with tempfile.TemporaryDirectory() as tmp:
            cache = Path(tmp) / "map_cache.pkl"
            cache.write_bytes(payload)
            before = sha(cache)
            with no_sdk_imports() as attempts:
                result = inspect_cache(cache)
            self.assertEqual(result["status"], "read", result.get("error"))
            self.assertEqual(result["extraction_method"], "metadata_only_map_objects_discarded")
            self.assertEqual(result["discarded_native_types"], DISCARDED)
            self.assertEqual(result["historical_checkpoint_binding"], "unknown")
            self.assertTrue(all(row["scenario_token"] == "0123456789abcdef" for row in result["rows"]))
            self.assertTrue(all(row["trajectory_sha256"] == trajectory_hash(data["labels"])
                                for row in result["rows"]))
            self.assertEqual(sha(cache), before)
            self.assertEqual(attempts, [])
            self.assertEqual(data["constructor_calls"], [])
            self.assertEqual(data["state_calls"], [])
            return result

    def test_nested_reduce_preserves_metadata_and_input_hash_without_sdk(self):
        data = self.fixture()
        result = self.check_read(data, data["raw"])
        self.assertEqual(result["count"], 2)

    def test_compressed_row_discards_both_nested_native_types(self):
        data = self.fixture()
        result = self.check_read(data, data["compressed"])
        self.assertEqual(result["count"], 1)

    def test_native_build_state_is_discarded_without_original_setstate(self):
        data = self.fixture(with_state=True)
        self.check_read(data, data["raw"])

    def test_metadata_load_preserves_shared_pickle_memo(self):
        data = self.fixture()
        with no_sdk_imports() as attempts:
            rows = metadata_load(io.BytesIO(data["raw"]))
        self.assertIs(rows[0], rows[1])
        self.assertIs(rows[0]["map_api"], rows[1]["map_api"])
        self.assertEqual(trajectory_hash(rows[0]["labels"]), trajectory_hash(data["labels"]))
        self.assertEqual(attempts, [])
        self.assertEqual(data["constructor_calls"], [])

    def test_unknown_sdk_global_is_still_rejected(self):
        data = self.fixture(unknown=True)
        with tempfile.TemporaryDirectory() as tmp:
            cache = Path(tmp) / "unknown.pkl"
            cache.write_bytes(data["raw"])
            before = sha(cache)
            with no_sdk_imports() as attempts:
                result = inspect_cache(cache)
            self.assertEqual(result["status"], "unreadable")
            self.assertIn("unsupported native restoration", result["error"])
            self.assertIn("UnexpectedMap", result["error"])
            self.assertEqual(sha(cache), before)
            self.assertEqual(attempts, [])
            self.assertEqual(data["constructor_calls"], [])


if __name__ == "__main__":
    unittest.main()
