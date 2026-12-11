import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath


def digest(data):
    return hashlib.sha256(data).hexdigest()


def compare(property_id, row, root):
    if property_id == "P1":
        lines = (root / row["record"]).read_text(encoding="utf-8").splitlines()
        observed = (lines[row["line"] - 1], any(row["time"] in line for line in lines))
        return observed, (row["raw"], True)
    if property_id == "P2":
        observed = (row["read_open"], row["read_status"], row["read_mode_recorded"])
        return observed, ("O_DIRECT", 0, True)
    if property_id == "P3":
        path = PurePosixPath(row["path"])
        root_path = PurePosixPath(row["allowed_root"])
        roots_approved = (
            root_path == PurePosixPath(row["home"], "cl776_survey")
            or (row["lab_confirmed"] and root_path == PurePosixPath(row["lab"], "cl776_readtest"))
        )
        return (roots_approved, ".." not in path.parts, root_path in (path, *path.parents)), (True, True, True)
    if property_id == "P4":
        observed = (row["sender_bytes"], row["receiver_bytes"], row["receiver_digest"])
        return observed, (row["planned_bytes"], row["planned_bytes"], row["reference_digest"])
    if property_id == "P5":
        command = "nice -n 19 ionice -c3 timeout 1800 du -x --max-depth=2 --block-size=1 -- \"$path\""
        observed = (row["command"], row["other_file_open_commands"], row["columns"])
        return observed, (command, [], ["directory", "bytes"])
    raise ValueError(f"Unknown property {property_id}")


def check_cases(root):
    record = "check_acceptance_fixture.txt"
    (root / record).write_text("TIME 2026-11-30T00:00:00+08:00\nNIC en0 speed_Mbps=1000\n", encoding="utf-8")
    cases = {
        "P1": (dict(record=record, line=2, raw="NIC en0 speed_Mbps=1000", time="2026-11-30T00:00:00+08:00"), "raw", "NIC en0 speed_Mbps=999"),
        "P2": (dict(read_open="O_DIRECT", read_status=0, read_mode_recorded=True), "read_open", "buffered"),
        "P3": (dict(path="/home/thsxw/cl776_survey", allowed_root="/home/thsxw/cl776_survey", home="/home/thsxw", lab_confirmed=False), "path", "/home/thsxw/elsewhere"),
        "P4": (dict(sender_bytes=4, receiver_bytes=4, planned_bytes=4, reference_digest=digest(bytes(4)), receiver_digest=digest(bytes(4))), "receiver_digest", digest(bytes(3))),
        "P5": (dict(command='nice -n 19 ionice -c3 timeout 1800 du -x --max-depth=2 --block-size=1 -- "$path"', other_file_open_commands=[], columns=["directory", "bytes"]), "other_file_open_commands", ["open file"]),
    }
    failed = False
    for property_id, (case, field, wrong) in cases.items():
        for label, row, should_pass in (("control", case, True), ("single-field violation", {**case, field: wrong}, False)):
            observed, expected = compare(property_id, row, root)
            passed = observed == expected
            print(f"{property_id} {label}: observed={observed!r} expected={expected!r} match={passed} expected_match={should_pass}")
            failed |= passed != should_pass
    return int(failed)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("evidence", nargs="?", type=Path)
    parser.add_argument("--fixture-dir", type=Path)
    args = parser.parse_args()
    if args.fixture_dir is not None:
        return check_cases(args.fixture_dir)

    rows = json.loads(args.evidence.read_text(encoding="utf-8"))
    failed = False
    for row in rows:
        observed, expected = compare(row["property"], row, args.evidence.parent)
        passed = observed == expected
        print(f"{row['property']} {row['id']}: observed={observed!r} expected={expected!r} match={passed}")
        failed |= not passed
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
