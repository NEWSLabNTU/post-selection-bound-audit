"""One released AutoBot A24 attempt inside the original 241 holder."""

from dataclasses import replace
from datetime import datetime, timezone
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import isfinite
import os
from pathlib import Path, PurePosixPath
import re
import signal
import stat
import sys


ROOT = Path("/home/thsxw/cl436_womd_reader/a24_ab_direct_30g")
RUN = "/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root"
AXIS = "/home/thsxw/cl1329_b2_01/AUX29L-ND01/receipt.json"
ATTEMPT = "A24-AB-30G-01"
PURPOSE = "CL436-A24-AutoBot"
SEEDS = ("20261006", "20261007", "20261008")
OWNER_SCORE = "4e5777667ffc186c55f044fb2890f7a5ab3966f5f25ef5e51eefdbdc15d2bce5"
OWNER_FORECAST = "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
WRITER_MANIFEST = "c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987"
CONFIG_SHA = "1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1"
LOADER_SHA = "cd7ea7975b25385f224ae3f0b431b1a2cf831f1a112bea7a5540c4e4f069cea1"
COLUMNS = ("window_ids_json", "offsets", "top1_ade", "pw_ade", "min_ade", "top1_mode")
ROOTS = {
    "original-status": RUN + "/run/STATUS.json",
    "original-draw-receipt": RUN + "/shared/INDEX_RECEIPT.json",
    "original-common-axis": AXIS,
}
PRODUCTS = {"products": "SHA256SUMS.txt", "input-status": "INPUT_STATUS.json",
            "final-ids": "FINAL_IDS.json", "mixed-error-store": "store_{seed}.npz"}
SCORE_PATHS = {f"{RUN}/seed/{seed}/store_{seed}.npz": seed for seed in SEEDS}
STATS = ("greedy", "locked_random", "H", "greedy_minus_random")
RATIOS = ("greedy_over_H", "random_over_H")
HEX = re.compile(r"[0-9a-f]{64}")
LEAF = re.compile(r"w/[A-Za-z0-9_.-]+\.npz")


class Hold(ValueError):
    pass


def need(ok, code):
    if not ok:
        raise Hold(code)


def pin(value):
    return (type(value) is str and HEX.fullmatch(value) is not None
            and value != "0" * 64)


def ref(value):
    return type(value) is str and 0 < len(value.strip()) <= 512


def shape(value, *keys):
    need(type(value) is dict and set(value) == set(keys), "authority-shape")


def unique(items):
    result = dict(items)
    need(len(result) == len(items), "authority-duplicate-key")
    return result


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def digest(raw):
    return sha256(raw).hexdigest()


def config_plan(raw):
    need(digest(raw) == CONFIG_SHA, "issued-config-sha")
    return json.loads(raw, object_pairs_hook=unique)


def decode_authority(raw, expected, cfg):
    need(pin(expected) and digest(raw) == expected, "authority-sha")
    auth = json.loads(raw, object_pairs_hook=unique)
    shape(auth, "attempt", "purpose", "release_ref", "owner_score_sha256",
          "owner_forecast_sha256", "control_roots", "scores", "forecasts")
    need((auth["attempt"], auth["purpose"], auth["owner_score_sha256"],
          auth["owner_forecast_sha256"]) == (ATTEMPT, PURPOSE, OWNER_SCORE, OWNER_FORECAST)
         and ref(auth["release_ref"]), "authority-scope")
    shape(auth["control_roots"], *ROOTS)
    shape(auth["scores"], *SEEDS)
    shape(auth["forecasts"], *SEEDS)
    for item in auth["control_roots"].values():
        shape(item, "sha256", "evidence_ref")
        need(pin(item["sha256"]) and ref(item["evidence_ref"]), "control-root-evidence")
    for seed in SEEDS:
        score, forecast = auth["scores"][seed], auth["forecasts"][seed]
        shape(score, "evidence_ref", "writer_manifest_sha256", "same_original_writer",
              "columns", "no_truth_payload", "physical_read_prohibited")
        need(ref(score["evidence_ref"]) and score["writer_manifest_sha256"] == WRITER_MANIFEST
             and score["same_original_writer"] is True and type(score["columns"]) is list
             and len(score["columns"]) == len(COLUMNS)
             and all(type(name) is str for name in score["columns"])
             and set(score["columns"]) == set(COLUMNS)
             and score["no_truth_payload"] is True
             and score["physical_read_prohibited"] is False, "score-custody-evidence")
        shape(forecast, "evidence_ref", "header_sha256", "index_sha256", "label_free")
        ledger = cfg["ledgers"][seed]
        need(ref(forecast["evidence_ref"]) and forecast["label_free"] is True
             and forecast["header_sha256"] == ledger["header_sha256"]
             and forecast["index_sha256"] == ledger["index_sha256"], "forecast-custody-evidence")
    return auth


