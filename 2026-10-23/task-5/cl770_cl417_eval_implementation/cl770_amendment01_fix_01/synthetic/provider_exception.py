"""Bound failure environment fixture: fail inside the already spent F3 purpose."""
from pathlib import Path
from amendment01.common import digest, require
from synthetic import provider as base

require(digest(Path(base.__file__)) == "0026911d57d23f8c78ac1ff0bf89df6822ce3551e4d9a6e04db8c78078691a27", "base synthetic provider changed")
SCORER, truth, label_free = base.SCORER, base.truth, base.label_free


def f3(*args):
    base.f3(*args)
    raise RuntimeError("exception_scientific=12.34")
