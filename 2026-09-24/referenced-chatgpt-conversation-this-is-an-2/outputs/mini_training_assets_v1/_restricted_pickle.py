"""Read trusted existing pickle caches directly; never call NuplanDataset."""
from collections import Counter
from copy import deepcopy
import hashlib
import importlib
import io
from pathlib import Path
import pickle
import zlib



class _DiscardedMapMetadata:
    """Inert local replacement; no SDK import, IO, or native constructor."""
    __slots__ = ()

    def __new__(cls, *args, **kwargs):
        return object.__new__(cls)

    def __init__(self, *args, **kwargs):
        pass

    def __setstate__(self, state):
        # State values still pass through the restricted unpickler first.
        # Unknown globals in state therefore remain rejected.
        pass


class MetadataCacheUnpickler(pickle.Unpickler):
    """Restore metadata; discard two known map classes without loading the SDK."""
    allowed = {
        ("builtins", "set"), ("builtins", "frozenset"), ("builtins", "slice"),
        ("builtins", "complex"), ("collections", "OrderedDict"),
        ("numpy", "ndarray"), ("numpy", "dtype"),
        ("numpy.core.multiarray", "_reconstruct"), ("numpy.core.multiarray", "scalar"),
        ("numpy._core.multiarray", "_reconstruct"), ("numpy._core.multiarray", "scalar"),
        ("numpy.core.numeric", "_frombuffer"), ("numpy._core.numeric", "_frombuffer"),
    }
    discarded_maps = {
        ("nuplan.common.maps.nuplan_map.nuplan_map", "NuPlanMap"),
        ("nuplan.database.maps_db.gpkg_mapsdb", "GPKGMapsDB"),
    }

    def __init__(self, file, discarded_native_types=None):
        super().__init__(file)
        self.discarded_native_types = (discarded_native_types
                                       if discarded_native_types is not None else set())

    def find_class(self, module, name):
        if (module, name) in self.discarded_maps:
            self.discarded_native_types.add(module + "." + name)
            return _DiscardedMapMetadata
        if (module, name) not in self.allowed:
            raise pickle.UnpicklingError("Cache object requires unsupported native restoration: %s.%s" % (module, name))
        return getattr(importlib.import_module(module), name)


def metadata_load(file, discarded_native_types=None):
    return MetadataCacheUnpickler(file, discarded_native_types).load()

