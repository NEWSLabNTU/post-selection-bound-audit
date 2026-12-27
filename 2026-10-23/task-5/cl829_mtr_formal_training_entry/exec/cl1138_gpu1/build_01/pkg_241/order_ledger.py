"""CL1124 section A: the order-comparison ledger of one seed (WOMD registration v1.0 section 4 item 6; CL197 section 3 A; annex W);
CL1132 section A: its single-action certificate twin (the same rows, one row per model call), which starts only on a formal order ledger
that was read back and verified.

For every window and every occupied context slot o: take the object in slot o out, close the gap, put the same object into the last
occupied slot. The content is unchanged, only the order differs. One row per occupied context slot, the last one included (there the row
equals the native input), as the CL197 program did (seed_worker.py, order_inputs: one row for each of the n_occ slots). The target in slot 0
is never moved. The rows of a window are forwarded on their own in consecutive groups of 128 with the actual tail, no other rows.
Model build, inputs, adapter, shard fields and shard writing are those of the formal ledger; threads write the files (noise_share.Writer).
Usage (from the runtime directory; PYTHONPATH and process env as the driver sets them):
  runtime/bin/python -Bu order_ledger.py RUNTIME OUT_DIR SEED STOP_FILE LEDGER_DIR [certificate FORMAL_ORDER_DIR]
OUT_DIR gets HEADER.json, RUN_IDENTITY.json, w/*.npz, LEDGER.jsonl (rows as in the formal ledger) and READBACK.json (entry.readback, the
formal ledger's own). a_type is 3 in this ledger (HEADER action_types); o_slot is the slot the object came from, i_index -1; side_json
also has order_object_ids (the object moved in each row). Environment ORDER_HOST_CHECK names the passed bitwise check of this host (CL1133,
host_check.py); without it nothing is computed. Resumable. No labels, no scoring. Exit 0 done or stopped at a window
boundary, 3 refused, 5 a file could not be written or read (resumable).
"""
import io
import json
import os
import socket
import sys
import time
from pathlib import Path

import host_check
import noise_share as w

b, z, np = w.b, w.z, w.np
A_ORDER = 3
KIND = "."   # shards directly in OUT_DIR/w, as in the formal folder


def order_inputs(s0, nv):
    """CL197 order_inputs: the registered compact deletion of o, then the removed rows at the last occupied slot."""
    built = b.editor.build_actions(s0, None, [(b.A_DEL, o, -1) for o in range(1, nv)])
    for j, o in enumerate(range(1, nv)):
        for f in b.AGENT_FIELDS:
            built[f][j, nv - 1] = s0[f][o]
    return built


def check_row(s0, nv, row, o):
    """Before the forward pass: same objects (history, mask and positions together) in another order; o last; target in place."""
    whole = lambda src, s: b"".join(np.ascontiguousarray(src[f][s]).tobytes() for f in b.AGENT_FIELDS)
    if sorted(whole(row, s) for s in range(32)) != sorted(whole(s0, s) for s in range(32)):
        raise b.Refused("the set of objects of an order row differs from the native input")
    if whole(row, nv - 1) != whole(s0, o) or whole(row, 0) != whole(s0, 0):
        raise b.Refused("the moved object is not in the last occupied slot, or the target changed")


