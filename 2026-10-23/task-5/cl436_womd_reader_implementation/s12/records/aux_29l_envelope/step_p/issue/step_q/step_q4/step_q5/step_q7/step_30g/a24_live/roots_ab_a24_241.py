"""Verify protected A24 receipt contents against independent in-domain controls."""

from copy import deepcopy
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import signal
import stat
import sys
from types import SimpleNamespace


ROOT = Path("/home/thsxw/cl436_womd_reader/a24_ab_direct_30g")
ATTEMPT = "A24-AB-30G-01"
BASE_SHA = "ce968b19ca7a6366c332dd9845b5f5326783105e13dc8f3e0c2e82596f5b4a10"


def _sha(raw):
    return sha256(raw).hexdigest()


def load(path, pin, name):
    if path.resolve(strict=True) != path:
        raise ValueError("staged-path")
    raw = path.read_bytes()
    if _sha(raw) != pin:
        raise ValueError("staged-sha")
    module = module_from_spec(spec_from_file_location(name, path))
    exec(compile(raw, str(path), "exec", dont_inherit=True), module.__dict__)
    return module


def root_authority(base, raw, pin):
    base.need(base.pin(pin) and _sha(raw) == pin, "authority-sha")
    item = json.loads(raw, object_pairs_hook=base.unique)
    base.shape(item, "attempt", "purpose", "release_ref", "owner_score_sha256",
               "owner_forecast_sha256", "control_roots", "scores", "forecasts")
    base.need((item["attempt"], item["release_ref"], item["purpose"], item["owner_score_sha256"],
               item["owner_forecast_sha256"])
              == (ATTEMPT, ATTEMPT, base.PURPOSE, base.OWNER_SCORE, base.OWNER_FORECAST),
              "authority-scope")
    roots = item["control_roots"]
    base.shape(roots, *base.ROOTS)
    for role, finding in roots.items():
        base.shape(finding, "sha256", "evidence_ref")
        base.need(base.ref(finding["evidence_ref"]), "root-custody")
        if role == "original-status":
            base.need(base.pin(finding["sha256"]), "historical-status-binding")
        else:
            base.need(finding["sha256"] is None, "semantic-root-mode")
    return item


def verify_roots(base, original, axis_module, draw_module, issued, authority):
    """Before any score admission, read only the already listed controls once."""
    plan = original.bind_issued_config(issued)
    buffers = {}

    def take(path, pin=None):
        base.need(path not in buffers, "repeated-control-read")
        raw = original.read_regular(path)
        base.need(pin is None or _sha(raw) == pin, "historical-control-binding")
        buffers[path] = raw
        return raw

    roots = base.ROOTS
    status = original.pick(take(roots["original-status"],
                               authority["control_roots"]["original-status"]["sha256"]),
                           {"seeds": {s: {"state": 1, "products_sha256": 1} for s in base.SEEDS}})
    seed = base.SEEDS[0]
    row = status["seeds"][seed]
    base.need(row["state"] == "complete" and base.pin(row["products_sha256"]), "original-seed-state")
    rel = f"seed/{seed}/"
    manifest = original._products(take(f"{plan.run}/{rel}SHA256SUMS.txt", row["products_sha256"]))
    final_leaf = rel + "FINAL_IDS.json"
    final = original._project(take(f"{plan.run}/{final_leaf}", manifest[final_leaf]),
                              "ids", "n", "ordered_ids_sha256", "fold_sha256")
    ids = final["ids"]
    base.need(type(ids) is list and len(ids) == final["n"] == plan.n
              and all(type(k) is str and k for k in ids) and len(set(ids)) == plan.n
              and final["ordered_ids_sha256"] == original._ordered(tuple(ids))
              and base.pin(final["fold_sha256"]), "original-final-axis")
    keys = tuple(ids)

    draw_raw = take(roots["original-draw-receipt"])
    draw = original._project(draw_raw, "ordered_ids_sha256", "fold_sha256", "shape",
                             "n", "draw_ids", "matrix_sha256_int64_le_c")
    n_draws = original.DRAWS
    base.need(draw == {"ordered_ids_sha256": final["ordered_ids_sha256"],
                      "fold_sha256": final["fold_sha256"], "shape": [n_draws, plan.n],
                      "n": plan.n, "draw_ids": [0, n_draws - 1],
                      "matrix_sha256_int64_le_c": plan.draw_pin}, "original-draw-projection")
    matrix = draw_module.build_matrix(plan.n)
    base.need(matrix.shape == (n_draws, plan.n) and matrix.dtype.str == "<i8"
              and matrix.flags.c_contiguous
              and _sha(memoryview(matrix).cast("B")) == plan.draw_pin, "original-draw-generator")

    axis_raw = take(roots["original-common-axis"])
    axis = original.pick(axis_raw, {"axis": {"scheme": 1, "rank": 1, "ordered_sha": 1}})["axis"]
    canonical_axis = axis_module.issue(SimpleNamespace(keys=keys, order_ref=axis_module.ordered_sha(keys)))
    base.need(axis == canonical_axis and axis_module.restore(keys, axis) == keys, "original-axis-projection")
    matrix.flags.writeable = False

    # Only these in-process delivery pins are new. They identify the bytes whose
    # independently determined contents just passed above. They are not historical pins.
    projection = deepcopy(authority)
    for role in ("original-draw-receipt", "original-common-axis"):
        projection["control_roots"][role]["sha256"] = _sha(buffers[roots[role]])
    return plan, matrix, buffers, projection


