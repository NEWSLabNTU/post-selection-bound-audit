"""Local check of the new loader using ordinary source bytes only."""

import csv
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
from unittest.mock import patch


def check(label, observed, expected):
    print(f"{label} expected={expected!r} observed={observed!r}", flush=True)
    if observed != expected:
        raise AssertionError(label)


def main(root):
    loader_path = Path(__file__).with_name("ab_a24_selective_30d.py")
    spec = spec_from_file_location("ab_a24_selective_30d", loader_path)
    loader = module_from_spec(spec)
    spec.loader.exec_module(loader)
    with loader.MANIFEST.open(encoding="utf-8", newline="") as stream:
        entries = list(csv.DictReader(stream, delimiter="\t"))
    names = {row["module"] for row in entries}
    allowed = {loader.MANIFEST.resolve()}
    allowed.update(root / row["T5_relative_source"] for row in entries)
    alter = root / entries[-1]["T5_relative_source"]
    actual_read = Path.read_bytes
    expected_calls = [loader.MANIFEST.resolve()] + [
        root / row["T5_relative_source"] for row in entries
    ]
    opened = []

    def read(path):
        if path not in allowed:
            raise AssertionError("path outside the ordinary assembly")
        opened.append(path)
        return actual_read(path)

    def changed_one(path):
        raw = read(path)
        return raw + b"\n" if path == alter else raw

    with patch.object(Path, "read_bytes", changed_one):
        try:
            loader.load_adapter(root)
        except ValueError as error:
            observed = str(error).split(" expected=", 1)[0]
        else:
            observed = "accepted"
    check("one changed source", observed, "software-sha a24_custody_q7.py")
    check("imports after rejection", sorted(names.intersection(sys.modules)), [])
    check("negative ordinary opens in order", opened == expected_calls, True)

    opened.clear()
    with patch.object(Path, "read_bytes", read):
        module = loader.load_adapter(root)
    check("positive ordinary opens in order", opened == expected_calls, True)
    check("manifest source count", len(entries), 18)
    check("loaded source count", len(names.intersection(sys.modules)), 18)
    check("original custody call", module.run_a24_from_custody.__module__, "a24_custody_q7")
    check("same Member class", module.Member is sys.modules["run_ab_a24_29q"].Member, True)
    check("same VerifiedGrant class",
          module.VerifiedGrant is sys.modules["authorize_ab_a24"].VerifiedGrant, True)
    print("RESULT: PASS", flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(strict=True))
