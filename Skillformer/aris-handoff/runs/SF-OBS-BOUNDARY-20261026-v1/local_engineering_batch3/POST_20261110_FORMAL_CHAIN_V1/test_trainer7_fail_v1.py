# -*- coding: utf-8 -*-
"""Suite `trainer7f`: the request-resolution and failure-class tests of test_trainer7_v1 (split for the time limit)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I leaves the script's folder off sys.path

from test_trainer7_v1 import FailureClassesV7, ResolveV7, main  # noqa: F401

if __name__ == "__main__":
    main()
