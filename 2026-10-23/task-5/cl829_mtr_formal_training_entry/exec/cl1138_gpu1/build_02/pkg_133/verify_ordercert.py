"""CL1132 properties Q-1 to Q-5 on a finished certificate twin of an order-comparison ledger, from the stored files alone.
verify_order.py (CL1124, numpy and json, nothing of the production code) checks every window again with one row per batch; here the twin is
also compared with the formal order ledger of the same seed.
Usage: python -I -B verify_ordercert.py INPUTS TWIN_DIR FORMAL_ORDER_DIR SEED MAIN_CERT_HEADER FORMAL_SHARD_FIELDS.json VERIFY_ORDER.py
  Q-1  per window: keys (slot, original object) and the digest of the fed input row equal those of the formal order ledger, row by row
  Q-2  every batch of every window has size 1
  Q-3  checkpoint, model sources, entry, editor, adapter, input list, window order and frame equal the HEADER of the main certificate
  Q-4  shard fields, dtypes and shapes as in the main shards
  Q-5  the twin names the formal order ledger by the digests of its LEDGER, READBACK and ORDER_VERIFIED, was started after that receipt was
       written, and has a READBACK of its own
Writes SHA256SUMS.txt and ORDERCERT_VERIFIED.json into TWIN_DIR. Exit 0 pass, 3 refused or failed.
"""
import importlib.util
import io
import json
import sys
from pathlib import Path


def load(path):
    spec = importlib.util.spec_from_file_location("verify_order", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def verify_twin(V, inputs, twin, formal, seed, cert_header, fields, input_sha=None):
    run = json.loads((twin / "RUN_IDENTITY.json").read_text())
    named = run.get("certificate_of")
    if not named or not (formal / "ORDER_VERIFIED.json").is_file() or not (formal / "READBACK.json").is_file():
        raise V.Bad("Q-5: the formal order ledger has no receipt, or the twin names none")
    receipt = json.loads((formal / "ORDER_VERIFIED.json").read_text())
    now = {"order_verified_sha256": V.sha_file(formal / "ORDER_VERIFIED.json"), "verified_utc": receipt["verified_utc"], "LEDGER.jsonl": V.sha_file(formal / "LEDGER.jsonl"),
           "READBACK.json": V.sha_file(formal / "READBACK.json")}
    if named != now:
        raise V.Bad("Q-5: the formal order ledger is another one than the twin was started on")
    if run["started_utc"][:19] < receipt["verified_utc"][:19]:
        raise V.Bad("Q-5: the twin started before the formal order ledger was verified")
    if not (twin / "READBACK.json").is_file():
        raise V.Bad("Q-5: the twin has no readback receipt")
    rows = {x["window_id"]: x for x in (json.loads(y) for y in (formal / "LEDGER.jsonl").read_text().splitlines())}

    def same_rows(meta, a, side):
        x = rows.get(meta["window_id"])
        raw = (formal / x["file"]).read_bytes() if x else b""
        if not x or V.sha(raw) != x["sha256"]:
            raise V.Bad("Q-1: formal order shard of window %s" % meta["window_id"])
        with V.np.load(io.BytesIO(raw), allow_pickle=False) as q:
            slots, fside = q["o_slot"].tolist(), json.loads(bytes(q["side_json"]).decode("utf-8"))
        mine = list(zip(a["o_slot"].tolist(), side["order_object_ids"], side["tensor_sha256"]))
        theirs = list(zip(slots, fside["order_object_ids"], fside["tensor_sha256"]))
        if mine != theirs:
            raise V.Bad("Q-1: rows of window %s differ from the formal order ledger, %d missing, %d extra" % (meta["window_id"], len(set(theirs) - set(mine)), len(set(mine) - set(theirs))))

    try:
        kw = {"input_sha": input_sha} if input_sha else {}
        return V.verify(inputs, twin, seed, cert_header, fields, size=1, receipt="ORDERCERT_VERIFIED.json", more=same_rows, **kw)
    except V.Bad as exc:
        raise V.Bad({"O-1": "Q-1: ", "O-2": "Q-1: ", "O-3": "Q-2/Q-3: ", "O-4": "Q-1: ", "O-5": "Q-4: "}.get(str(exc)[:3], "") + str(exc))


def main():
    inputs, twin, formal, seed, cert_header, fields, order_tool = (Path(x) for x in sys.argv[1:8])
    V = load(order_tool)
    try:
        out = verify_twin(V, inputs, twin, formal, str(seed), cert_header, fields)
    except (V.Bad, KeyError, OSError, ValueError) as exc:
        print("ORDERCERT_VERIFY_FAILED", type(exc).__name__, exc, flush=True)
        return 3
    print("ORDERCERT_VERIFIED", json.dumps(out, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
