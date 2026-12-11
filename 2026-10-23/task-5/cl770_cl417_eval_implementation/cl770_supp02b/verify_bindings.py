"""Verify the exact CL770 supplement and its local, code-only premises."""

from datetime import datetime, timedelta, timezone
import hashlib
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[1]
LINE = T5 / "cl770_cl417_eval_implementation"
STEM = "SUPPLEMENT_02b_CL770_SYNTHETIC_METRICS_VS_CL173"
BRIEF = LINE / f"{STEM}.md"
CLAIMS = LINE / f"CLAIMS_{STEM}.txt"
DESIGN = T5 / "cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md"
METRICS = LINE / "cl770_resume_01/b_eval/metrics.py"
CL173 = T5 / "cl173_label_converter/code/cl173"
CONVERT = CL173 / "convert.py"
COMMON = CL173 / "common.py"
OLD_CHECK = LINE / "cl770_resume_01/b_eval/check_local_b_contracts.py"
TAIPEI = timezone(timedelta(hours=8))
PINS = {
    BRIEF: "af33576293e254509ad01ca701f48161cd1cd8b0a71422462c99c5a4aa104aa5",
    CLAIMS: "4fb152183ff00c8e56bead9d763a64bf738e7dd3a6b5e2bf6945c35b2c82345b",
    T5 / "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md":
        "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd",
    LINE / "cl770_resume_01/REPORT_CL770_B_AND_C.md":
        "977df852221160084cca8e11681a8d333837da04ac6c4116d929388470aa5180",
    METRICS: "98ee4f8f029aa2a451be0ddc4fece1442c09d9c23b49883dd0bc4f4c655562e4",
    CONVERT: "42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233",
    COMMON: "429a7af0e7da0a8430cf51a9e392b1d2b1341923e165e4fc03bc042372a11c50",
    CL173 / "__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    T5 / "cl173_label_converter/code/tests/test_cl173.py":
        "8dbd4d99d0d936c0a326cd1ca06e8744f0ad189c60ca4d84811a2498337ea80d",
    DESIGN: "bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e",
    OLD_CHECK: "8905fc3af11df6942b7ccea1651cc75905eb48d48cbaf5787747367988a38f1d",
    LINE / "SUPPLEMENT_02_CL770_SYNTHETIC_METRICS_VS_CL173.md":
        "c6c8bbd68af9b0510f05ae550d2d1db569c8b8fbbaddcb5a71bde5ab90051dc1",
    LINE / "RULING_CL770_GATE_FOLLOWUP_20261130.md":
        "38584c6955df4124c34496c9188cddbf73e5a3aa67893cd6762ed478ac0bcaab",
    LINE / "RULING_CL770_GATE_FOLLOWUP_20261130_ADDENDUM_01.md":
        "7a8964b80fd7a509d5af20e8fd60205e2c3bdd79093878b4de43f7ef8dcbc903",
}
LINE_CHECKS = (
    (COMMON, 10, "SYSTEMS = (20261006, 20261007, 20261008)"),
    (DESIGN, 253, "H 与合法替换最大值、删除最大值与原表按 1e−9 容差分别核"),
    (OLD_CHECK, 25, "actions = [dict(a_type=0, J_top1_mm=12.0, D_mm=0.0)]"),
    (CONVERT, 248, "if kind == 'synthetic' and split != 'synthetic':"),
    (DESIGN, 45, "H 是全部合法替换含弃权的最大改善"),
    (DESIGN, 50, "Hdel 只在 N_w > K 的窗口对 S0 的 14 个槽位取合法删除最大收益与 0 的较大者"),
    (METRICS, 48, "== max(count - K, 0) and len(set(candidates)) == len(candidates)"),
)


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def sha(path):
    with path.open("rb") as stream:
        digest = hashlib.sha256()
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def pinned(path):
    require(path.resolve(strict=True) == path and path.is_file(), f"noncanonical bound file: {path}")
    actual = sha(path)
    require(actual == PINS[path], f"binding differs at {path}: observed {actual} expected {PINS[path]}")
    return actual


def check_inputs():
    for path in PINS:
        actual = pinned(path)
        print(f"SHA {path.relative_to(T5).as_posix()} observed={actual} expected={PINS[path]}", flush=True)
    receipt = CLAIMS.read_text(encoding="utf-8").splitlines()
    expected = f"draft sha256 after fill: {PINS[BRIEF]}"
    require(receipt[-1] == "RESULT: PASS" and receipt.count(expected) == 1, "dispatch receipt binding")
    print(f"RECEIPT observed={receipt[-1]} expected=RESULT: PASS", flush=True)
    for path, number, expected in LINE_CHECKS:
        line = path.read_text(encoding="utf-8").splitlines()[number - 1]
        marker = expected if expected in line else line
        print(f"LINE {path.relative_to(T5).as_posix()}:{number} observed={marker!r} expected={expected!r}", flush=True)
        require(expected in line, "registered source line differs")


if __name__ == "__main__":
    import numpy as np

    print(f"TAIPEI {datetime.now(TAIPEI).isoformat(timespec='seconds')}")
    print(f"ENV python={sys.executable} version={sys.version.split()[0]} numpy={np.__version__}")
    check_inputs()
    print("BINDINGS_PASS")
