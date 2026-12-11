"""Bound stream-injection environment fixture; uses the same actual F3 producer."""
import os
from pathlib import Path
import subprocess
import sys
from amendment01.common import digest, require
from synthetic import provider as base

require(digest(Path(base.__file__)) == "0026911d57d23f8c78ac1ff0bf89df6822ce3551e4d9a6e04db8c78078691a27", "base synthetic provider changed")
SCORER, truth, label_free = base.SCORER, base.truth, base.label_free


def f3(*args):
    print("python_scientific=12.34", flush=True)
    os.write(1, b"native_scientific=12.34\n")
    os.write(2, b"native_error_scientific=12.34\n")
    subprocess.run([sys.executable, "-I", "-B", "-c", "print('child_scientific=12.34')"], check=True)
    return base.f3(*args)
