# -*- coding: utf-8 -*-
"""Derive the 241 page-cache warmers and their stop tool from the 243 versions (2026-11-12, user: "预热吧").

Why: on 241 qraw1002's training process waits on the HDD (D state, GPU0 idle, ~810 updates/h); on 243 the same
warmers kept D0/V0 in page cache and qraw1001 finished in about 2.5 h.
Sources (unchanged): ../POST_20261108_DIAG_BATCH_V1/{d0_cache_warm_v1, v0_cache_warm_v1, warm_stop_v7, test_warm_stop_v7}.py
Changes, each an exact text swap with a checked count; nothing else differs:
- transport: the 241 site transport ../POST_20261110_FORMAL_CHAIN_V1/RERUN_V1_241/first_d0_server_request_runner_v3.py
  (HOST thsxw@10.4.42.241, asserted) instead of aris-handoff/tools (243);
- warm_stop: the 241 read-only probe's REMOTE (same folder) instead of the 243 probe's;
- every "/mnt/disk1/thsxw/skillformer_obs_boundary_v1" -> "/home/thsxw/skillformer_obs_boundary_v1" (241 WORK);
- warm_stop: WARMERS (the started warmers' PID, starttime, folder, role root) comes from WARMERS241.json in this
  folder, written from the start records after a warmer starts; each row is checked: label [a-z0-9]{1,24}, positive
  integers, folder exactly SELFTESTS/d0warm_<label> with the D0 inputs root or SELFTESTS/v0warm_<label> with the V0 root.
UID (1000090) is the same on 241 (checked with `id -u` on 2026-11-12).
usage: python -I -B derive_warm241_v1.py
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "POST_20261108_DIAG_BATCH_V1"
OLD_BASE = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
NEW_BASE = "/home/thsxw/skillformer_obs_boundary_v1"
OLD_TRANSPORT = '''ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
sys.path.insert(0, str(ROOT / "aris-handoff/tools"))
import first_d0_server_request_runner_v3 as transport  # noqa: E402
'''
NEW_TRANSPORT = '''ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
SITE_DIR = HERE.parent / "POST_20261110_FORMAL_CHAIN_V1" / "RERUN_V1_241"  # 241 site transport and probe
sys.path.insert(0, str(SITE_DIR))
import first_d0_server_request_runner_v3 as transport  # noqa: E402
if transport.HOST != "thsxw@10.4.42.241" or Path(transport.__file__).resolve().parent != SITE_DIR.resolve():
    raise SystemExit("241 transport differs")
'''


def swap(text, old, new, count=1):
    found = text.count(old)
    if found != count:
        raise SystemExit("swap count %d != %d: %r" % (found, count, old[:80]))
    return text.replace(old, new)


def main():
    out = {}
    for name, extra in (("d0_cache_warm_v1.py", None), ("v0_cache_warm_v1.py", None),
                        ("warm_stop_v7.py", "stop"), ("test_warm_stop_v7.py", "test")):
        t = (SRC / name).read_text(encoding="utf-8")
        t = '# 241 site version, derived by derive_warm241_v1.py (2026-11-12); see that file for every change.\n' + t
        if extra != "test":
            t = swap(t, OLD_TRANSPORT, NEW_TRANSPORT)
        n = t.count(OLD_BASE)
        t = t.replace(OLD_BASE, NEW_BASE)
        if extra == "stop":
            t = swap(t, '''sys.path.insert(0, str(PROBE_DIR))
from readonly_server_probe_v2 import REMOTE as PROBE_REMOTE  # noqa: E402''',
                     '''from readonly_server_probe_v2 import REMOTE as PROBE_REMOTE  # noqa: E402  (241 probe, SITE_DIR)
if Path(sys.modules["readonly_server_probe_v2"].__file__).resolve().parent != SITE_DIR.resolve():
    raise SystemExit("241 probe differs")''')
            t = swap(t, '''WARMERS = {"w0658": (4096789, 30712058, SELFTESTS + "/d0warm_w0658", BASE + "/a4_roles_d0_20261106_v1/D0/inputs"),
           "w0728": (4114459, 30900220, SELFTESTS + "/v0warm_w0728", BASE + "/a4_roles_v0_20261106_v1/V0")}''',
                     '''D0_ROOT, V0_ROOT = BASE + "/a4_roles_d0_20261106_v1/D0/inputs", BASE + "/a4_roles_v0_20261106_v1/V0"


def load_warmers(path):
    """241: the started warmers, from the start records (WARMERS241.json); every row checked."""
    if not path.is_file():
        return {}
    rows = json.loads(path.read_bytes())
    out = {}
    for label, row in rows.items():
        ok = (re.fullmatch(r"[a-z0-9]{1,24}", label) and isinstance(row, list) and len(row) == 4
              and all(type(x) is int and x > 0 for x in row[:2])
              and tuple(row[2:]) in {(SELFTESTS + "/d0warm_" + label, D0_ROOT), (SELFTESTS + "/v0warm_" + label, V0_ROOT)})
        if not ok:
            raise SystemExit("WARMERS241 row differs: " + label)
        out[label] = tuple(row)
    return out


WARMERS = load_warmers(HERE / "WARMERS241.json")''')
        if n == 0 and extra != "test":
            raise SystemExit("no base path in " + name)
        (HERE / name).write_bytes(t.encode("utf-8"))
        out[name] = {"sha256": hashlib.sha256((HERE / name).read_bytes()).hexdigest(), "base_swaps": n}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