def order_window(adapter, meta, arrays, size):
    """The formal ledger's run_window with the order rows in place of its action list."""
    s0, nv = {f: arrays["s0_" + f] for f in b.AGENT_FIELDS}, b.editor.n_valid(meta["slot_ids"])
    slots, ids = list(range(1, nv)), meta["slot_ids"]
    predictions, sizes, tensors = [], [], []
    post = [ids[:o] + ids[o + 1:nv] + [ids[o]] + ids[nv:] for o in slots]
    if slots:
        built = order_inputs(s0, nv)
        for j, o in enumerate(slots):
            check_row(s0, nv, {f: built[f][j] for f in b.AGENT_FIELDS}, o)
            tensors.append(b.editor.tensor_digest(built, j))
        for lo in range(0, len(slots), size):
            part = {f: built[f][lo:lo + size] for f in b.AGENT_FIELDS}
            predictions.append(adapter.forward(part, arrays, meta))
            sizes.append(len(part["obj_trajs"]))
        out = {k: np.concatenate([p[k] for p in predictions]) for k in ("traj", "probs", "kept_ids", "kept_traj", "top1")}
    else:   # no context object: an empty shard, so that every window of the formal ledger has one
        out = {"traj": np.zeros((0, 64, 30, 2), np.float32), "probs": np.zeros((0, 64), np.float32), "kept_ids": np.zeros((0, 6), np.int64),
               "kept_traj": np.zeros((0, 6, 30, 2), np.float32), "top1": np.zeros(0, np.int16)}
    n = len(slots)
    out.update(a_type=np.full(n, A_ORDER, dtype=np.int8), o_slot=np.asarray(slots, dtype=np.int16), i_index=np.full(n, -1, dtype=np.int32))
    side = dict(meta, n_actions=n, post_ids=post, post_ids_sha256=[b.sha256_json(p) for p in post], tensor_sha256=tensors, batches=sizes,
                fixed_window_fields_sha256=b.sha256_json({f: b.sha256_json(arrays["w_" + f].tolist()) for f in b.entry.WINDOW_FIELDS}),
                order_object_ids=[ids[o] for o in slots])
    for f in ("center_objects_world", "map_center", "track_index_to_predict"):
        out["w_" + f] = arrays["w_" + f]
    return out, side


def load_items(inputs):
    if [b.sha256_file(str(inputs / "INPUT.json")), b.sha256_file(str(inputs / "SELECTION.json"))] != [z.INPUT_SHA, z.SELECTION_SHA]:
        raise b.Refused("input manifest or selection digest differs")
    manifest = json.loads((inputs / "INPUT.json").read_text())
    if len(manifest["windows"]) != 5858:
        raise b.Refused("window count")
    return manifest


def done_rows(out_dir, ledgers):
    p = ledgers / "LEDGER.jsonl"
    rows = [json.loads(x) for x in p.read_text().splitlines()] if p.is_file() else []
    for r in rows:
        if b.sha256_file(str(out_dir / r["file"])) != r["sha256"]:
            raise b.Refused("existing shard differs from its ledger line: %s" % r["file"])
    return {r["window_id"]: r for r in rows}


def formal_order(d, seed):
    """The formal order ledger a certificate twin belongs to: read back, verified, unchanged since."""
    if not (d / "READBACK.json").is_file() or not (d / "ORDER_VERIFIED.json").is_file():
        raise b.Refused("the formal order ledger was not read back and verified")
    v = json.loads((d / "ORDER_VERIFIED.json").read_text())
    if v["seed"] != seed or v["digests"]["LEDGER.jsonl"] != b.sha256_file(str(d / "LEDGER.jsonl")) or v["digests"]["READBACK.json"] != b.sha256_file(str(d / "READBACK.json")):
        raise b.Refused("the formal order ledger is another one than its receipt says")
    return {"order_verified_sha256": b.sha256_file(str(d / "ORDER_VERIFIED.json")), "verified_utc": v["verified_utc"], **{k: v["digests"][k] for k in ("LEDGER.jsonl", "READBACK.json")}}


