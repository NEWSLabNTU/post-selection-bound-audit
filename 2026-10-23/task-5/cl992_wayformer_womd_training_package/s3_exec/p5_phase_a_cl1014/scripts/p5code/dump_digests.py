"""Print {record_key, digests} for every record of a builder output's 0.h5 (CL1014 P4 violation case V5)."""
import json, sys
from pathlib import Path
import h5py
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fingerprint as fp
with h5py.File(Path(sys.argv[1]) / '0.h5', 'r') as f:
    for k in f.keys():
        print(json.dumps({'record_key': k, 'digests': fp.group_digests(f[k])}, sort_keys=True))
