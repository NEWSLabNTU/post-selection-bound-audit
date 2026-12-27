"""Checks of the held-out chain on the development ledgers (world of make_world_dev.py): apply, a second computation of every arm window by window without actions.py, then the label join on the package.
usage: python -B check_dev_chain.py APPLY_CODE JOIN_R1 JOIN_R2 ROOT      prints PASS / FAIL / FACT lines
Three processes, one per seed, compare; nothing here imports the apply program."""
import copy
import hashlib
import json
import math
import struct
import subprocess
import sys
import time
from functools import lru_cache
from multiprocessing import get_context
from pathlib import Path

APPLY, JOIN_R1, JOIN_R2, ROOT = (Path(x) for x in sys.argv[1:5])
sys.path[:0] = [str(APPLY)]
import numpy as np  # noqa: E402
from cl162 import features_v1 as FV  # noqa: E402
from wfledger.storage import file_sha, json_new  # noqa: E402

SYSTEMS, K = (20261006, 20261007, 20261008), 31
world = json.loads((ROOT / 'standins.json').read_bytes())
failed, MEMO, t0 = [], {}, time.time()
references = json.loads((ROOT / 'references.json').read_bytes())['systems']


def check(name, ok, detail=''):
    print('%6.0f %s %s %s' % (time.time() - t0, 'PASS' if ok else 'FAIL', name, detail), flush=True)
    if not ok:
        failed.append(name)
