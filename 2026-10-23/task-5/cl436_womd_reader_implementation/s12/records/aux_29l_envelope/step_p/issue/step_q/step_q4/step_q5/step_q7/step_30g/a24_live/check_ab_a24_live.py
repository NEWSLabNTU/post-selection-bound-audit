"""Local tests of the release, callback and protected-output additions."""

from copy import deepcopy
from dataclasses import dataclass, replace
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace


def check(label, value, expected):
    print(f"{label} expected={expected!r} observed={value!r}", flush=True)
    if value != expected:
        raise AssertionError(label)


@dataclass(frozen=True)
class Member:
    role: str
    path: str
    pin: str = None
    seed: str = None
    key: str = None


@dataclass(frozen=True)
class Grant:
    purpose: str
    access: str
    member: Member


@dataclass(frozen=True)
class Custody:
    member: Member
    evidence_ref: str
    columns: tuple
    no_truth_payload: bool
    physical_read_prohibited: bool


def pin(text):
    return sha256(text.encode()).hexdigest()


def reject(label, action, expected):
    try:
        action()
    except ValueError as error:
        check(label, str(error), expected)
    else:
        raise AssertionError(label)


def main():
    path = Path(__file__).with_name("run_ab_a24_live.py")
    spec = spec_from_file_location("ab_live_test_subject", path)
    app = module_from_spec(spec)
    spec.loader.exec_module(app)
    cfg = {
        "cache": {"dir": "/fixture/cache", "index_sha256": pin("fixture-cache")},
        "folds": ["/fixture/folds", pin("fixture-folds")],
        "ledgers": {s: {"dir": "/fixture/" + s, "header_sha256": pin("head" + s),
                        "index_sha256": pin("index" + s)} for s in app.SEEDS},
    }
    authority = {
        "attempt": app.ATTEMPT, "purpose": app.PURPOSE, "release_ref": "synthetic-only",
        "owner_score_sha256": app.OWNER_SCORE, "owner_forecast_sha256": app.OWNER_FORECAST,
        "control_roots": {r: {"sha256": pin(r), "evidence_ref": "fixture-root"} for r in app.ROOTS},
        "scores": {s: {"evidence_ref": "fixture-score", "writer_manifest_sha256": app.WRITER_MANIFEST,
                       "same_original_writer": True, "columns": list(app.COLUMNS),
                       "no_truth_payload": True, "physical_read_prohibited": False} for s in app.SEEDS},
        "forecasts": {s: {"evidence_ref": "fixture-forecast", "label_free": True,
                          **{k: v for k, v in cfg["ledgers"][s].items() if k.endswith("sha256")}}
                      for s in app.SEEDS},
    }

    def decode(value, expected=None):
        raw = json.dumps(value).encode()
        return app.decode_authority(raw, app.digest(raw) if expected is None else expected, cfg)

    decoded = decode(authority)
    check("complete fabricated release", decoded == authority, True)
    reject("wrong released digest", lambda: decode(authority, pin("other")), "authority-sha")
    bad = deepcopy(authority)
    bad["scores"][app.SEEDS[2]]["physical_read_prohibited"] = True
    reject("one score physically prohibited", lambda: decode(bad), "score-custody-evidence")
    bad = deepcopy(authority)
    bad["forecasts"][app.SEEDS[0]]["index_sha256"] = pin("other-index")
    reject("forecast index mismatch", lambda: decode(bad), "forecast-custody-evidence")

    a24 = SimpleNamespace(VerifiedGrant=Grant, ScoreCustody=Custody,
                          WHOLE_ERROR="score", WHOLE_FORWARD="forecast",
                          bind_custody=lambda *args: args)
    controls = SimpleNamespace(WHOLE_CONTROL="control")
    grant, custody, forecast = app.lookups(a24, controls, cfg, decoded)
    root = Member("original-status", app.ROOTS["original-status"])
    check("status uses external pin", grant(root).member.pin, pin("original-status"))
    check("wrong status path", grant(replace(root, path=root.path + ".extra")), None)
    seed = app.SEEDS[0]
    score = Member("mixed-error-store", f"{app.RUN}/seed/{seed}/store_{seed}.npz", pin("score"), seed)
    check("score custody bound to exact member", custody(score).member, score)
    check("score scope from owner release", grant(score).access, "score")
    check("fourth score refused", grant(replace(score, seed="20261009")), None)
    check("missing exact score pin refused", custody(replace(score, pin=None)), None)
    prediction = Member("label-free-forward", f"/fixture/{seed}/w/leaf.npz", pin("forecast"), seed, "case")
    check("eligible INDEX request preserves pin", forecast(prediction).member, prediction)
    check("unrelated prediction path", forecast(replace(prediction, path=prediction.path.replace("/w/", "/z/"))), None)

    def existing_joint(custody_lookup, read):
        return custody_lookup, read

    packet = {"n": 1, **{k: {"point": 2.0, "A95": (1.0, 3.0), "invalid_draws": 0}
                         for k in app.STATS}, **{k: 0.5 for k in app.RATIOS}}
    joint = SimpleNamespace(bind_joint=existing_joint)

    def read_regular(path):
        return path.encode()

    def completed(_issued, _authorize, *, read):
        for path in app.SCORE_PATHS:
            read(path)
        return packet

    def stopped(_issued, _authorize, *, read):
        read(next(iter(app.SCORE_PATHS)))
        raise ValueError("score-archive-inventory")

    def exercise(root, run):
        orig = SimpleNamespace(read_regular=read_regular, run_original=run)
        code = app.work(root, pin("packet"), b"fixture", cfg, decoded, a24, controls, joint, orig)
        return code, json.loads((root / "receipt.json").read_bytes())

    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        success = root / "success"
        success.mkdir()
        code, receipt = exercise(success, completed)
        check("aggregate completion", (code, receipt["status"], receipt["read_stable"]),
              (0, "done", list(app.SEEDS)))
        check("domain summary has exact field set",
              set(json.loads((success / "summary.json").read_bytes())), set(packet))
        check("domain summary readback digest",
              app.digest((success / "summary.json").read_bytes()), receipt["summary_sha256"])
        hold = root / "hold"
        hold.mkdir()
        code, receipt = exercise(hold, stopped)
        check("first stop preserves partial read", (code, receipt["reason"], receipt["read_entered"]),
              (1, "score-archive-inventory", [seed]))
        check("first stop publishes no aggregate", (hold / "summary.json").exists(), False)
        try:
            app.write_new(success / "summary.json", packet)
        except FileExistsError:
            check("existing output refused", True, True)
        else:
            check("existing output refused", False, True)
    print("RESULT: PASS", flush=True)


if __name__ == "__main__":
    main()
