"""Synthetic proof of metadata-only nuPlan map placeholders; no SDK import."""
import importlib
import io
from pathlib import Path
import pickle
import sys
import types
from unittest import mock
import zlib

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'outputs'))
from confirmation_audit_v1.caches import MetadataCacheUnpickler, trajectory_hash


class IgnoredNativeObject:
    __slots__ = ()

    def __new__(cls, *args, **kwargs):
        return object.__new__(cls)

    def __init__(self, *args, **kwargs):
        pass

    def __setstate__(self, state):
        pass


class RecoveryUnpickler(MetadataCacheUnpickler):
    stubbed_globals = {
        ('nuplan.common.maps.nuplan_map.nuplan_map', 'NuPlanMap'),
        ('nuplan.database.maps_db.gpkg_mapsdb', 'GPKGMapsDB'),
    }

    def find_class(self, module, name):
        if (module, name) in self.stubbed_globals:
            return IgnoredNativeObject
        return super().find_class(module, name)


def load(data):
    return RecoveryUnpickler(io.BytesIO(data)).load()


def fixtures():
    names = sorted({'.'.join(module.split('.')[:i])
                    for module, _ in RecoveryUnpickler.stubbed_globals
                    for i in range(1, len(module.split('.')) + 1)}, key=len)
    old_modules = {name: sys.modules.get(name) for name in names}
    originals_called = []
    try:
        for name in names:
            mod = types.ModuleType(name)
            mod.__path__ = []
            sys.modules[name] = mod
            if '.' in name:
                parent, child = name.rsplit('.', 1)
                setattr(sys.modules[parent], child, mod)
        def forbidden_init(self, *args):
            originals_called.append(args)
            raise AssertionError('Native construction must never run')
        db_cls = type('GPKGMapsDB', (), {
            '__module__': 'nuplan.database.maps_db.gpkg_mapsdb',
            '__init__': forbidden_init,
            '__reduce__': lambda self: (type(self), ('nuplan-maps-v1.0', '/missing/maps')),
        })
        map_cls = type('NuPlanMap', (), {
            '__module__': 'nuplan.common.maps.nuplan_map.nuplan_map',
            '__init__': forbidden_init,
            '__reduce__': lambda self: (type(self), (self.db, 'sg-one-north')),
        })
        sys.modules[db_cls.__module__].GPKGMapsDB = db_cls
        sys.modules[map_cls.__module__].NuPlanMap = map_cls
        db = object.__new__(db_cls)
        map_object = object.__new__(map_cls)
        map_object.db = db
        labels = np.arange(60, dtype=np.float32).reshape(30, 2)
        row = {'token': '0123456789abcdef', 'labels': labels, 'map_api': map_object}
        raw = pickle.dumps([row, row], protocol=4)
        compressed = pickle.dumps([zlib.compress(pickle.dumps(row, protocol=4))], protocol=4)
    finally:
        for name, previous in old_modules.items():
            if previous is None:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = previous
    assert not originals_called
    original_import = importlib.import_module
    def blocked_sdk(module, *args, **kwargs):
        if module.startswith('nuplan'):
            raise AssertionError('SDK import attempted: ' + module)
        return original_import(module, *args, **kwargs)
    with mock.patch('confirmation_audit_v1.caches.importlib.import_module', side_effect=blocked_sdk):
        decoded = load(raw)
        inner = load(zlib.decompress(load(compressed)[0]))
    assert decoded[0]['token'] == inner['token'] == row['token']
    assert trajectory_hash(decoded[0]['labels']) == trajectory_hash(labels)
    assert trajectory_hash(inner['labels']) == trajectory_hash(labels)
    assert decoded[0] is decoded[1]
    assert isinstance(inner['map_api'], IgnoredNativeObject)
    assert not originals_called
    try:
        load(pickle.dumps(Path('/must/not/construct')))
    except pickle.UnpicklingError:
        pass
    else:
        raise AssertionError('Unknown native object was accepted')
    print('Fixture passed: nested two-class REDUCE, compressed rows, shared memo, preserved token/labels, no SDK imports/native constructors, unknown global rejected.')


if __name__ == '__main__':
    fixtures()