def lookups(a24, controls, cfg, auth):
    """Use the released evidence and the verified request chain of the pinned reader."""
    fixed = {
        ("cache-index", cfg["cache"]["dir"] + "/WINDOWS.jsonl", None): cfg["cache"]["index_sha256"],
        ("folds", cfg["folds"][0], None): cfg["folds"][1],
    }
    for seed in SEEDS:
        ledger = cfg["ledgers"][seed]
        for role, leaf in (("ledger-index", "INDEX"), ("ledger-header", "HEADER")):
            fixed[(role, ledger["dir"] + "/" + leaf + ".json", seed)] = ledger[leaf.lower() + "_sha256"]

    def control_and_score(req):
        if req.key is not None:
            return None
        role = req.role
        if role in ROOTS:
            if req.path == ROOTS[role] and req.seed is None and req.pin is None:
                return a24.VerifiedGrant(PURPOSE, controls.WHOLE_CONTROL,
                                         replace(req, pin=auth["control_roots"][role]["sha256"]))
            return None
        expected = fixed.get((role, req.path, req.seed))
        if expected is not None and req.pin == expected:
            return a24.VerifiedGrant(PURPOSE, controls.WHOLE_CONTROL, req)
        if role in PRODUCTS and req.seed in SEEDS and pin(req.pin):
            leaf = PRODUCTS[role].format(seed=req.seed)
            if req.path == f"{RUN}/seed/{req.seed}/{leaf}":
                access = a24.WHOLE_ERROR if role == "mixed-error-store" else controls.WHOLE_CONTROL
                return a24.VerifiedGrant(PURPOSE, access, req)
        return None

    def score_custody(req):
        if (req.role != "mixed-error-store" or not pin(req.pin) or req.key is not None
                or req.seed not in SEEDS or SCORE_PATHS.get(req.path) != req.seed):
            return None
        item = auth["scores"][req.seed]
        return a24.ScoreCustody(req, item["evidence_ref"], tuple(item["columns"]),
                                item["no_truth_payload"], item["physical_read_prohibited"])

    def forecast_grant(req):
        if (req.role != "label-free-forward" or req.seed not in SEEDS
                or type(req.key) is not str or not req.key or not pin(req.pin)):
            return None
        prefix = cfg["ledgers"][req.seed]["dir"] + "/"
        if not req.path.startswith(prefix):
            return None
        leaf = req.path[len(prefix):]
        if (not LEAF.fullmatch(leaf) or ".." in leaf
                or re.match(r"(?i)^(store_|reduced|truth|labels?|scores?)", PurePosixPath(leaf).name)):
            return None
        # The accepted 29Q caller constructs this request from the authenticated INDEX
        # only after matching the exact eligible window, physical menu and seed.
        return a24.VerifiedGrant(PURPOSE, a24.WHOLE_FORWARD, req)

    return control_and_score, score_custody, forecast_grant


