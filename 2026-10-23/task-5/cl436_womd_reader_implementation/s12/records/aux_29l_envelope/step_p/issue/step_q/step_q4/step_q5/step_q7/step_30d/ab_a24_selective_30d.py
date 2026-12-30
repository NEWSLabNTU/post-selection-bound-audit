"""Load the reviewed A24 reader in a fresh, original-custodian process."""

import csv
from hashlib import sha256
from pathlib import Path
import sys
from types import ModuleType


MANIFEST = Path(__file__).with_name("MODULES_AB_A24_30D.tsv")
MANIFEST_SHA256 = "c5a8e1abd1aeb52eca3620988791fe10c0398fdcc7d20b7d8da54b549aabc203"


def _verified_bytes(path, pin):
    raw = path.read_bytes()
    observed = sha256(raw).hexdigest()
    if observed != pin:
        raise ValueError(f"software-sha {path.name} expected={pin} observed={observed}")
    return raw


def load_adapter(software_root):
    """Load the pinned ordinary sources. Return the Q7 module without invoking it."""
    root = Path(software_root).resolve(strict=True)
    manifest = _verified_bytes(MANIFEST, MANIFEST_SHA256)
    entries = list(csv.DictReader(manifest.decode("utf-8").splitlines(), delimiter="\t"))
    sources = {}
    for entry in entries:
        name = entry["module"]
        path = root / entry["T5_relative_source"]
        if name in sys.modules:
            raise ValueError(f"software-already-loaded {name}")
        if path.resolve(strict=True) != path or not path.is_file():
            raise ValueError(f"software-path {name}")
        sources[name] = (path, _verified_bytes(path, entry["sha256"]))

    loaded = []
    try:
        for name, (path, raw) in sources.items():
            module = ModuleType(name)
            module.__file__ = str(path)
            sys.modules[name] = module
            loaded.append(name)
            exec(compile(raw, str(path), "exec", dont_inherit=True), module.__dict__)
    except BaseException:
        for name in reversed(loaded):
            del sys.modules[name]
        raise
    return sys.modules["a24_custody_q7"]
