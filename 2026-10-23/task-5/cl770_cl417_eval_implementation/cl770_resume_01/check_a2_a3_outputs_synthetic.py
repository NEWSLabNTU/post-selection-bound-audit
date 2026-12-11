"""Drive the already-deployed A2/A3 verifier on disposable, fabricated output."""
from contextlib import redirect_stdout
import hashlib
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
REQUEST = HERE / "launch_241_a2_a3_once.sh"
MODEL_SHA = "1" * 64
MODEL = {"checkpoint_sha256": MODEL_SHA, "epoch_completed": 100, "device": "cuda:0",
         "matmul_precision": "highest", "deterministic": True}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value), encoding="utf-8")


def write_jsonl(path, values):
    path.write_text("".join(json.dumps(value) + "\n" for value in values), encoding="utf-8")


def expect_reject(callback, outcome):
    try:
        callback()
    except ValueError as error:
        if str(error) != outcome:
            raise
        print(f"EXPECTED_REJECTION {outcome}")
    else:
        raise AssertionError(f"missing rejection: {outcome}")


def ledger_fixture(root, formal, verify):
    ledger = root / "ledger"
    shards = ledger / "w"
    shards.mkdir(parents=True)
    header = {"version": 1, "tools_sha256": "2" * 64, "cache_header_sha256": "3" * 64,
              "split": "synthetic", "store": "full", "batch_size": 128, "model": MODEL}
    write_json(formal / "ledger/HEADER.json", header)
    write_json(ledger / "HEADER.json", header)
    count = 2915
    quotient, remainder = divmod(1688922, count)
    rows, cache = [], []
    for ordinal in range(count):
        window = f"fictional-{ordinal}"
        relative = f"w/{ordinal}.npz"
        payload = window.encode()
        (ledger / relative).write_bytes(payload)
        cache_sha = sha(b"cache-" + payload)
        rows.append({"window_id": window, "n_actions": quotient + (ordinal < remainder), "file": relative,
                     "sha256": sha(payload), "cache_npz_sha256": cache_sha})
        cache.append({"window_id": window, "npz_sha256": cache_sha, "status": "cached"})
    write_jsonl(ledger / "LEDGER.jsonl", rows)
    write_jsonl(formal / "cache_v2/WINDOWS.jsonl", cache)
    verify(root, formal, MODEL_SHA)
    (ledger / rows[-1]["file"]).write_bytes(b"altered synthetic bytes")
    expect_reject(lambda: verify(root, formal, MODEL_SHA), "ledger shard mismatch")


def checks_fixture(root, formal, verify):
    windows = [f"fictional-{i}" for i in range(100)]
    (formal / "code/THROUGHPUT_7bT_WINDOWS.txt").write_text("\n".join(windows) + "\n", encoding="utf-8")
    write_json(root / "T124.json", {"windows": 100, "T1_t1_fields_all_true": True, "actions": 300})
    pair = {"max_xy_m": 0.0, "max_prob": 0.0, "top1_same": True}
    report = {"windows": windows, "model": MODEL, "T5": {w: pair.copy() for w in windows},
              "T3": {w: {} for w in windows}, "permutation": {w: {"applicable": False} for w in windows},
              "batch_flip": {w: {name: pair for name in ("first", "last", "middle_reversed")} for w in windows}}
    write_json(root / "invariants.json", report)
    supplement = {"model": MODEL, "groups": {name: {"control_R0_vs_R0prime_bitwise": True} for name in ("A", "B")}}
    write_json(root / "T3_supp_summary.json", supplement)
    verify(root, formal, MODEL_SHA)
    report["T5"][windows[0]]["max_xy_m"] = 1.001e-5
    write_json(root / "invariants.json", report)
    expect_reject(lambda: verify(root, formal, MODEL_SHA), "T5 tolerance")
    report["T5"][windows[0]]["max_xy_m"] = 0.0
    write_json(root / "invariants.json", report)
    supplement["groups"]["B"]["control_R0_vs_R0prime_bitwise"] = False
    write_json(root / "T3_supp_summary.json", supplement)
    expect_reject(lambda: verify(root, formal, MODEL_SHA), "T3 supplemental repeat differs: unattributable")


def main():
    raw = REQUEST.read_bytes()
    source = raw.decode().split("<<'VERIFY'\n", 1)[1].split("\nstage, directory", 1)[0]
    scope = {}
    exec(compile(source, str(REQUEST), "exec"), scope)
    print(f"REQUEST_SHA256 {sha(raw)}")
    captured = io.StringIO()
    with TemporaryDirectory(prefix="cl770_a_fixture_", dir=HERE) as temp, redirect_stdout(captured):
        root = Path(temp).resolve()
        if root.parent != HERE:
            raise ValueError("unexpected fixture root")
        formal = root / "baseline"
        for rel in ("ledger", "cache_v2", "code"):
            (formal / rel).mkdir(parents=True)
        ledger_fixture(root, formal, scope["ledger"])
        checks_fixture(root, formal, scope["checks"])
    print(captured.getvalue(), end="")
    print("A2_A3_OUTPUTS_SYNTHETIC_PASS")


if __name__ == "__main__":
    main()