def write_new(path, record):
    raw = (json.dumps(record, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0), 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    need(path.read_bytes() == raw, "protected-write-readback")
    return digest(raw)


def aggregate_projection(result):
    def scalar(value):
        return value is None or (type(value) is float and isfinite(value))

    need(type(result) is dict and set(result) == {"n", *STATS, *RATIOS}
         and type(result["n"]) is int and result["n"] >= 0, "aggregate-fields")
    for name in STATS:
        row = result[name]
        need(type(row) is dict and set(row) == {"point", "A95", "invalid_draws"}
             and scalar(row["point"]) and type(row["invalid_draws"]) is int
             and row["invalid_draws"] >= 0, "aggregate-stat")
        band = row["A95"]
        need(band is None or (type(band) is tuple and len(band) == 2
             and all(type(x) is float and isfinite(x) for x in band)), "aggregate-band")
    need(all(scalar(result[name]) for name in RATIOS), "aggregate-ratio")
    return result


def work(out, auth_sha, issued, cfg, auth, a24, controls, joint, original):
    """Run the Q7 composition with administrative metering on its original opener."""
    started, stable = [], []

    def read(path):
        seed = SCORE_PATHS.get(path)
        if seed is not None:
            write_new(out / f"score_{seed}_entered.json", {"seed": seed, "time": now()})
            started.append(seed)
        raw = original.read_regular(path)
        if seed is not None:
            write_new(out / f"score_{seed}_stable.json", {"seed": seed, "time": now()})
            stable.append(seed)
        return raw

    result_sha = None
    reason = None
    status, stage = "held", "authority-or-source"
    try:
        custody = a24.bind_custody(*lookups(a24, controls, cfg, auth))
        authorize, checked_read = joint.bind_joint(custody, read)
        result = original.run_original(issued, authorize, read=checked_read)
        need(tuple(started) == tuple(stable) == SEEDS, "original-score-read-count")
        stage = "aggregate"
        result_sha = write_new(out / "summary.json", aggregate_projection(result))
        status, stage = "done", "complete"
    except BaseException as failure:
        # Ordinary failure tags contain no input paths, keys or array values.
        message = str(failure)
        known = ("member-admission-", "member-pin-", "member-bytes-", "score-archive-")
        if type(failure) is Hold or (message.startswith(known)
                                    and re.fullmatch(r"[a-z0-9-]{1,70}", message)):
            reason = message
        else:
            reason = "worker-stopped"
        if started and stage == "authority-or-source":
            stage = "after-score-read-entry"
    write_new(out / "receipt.json", {
        "attempt": ATTEMPT, "authority_sha256": auth_sha, "exit": 0 if status == "done" else 1,
        "finished": now(), "pid": os.getpid(), "read_entered": started, "read_stable": stable,
        "reason": reason, "stage": stage, "status": status, "summary_sha256": result_sha,
    })
    return 0 if status == "done" else 1


def verified_input(path, path_root, wanted=None):
    need(path.resolve(strict=True) == path and path.is_relative_to(path_root), "staged-path")
    state = path.stat()
    need(stat.S_ISREG(state.st_mode) and state.st_uid == os.geteuid()
         and not state.st_mode & 0o022, "staged-file-protection")
    raw = path.read_bytes()
    need(wanted is None or digest(raw) == wanted, "staged-file-sha")
    return raw


def stage(auth_sha):
    need(ROOT.resolve(strict=True) == ROOT and Path(__file__).resolve().parent == ROOT, "release-root")
    mode = ROOT.stat()
    need(mode.st_uid == os.geteuid() and stat.S_IMODE(mode.st_mode) == 0o700, "release-protection")
    issued = verified_input(ROOT / "config.json", ROOT, CONFIG_SHA)
    cfg = config_plan(issued)
    auth_path = ROOT / "authority.json"
    auth_raw = verified_input(auth_path, ROOT, auth_sha)
    need(stat.S_IMODE(auth_path.stat().st_mode) == 0o600, "authority-protection")
    auth = decode_authority(auth_raw, auth_sha, cfg)
    path = ROOT / "ab_a24_selective_30d.py"
    raw = verified_input(path, ROOT, LOADER_SHA)
    spec = spec_from_file_location("ab_a24_selective_30d", path)
    loader = module_from_spec(spec)
    exec(compile(raw, str(path), "exec", dont_inherit=True), loader.__dict__)
    software = ROOT / "software"
    need(software.resolve(strict=True) == software, "software-root")
    a24 = loader.load_adapter(software)
    controls = sys.modules["authorize_ab_a24"]
    joint = sys.modules["run_a24_joint_q5"]
    original = sys.modules["run_ab_a24_29q"]
    return issued, cfg, auth, a24, controls, joint, original


def main(auth_sha):
    need(pin(auth_sha), "authority-sha")
    args = stage(auth_sha)
    os.umask(0o077)
    out = ROOT / ATTEMPT
    out.mkdir(mode=0o700)
    write_new(out / "claim.json", {
        "attempt": ATTEMPT, "authority_sha256": auth_sha, "claimed": now(),
    })
    signal.signal(signal.SIGHUP, signal.SIG_IGN)
    try:
        pid = os.fork()
    except OSError:
        write_new(out / "receipt.json", {"attempt": ATTEMPT, "status": "held", "stage": "fork", "exit": 1})
        raise
    if pid:
        print(f"{ATTEMPT} ACCEPTED", flush=True)
        return 0
    code = 1
    try:
        os.setsid()
        with open(os.devnull, "r+b", buffering=0) as null:
            for fd in (0, 1, 2):
                os.dup2(null.fileno(), fd)
        code = work(out, auth_sha, *args)
    except BaseException:
        try:
            write_new(out / "receipt.json", {
                "attempt": ATTEMPT, "exit": 1, "stage": "worker-boundary", "status": "held",
            })
        except BaseException:
            # Exclusive claim and read markers survive an unavailable receipt.
            pass
    os._exit(code)


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise Hold("arguments")
        rc = main(sys.argv[1])
    except BaseException:
        print(f"{ATTEMPT} HELD", flush=True)
        rc = 1
    raise SystemExit(rc)
