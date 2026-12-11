"""Verified first-pair entry. Science streams remain under the supplied restricted root."""

from dataclasses import asdict
from pathlib import Path
import json
import os
import sys

from .common import digest, load, object_digest, require, write_once
from .evidence import ARMS, verify_pair
from .publication import evaluate, status
from .sources import baseline
from .statistics import support_statistics


AMENDMENT = "2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d"
CONFIRMATION = "e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998"
DISPATCH = "31b4abe69ab54d1eb5d395c2b1776f182d53ee3fe08f3d0f8126452dca5aaee2"


def pinned_file(root, reference):
    relative = Path(reference["path"])
    require(not relative.is_absolute() and ".." not in relative.parts and relative.parts, "unsafe input file reference")
    path = root / relative
    require(path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(root), "input outside restricted root")
    require(digest(path) == reference["sha256"], "input SHA differs")
    return path


def verify_implementation(manifest):
    root = Path(__file__).resolve().parent
    required = {path.name for path in root.glob("*.py")}
    require(set(manifest) == required, "implementation manifest is incomplete")
    for name, expected in manifest.items():
        require(digest(root / name) == expected, "loaded implementation source differs")
    return object_digest(manifest)


def prepare(root, request):
    registration = load(pinned_file(root, request["registration"]))
    require(registration.get("mode") in {"synthetic", "live"}, "execution mode was not registered")
    if registration["mode"] == "live":
        require(os.name == "posix" and root.stat().st_uid == os.getuid()
                and root.stat().st_mode & 0o777 == 0o700, "live restricted root privacy unverified")
    require(registration["profile"] == {"amendment_sha256": AMENDMENT, "confirmation_sha256": CONFIRMATION,
                                       "dispatch_sha256": DISPATCH, "s3": True},
            "registration differs from the confirmed S3 candidate")
    require(tuple(registration["candidates"]) == ARMS, "first-pair arms must be ordered")
    implementation_sha = verify_implementation(request["implementation_files"])
    refs = {key: pinned_file(root, ref) for key, ref in request["data"].items()}
    require(set(refs) == {"authority", "roster", "identity_fields"}, "frozen data identities missing")
    inputs_sha = object_digest({name: digest(path) for name, path in sorted(refs.items())})
    gates = verify_pair(root, registration["candidates"], request["pins"], implementation_sha, inputs_sha)
    if gates.state != "ready":
        return gates, registration, implementation_sha, inputs_sha, None
    systems = []
    for arm in ARMS:
        reconciliation = load(pinned_file(root, request["pins"][arm]["reconcile"]))
        path = pinned_file(root, reconciliation["artifacts"]["per_window"])
        rows = load(path)
        require(len(rows) == registration["candidates"][arm]["expected_windows"], "per-window extraction coverage differs")
        systems.append(rows)
    d5, _ = baseline(request["workspace"])
    stats = support_statistics(systems, load(refs["authority"]), load(refs["roster"]), load(refs["identity_fields"]), d5)
    values = {metric: stats[metric]["first_original"]["bands"]["e"] for metric in ("J", "H", "Hdel")}
    input_path = root / "first_pair_intervals.json"
    write_once(root / "first_pair_statistics.json", stats)
    sha = write_once(input_path, values)
    return gates, registration, implementation_sha, inputs_sha, {"path": input_path.name, "sha256": sha}


def run_request(path, expected_sha):
    require(digest(path) == expected_sha, "frozen request bytes differ")
    request = load(path)
    root = Path(request["root"])
    require(root.is_dir() and not root.is_symlink() and root.resolve() == root, "restricted output root is not canonical")
    captured = root / "entry_control"
    captured.mkdir()
    from contextlib import redirect_stderr, redirect_stdout

    with (captured / "stdout.txt").open("x", encoding="utf-8") as out, \
            (captured / "stderr.txt").open("x", encoding="utf-8") as err, redirect_stdout(out), redirect_stderr(err):
        try:
            gates, registration, implementation, inputs, intervals_pin = prepare(root, request)
            write_once(captured / "gate_status.json", asdict(gates))
            if gates.state != "ready":
                return status(gates.state)
            return evaluate(root, registration["candidates"], request["pins"], implementation, inputs, intervals_pin, write_once)
        except Exception:
            import traceback

            traceback.print_exc()
            return status("integrity_stop")


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path)
    parser.add_argument("--expect-request-sha", required=True)
    args = parser.parse_args()
    try:
        answer = run_request(args.request, args.expect_request_sha)
    except Exception:
        answer = status("integrity_stop")
    print(json.dumps(answer, sort_keys=True))
    return 2 if answer.get("status") == "integrity_stop" else 0


if __name__ == "__main__":
    sys.exit(main())