def main():
    runtime, out_dir, seed, stop_file, ledgers = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4]), Path(sys.argv[5])
    if str(b.SEED) != "202610" + seed:
        raise b.Refused("seed module does not belong to seed " + seed)
    packing = sys.argv[6] if len(sys.argv) > 6 else "formal"
    size = {"formal": 128, "certificate": 1}[packing]
    twin_of = formal_order(Path(sys.argv[7]), b.SEED) if packing == "certificate" else None
    checked = host_check.require(os.environ.get("ORDER_HOST_CHECK"), runtime, b.SEED, packing, z)
    t0, inputs = time.monotonic(), runtime / "full_inputs"
    if json.loads((runtime / "FULL_INPUTS_VERIFIED_133.json").read_text())["verdict"] != "pass":
        raise b.Refused("full inputs were not verified")
    manifest = load_items(inputs)
    items = manifest["windows"]
    for p in (ledgers, out_dir / "w"):
        p.mkdir(parents=True, exist_ok=True)
    done = done_rows(out_dir, ledgers)
    adapter, ident, entry_code = z.build_real(runtime)
    m0, a0, _, _ = b.load_window(inputs, items[0])
    s4b = b.s4b_check(adapter, m0, a0)
    if s4b["verdict"] != "pass":
        raise b.Refused("existing S4b equivalence check did not pass")
    code = {p.name: b.sha256_file(str(p)) for p in (Path(__file__), Path(w.__file__), Path(z.__file__), Path(b.__file__), b.WORK / "entry.py", b.WORK / "editor.py", b.WORK / "mtr_adapter.py")}
    b.atomic_write_json(str(out_dir / ("RUN_IDENTITY.json" if not done else "RUN_IDENTITY_RESUME_%s.json" % time.strftime("%Y%m%dT%H%M%S"))),
                        {"model": ident, "launch_code": code, "input_sha256": z.INPUT_SHA, "selection_sha256": z.SELECTION_SHA, "training_entry": entry_code, "s4b": s4b, "certificate_of": twin_of, "host": socket.gethostname(), "host_check": checked,
                         "resumed_with_windows": len(done), "started_utc": b.utc()})
    b.atomic_write_json(str(out_dir / "HEADER.json"),
                        {"version": "mtr-query-ledger-1", "ledger": "order comparison", "packing": packing, "batch_size": size, "cache_header_sha256": z.INPUT_SHA, "model": ident,
                         "frame": b.entry.FRAME, "window_order": [i["meta"]["window_id"] for i in items], "code": code, "input_producer": manifest["producer"], "scientific_ledger": False,
                         "action_types": {str(A_ORDER): "object of occupied context slot o_slot taken out, the others closed up, the same object put into the last occupied slot"},
                         "definition": "CL197 section 3 A (seed_worker.py order_inputs); WOMD registration v1.0 section 4 item 6; annex W order comparison"})
    print("ORDER_START", json.dumps({"seed": b.SEED, "packing": packing, "windows": len(items), "already_done": len(done), "s4b": s4b["verdict"], "init_s": time.monotonic() - t0}), flush=True)
    writer, rows, reason, t1, count = w.Writer(ledgers), 0, "complete", time.monotonic(), 0
    for k, item in enumerate(items):
        if stop_file.exists():
            reason = "stop file present"
            break
        if item["meta"]["window_id"] in done:
            continue
        meta, arrays, digest, _ = b.load_window(inputs, item)
        out, side = order_window(adapter, meta, arrays, size)
        side.update(input_sha256=digest, seed=b.SEED, packing=packing, checkpoint_sha256=z.CKPT_SHA)
        buf = io.BytesIO()
        np.savez(buf, side_json=np.frombuffer(b.canonical_json(side).encode(), dtype=np.uint8), **out)
        writer.put(out_dir, [(KIND, buf.getvalue(), {"window_id": meta["window_id"], "file": "w/" + b.shard_key(meta["window_id"]) + ".npz", "n_actions": side["n_actions"]})])
        rows, count = rows + side["n_actions"], count + 1
        if count == 1 or count % 500 == 0:
            print("ORDER_PROGRESS", json.dumps({"ordinal": k, "windows": count, "rows": rows, "rows_per_s": rows / max(time.monotonic() - t1, 1e-9), "utc": b.utc()}), flush=True)
    writer.close()
    rows_all = done_rows(out_dir, ledgers)
    end = {"seed": b.SEED, "stop_reason": reason, "windows_this_process": count, "rows_this_process": rows, "windows_complete": len(rows_all), "loop_seconds": time.monotonic() - t1,
           "write_wait_s": writer.wait_s, "write_drain_s": writer.drain_s, "ended_utc": b.utc()}
    if reason == "complete":
        b.atomic_write_bytes(str(out_dir / "LEDGER.jsonl"), "".join(b.canonical_json(rows_all[i["meta"]["window_id"]]) + "\n" for i in items).encode())
        result = b.entry.readback(out_dir)
        if result["labels_read"] or len(result["windows"]) != len(items):
            raise b.Refused("ledger readback denominator differs")
        b.atomic_write_json(str(out_dir / "READBACK.json"), result)
        end["actions"] = sum(x["actions"] for x in result["windows"])
    b.atomic_write_json(str(out_dir / ("END_%s.json" % time.strftime("%Y%m%dT%H%M%S"))), end)
    print("ORDER_END", json.dumps(end, sort_keys=True), flush=True)


if __name__ == "__main__":
    try:
        main()
    except b.Refused as exc:
        print("ORDER_REFUSED", str(exc), flush=True)
        sys.exit(3)
    except (w.WriteFailed, OSError) as exc:
        print("ORDER_FILE_ERROR", repr(exc), flush=True)
        sys.exit(5)
