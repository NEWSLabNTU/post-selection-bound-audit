"""Exercise new semantic root, installation and wait receipt logic without host I/O."""

from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def check(label, observation, expected):
    print(f"{label} expected={expected!r} observed={observation!r}", flush=True)
    if observation != expected:
        raise AssertionError(label)


def reject(label, action, expected):
    try:
        action()
    except ValueError as error:
        check(label, str(error), expected)
    else:
        raise AssertionError(label)


def encode(value):
    return json.dumps(value).encode()


def sha(raw):
    return sha256(raw).hexdigest()


def main(root):
    here = Path(__file__).resolve().parent
    base = load("a24_base", here / "run_ab_a24_live.py")
    helper = load("a24_supervisor", here / "hold_ab_a24_241.py")
    roots = load("a24_roots", here / "roots_ab_a24_241.py")
    axis = load("a24_axis", root / "cl1329_keyan11/aux_29l_site/axis_nd.py")
    keys = ("three", "one", "two")
    final = {"ids": list(keys), "n": 3, "ordered_ids_sha256": sha(encode(keys)), "fold_sha256": sha(b"fold")}
    matrix = np.array([[2, 0, 1], [1, 0, 2]], dtype="<i8")
    plan = SimpleNamespace(n=3, run="/fixture", draw_pin=sha(matrix.tobytes()))
    seed_root = plan.run + "/seed/20261006/"
    final_file = seed_root + "FINAL_IDS.json"
    product_file = seed_root + "SHA256SUMS.txt"
    # Mock controls have real digests within the test, but never use a live pathname opener.
    sources = {
        final_file: encode(final),
        product_file: encode({"seed/20261006/FINAL_IDS.json": sha(encode(final))}),
        base.ROOTS["original-draw-receipt"]: encode({
            "ordered_ids_sha256": final["ordered_ids_sha256"], "fold_sha256": final["fold_sha256"],
            "shape": [2, 3], "n": 3, "draw_ids": [0, 1], "matrix_sha256_int64_le_c": plan.draw_pin,
        }),
        base.ROOTS["original-common-axis"]: encode({
            "axis": axis.issue(SimpleNamespace(keys=keys, order_ref=axis.ordered_sha(keys))),
        }),
    }
    status = {"seeds": {"20261006": {"state": "complete", "products_sha256": sha(sources[product_file])}}}
    sources[base.ROOTS["original-status"]] = encode(status)
    issued = b"fixture"
    authority = {"control_roots": {role: {"sha256": sha(encode(status)) if role == "original-status" else None,
                                        "evidence_ref": "synthetic"}
                                   for role in base.ROOTS}}
    opens = []

    def read(path):
        opens.append(path)
        return sources[path]

    def project(raw, *fields):
        given = json.loads(raw)
        return {name: given[name] for name in fields}

    original = SimpleNamespace(bind_issued_config=lambda _: plan, _products=json.loads, read_regular=read,
                               _project=project, _ordered=lambda x: sha(encode(x)), DRAWS=2,
                               pick=lambda raw, _: json.loads(raw))
    draw = SimpleNamespace(build_matrix=lambda _: matrix.copy())

    def verify():
        return roots.verify_roots(base, original, axis, draw, issued, authority)

    _, matched, buffers, projection = verify()
    check("exact same original controls read once", len(opens) == len(set(opens)) == len(buffers), True)
    check("verified draw reused immutable", (np.array_equal(matched, matrix), matched.flags.writeable), (True, False))
    check("transport pins created after semantic proof",
          projection["control_roots"]["original-common-axis"]["sha256"] == sha(sources[base.ROOTS["original-common-axis"]]),
          True)
    axis_file = base.ROOTS["original-common-axis"]
    axis_before = sources[axis_file]
    wrong_order = (keys[1], keys[0], keys[2])
    sources[axis_file] = encode({"axis": axis.issue(SimpleNamespace(keys=wrong_order,
                                                                 order_ref=axis.ordered_sha(wrong_order)))})
    reject("self-consistent substituted axis", verify, "original-axis-projection")
    sources[axis_file] = axis_before
    draw_file = base.ROOTS["original-draw-receipt"]
    different_draw = json.loads(sources[draw_file])
    different_draw["matrix_sha256_int64_le_c"] = sha(b"another receipt")
    sources[draw_file] = encode(different_draw)
    reject("substituted draw receipt", verify, "original-draw-projection")

    packed = (here / "A24_AB_30G_STAGE.zip").read_bytes()
    check("exclusive installation input inventory", len(helper.members_of(packed)), 23)
    reject("tampered install archive", lambda: helper.members_of(packed + b"x"), "bundle-sha")
    # Represent Linux waitpid results locally without claiming a real worker ran here.
    def exit_from_wait(raw):
        return -(raw & 0x7f) if raw & 0x7f else raw >> 8

    receipt = {"pid": 812, "exit": 0, "status": "done"}
    with patch.object(helper.os, "waitstatus_to_exitcode", exit_from_wait, create=True):
        result = helper.observed_exit(0, 812, 0, receipt)
        check("waitpid and worker receipt agree", result["status"], "done")
        result = helper.observed_exit(0, 812, 9, receipt)
        check("receipt cannot mask signal exit", (result["status"], result["worker_exit"]), ("held", -9))
        result = helper.observed_exit(0, 813, 0, receipt)
        check("receipt from another PID", result["status"], "held")
    print("RESULT: PASS", flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(strict=True))
