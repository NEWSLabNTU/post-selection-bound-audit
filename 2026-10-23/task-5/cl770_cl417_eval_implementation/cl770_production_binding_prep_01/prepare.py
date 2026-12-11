"""Stage the reviewed source closure for local production-binding preparation."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[1]
PREV = ROOT.parent / "cl770_real_entry_integration_01"
G = "cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_real_entry01/"
D = "cl857_cl417_handoff_session_2/gate_cl844/release_integration_01/"
DISPATCH = "0f5c6e00533ab335f98e24e7b898e3532a145f993890ce36659c1f8e86ad3204"
EXTRA = {
    "cl135_seed2_formal_labelfree/cl135_steps.py": "cbba03e2d04d1de7e47c5aefbc9be33464fe66026282764088a8016c63c5b1c3",
    "cl143_t3_supplement/cl143_t3.py": "ed438257bdbadf01a1c926c0e1e4b6041cffa6b7026c3129db0205782025bb85",
}
DOCS = (
    (T5 / (G + "SUPPLEMENT_CL770_PRODUCTION_BINDING_PREP_01.md"), DISPATCH, ""),
    (T5 / (G + "GATE_CL770_TARGET_CPU_01.md"), "292a38592fa3268f890f72173b9b380e333dfc20661ce7718e5ad4ad263665d7", "_3"),
    (T5 / (D + "DISPATCH_CL770_REAL_ENTRY_INTEGRATION_01.md"), "415ac051131f7f416656b47648951b18a6e5ea151d4f1cfde6fddee674219c2a", ""),
    (PREV / "REPORT_CL770_REAL_ENTRY_INTEGRATION_01.md", "ff109f722cdea83e8f98ef672e5d6bc899eda474382a526561f9c4554fd20c48", "_2"),
    (PREV / "DESIGN_CL417_EVAL_REAL_ENTRY_DRAFT.md", "6f37a1b055742ef61666e2483ff3719d156919e4af00fb44ffba4e862cd0fad5", "_2"),
    (PREV / "WALK_CL417_EVAL_REAL_ENTRY_DRAFT.md", "84d564b91ba800a155157e1668a2e1f066bfe5169d0c94ff21bfc0afeaec84c5", "_2"),
    (PREV / "EVIDENCE_CL417_EVAL_REAL_ENTRY_DRAFT.md", "33d25ebc5d5696b4199e60460aba84b26f24df361c9dbd16d1057fe70183c870", "_2"),
)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def bound(path, expected):
    data = path.read_bytes()
    actual = sha(data)
    print(f"{path.relative_to(T5)} observed={actual} expected={expected}", flush=True)
    if actual != expected:
        raise ValueError(f"source digest differs: {path}")
    return data


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(data)


def main():
    proofs = {}
    for path, expected, suffix in DOCS:
        bound(path, expected)
        receipt = path.with_name("CLAIMS_" + path.stem + suffix + ".txt")
        raw = receipt.read_bytes()
        lines = raw.decode("utf-8").splitlines()
        print(f"{receipt.relative_to(T5)} observed={lines[-1]} expected=RESULT: PASS; digest requirement={expected}")
        if lines[-1] != "RESULT: PASS" or "draft sha256 after fill: " + expected not in lines:
            raise ValueError(f"receipt differs: {receipt}")
        proofs[path.relative_to(T5).as_posix()] = {"sha256": expected, "receipt": receipt.relative_to(T5).as_posix(),
                                                 "receipt_sha256": sha(raw)}
    frozen = bound(T5 / "cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md",
                   "bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e").decode("utf-8").splitlines()
    workflow = (PREV / "amendment01/workflow.py").read_text(encoding="utf-8").splitlines()
    for text, wanted in ((workflow[253], "fixtures/model_forward.py"), (frozen[251], "不自动阻塞打分或改模型")):
        print(f"line witness observed_contains={wanted in text} expected=True")
        if wanted not in text:
            raise ValueError(f"governing line differs: {wanted}")
    lock = json.loads(bound(PREV / "IMPLEMENTATION_LOCK_REAL_ENTRY_01.json",
                            "08f06bd47bb35f20b73e23262e628f85c72bd30cdf6c80860d732eb4d26764cc"))
    copies = {}
    paths = {name: (PREV / name, expected) for name, expected in lock["target_payload_files"].items()
             if name.startswith(("amendment01/", "upstream/")) or name == "records/input_bindings.json"}
    paths.update({"upstream/" + name: (T5 / name, expected) for name, expected in EXTRA.items()})
    for name, (path, expected) in sorted(paths.items()):
        data = bound(path, expected)
        write(ROOT / name, data)
        copies[name] = {"path": path.relative_to(T5).as_posix(), "sha256": expected}
    write(ROOT / "records/baseline.json", (json.dumps({"documents": proofs, "copies": copies}, sort_keys=True, indent=2) + "\n").encode())
    print(f"STEP0_PASS documents={len(proofs)} copies={len(copies)} expected=7,59")


if __name__ == "__main__":
    main()
