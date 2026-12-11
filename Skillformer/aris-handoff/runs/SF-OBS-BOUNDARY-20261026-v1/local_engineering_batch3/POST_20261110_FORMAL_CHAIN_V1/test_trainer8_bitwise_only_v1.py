# -*- coding: utf-8 -*-
"""Suite `trainer8bw`: only the bitwise class of test_trainer8_v1 (five CPU trainings against v7/v6, about 20
minutes each on 241; split from trainer8b, which ran out its 4,200 s budget in t241s2c after three of them)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I leaves the script's folder off sys.path

from test_trainer8_v1 import BitwiseV8, main  # noqa: F401

if __name__ == "__main__":
    main()
