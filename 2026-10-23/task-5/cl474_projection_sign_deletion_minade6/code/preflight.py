import json
from pathlib import Path
import zipfile

import numpy as np
import cl240_core as C
import cl240_run as R
from cl131 import ledger as L
from cl131.common import tools_sha256

HERE = Path(__file__).resolve().parent
PARAM = json.loads((HERE / "config.json").read_text())
DEPLOY = Path(PARAM["cl240"])


def config(dry=False):
    for filename, key in [("cl240_core.py", "core_sha256"), ("cl240_run.py", "run_sha256"),
                          ("config_real.json", "real_config_sha256")]:
        if R.sha256_file(DEPLOY / filename) != PARAM[key]:
            raise RuntimeError("SHA mismatch: " + filename)
    cfg = json.loads((DEPLOY / "config_real.json").read_text())
    if dry:
        cfg["dryrun"] = json.loads((DEPLOY / "config_dry.json").read_text())["dryrun"]
    if tools_sha256() != cfg["tools_sha256"]:
        raise RuntimeError("CL131 tools mismatch")
    return cfg


def main():
    results = {}
    reference = None
    for seed in config()["seeds"]:
        ledger = Path(seed["ledger"])
        for key, path in [("wq", seed["wq"]), ("unlock", seed["unlock"]), ("ledger_header", ledger / "HEADER.json")]:
            if R.sha256_file(path) != seed[key + "_sha256"]:
                raise RuntimeError("SHA mismatch: " + key)
        if json.loads((ledger / "HEADER.json").read_text())["split"] != "dev":
            raise RuntimeError("expected dev")
        index = L._ledger_rows(str(ledger))
        wq = R.read_wq(seed["wq"])
        assert set(index) == set(wq)
        if reference is None:
            reference = set(index)
        assert set(index) == reference
        counts = np.zeros(3, dtype=np.int64)
        expected = counts.copy()
        shapes = set()
        for w, row in index.items():
            path = ledger / row["file"]
            with np.load(path, allow_pickle=False) as z:
                kind = z["a_type"].astype(np.int64)
            with zipfile.ZipFile(path) as archive, archive.open("traj.npy") as stream:
                version = np.lib.format.read_magic(stream)
                if version != (1, 0):
                    raise RuntimeError("unexpected ndarray header version")
                shape = np.lib.format.read_array_header_1_0(stream)[0]
            n = int(row["n_actions"])
            assert shape[0] == n == len(kind) and len(shape) == 4 and shape[1] == 6 and shape[2] >= 30 and shape[3] >= 2
            shapes.add(shape)
            candidates = int(wq[w]["L_w"])
            slots, rem = divmod(n - 1, candidates + 1)
            observed = np.bincount(kind, minlength=3)
            wanted = [1, slots, slots * candidates]
            assert rem == 0 and np.array_equal(wanted, observed)
            counts += observed
            expected += wanted
        results[str(seed["system"])] = dict(windows=len(index), observed=counts.tolist(), index=expected.tolist(),
                                              shapes=[list(s) for s in sorted(shapes)])
        print("count/shape OK", seed["system"], flush=True)
    Path("preflight.json").write_text(json.dumps(results))


if __name__ == "__main__":
    main()