def work(out, release_sha, base, issued, cfg, authority, a24, controls, joint, original):
    try:
        plan, matrix, buffers, projected = verify_roots(
            base, original, sys.modules["axis_nd"], sys.modules["old_draw"], issued, authority)
        encoded = json.dumps(projected, sort_keys=True, separators=(",", ":")).encode()
        projected = base.decode_authority(encoded, _sha(encoded), cfg)
        base.write_new(out / "control_verification.json", {
            "attempt": ATTEMPT, "checked": base.now(), "draw": "independent-generator-matched",
            "axis": "independent-final-order-matched", "historical_status": "matched",
        })
    except BaseException as error:
        reason = str(error)
        known = {"historical-control-binding", "original-seed-state", "original-final-axis",
                 "original-draw-projection", "original-draw-generator", "original-axis-projection"}
        base.write_new(out / "receipt.json", {
            "attempt": ATTEMPT, "status": "held", "stage": "original-control-verification",
            "pid": os.getpid(), "read_entered": [], "read_stable": [], "exit": 1,
            "reason": reason if reason in known else "control-or-custody-invalid", "finished": base.now(),
        })
        return 1

    def read(path):
        if path in buffers:
            return buffers.pop(path)
        return original.read_regular(path)

    def run_original(config_bytes, authorize, *, read):
        base.need(config_bytes == issued, "issued-config")
        return original._run(plan, authorize, read, lambda _n: matrix)

    endpoint = SimpleNamespace(read_regular=read, run_original=run_original)
    return base.work(out, release_sha, issued, cfg, projected, a24, controls, joint, endpoint)


def main(pin):
    base = load(ROOT / "run_ab_a24_live.py", BASE_SHA, "a24_live_base")
    base.need(ROOT.resolve(strict=True) == ROOT, "release-root")
    state = ROOT.stat()
    base.need(stat.S_IMODE(state.st_mode) == 0o700 and state.st_uid == os.geteuid(),
              "release-protection")
    issued = base.verified_input(ROOT / "config.json", ROOT, base.CONFIG_SHA)
    cfg = base.config_plan(issued)
    authority_path = ROOT / "authority.json"
    authority = root_authority(base, base.verified_input(authority_path, ROOT, pin), pin)
    base.need(stat.S_IMODE(authority_path.stat().st_mode) == 0o600, "authority-protection")
    loader = load(ROOT / "ab_a24_selective_30d.py", base.LOADER_SHA, "a24_verified_loader")
    software = ROOT / "software"
    base.need(software.resolve(strict=True) == software, "software-root")
    a24 = loader.load_adapter(software)
    controls = sys.modules["authorize_ab_a24"]
    joint = sys.modules["run_a24_joint_q5"]
    original = sys.modules["run_ab_a24_29q"]
    out = ROOT / ATTEMPT
    os.umask(0o077)
    out.mkdir(mode=0o700)
    base.write_new(out / "claim.json", {"attempt": ATTEMPT, "authority_sha256": pin, "claimed": base.now()})
    signal.signal(signal.SIGHUP, signal.SIG_IGN)
    pid = os.fork()
    if pid:
        print(f"{ATTEMPT} ACCEPTED", flush=True)
        return 0
    code = 1
    try:
        os.setsid()
        with open(os.devnull, "r+b", buffering=0) as null:
            for fd in (0, 1, 2):
                os.dup2(null.fileno(), fd)
        code = work(out, pin, base, issued, cfg, authority, a24, controls, joint, original)
    except BaseException:
        pass
    os._exit(code)


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("arguments")
        result = main(sys.argv[1])
    except BaseException:
        print(f"{ATTEMPT} HELD", flush=True)
        result = 1
    raise SystemExit(result)
