"""CL1211 review source. The approved build must independently pin both receipts."""
from base64 import b64encode
from collections import deque
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import re
from statistics import median
import struct
import sys

# No pin, approval or numeric limit is supplied by this proposal or command line.
POLICY_SHA256 = None
PARENT_RECEIPT_SHA256 = None
CONFIG_SHA256 = "395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4"
PARENT = "cl829-mtr-nuplan-s20261007-a0001"
CHILD = "cl829-mtr-nuplan-s20261007-a0002"
SAMPLES = 705832
BATCH = 64
ACCUM = 4
BATCHES = (SAMPLES + BATCH - 1) // BATCH
STEPS = (BATCHES + ACCUM - 1) // ACCUM

def need(ok, message):
    if not ok:
        raise ValueError(message)

def unique(pairs):
    row = {}
    for key, value in pairs:
        need(key not in row, "duplicate JSON key")
        row[key] = value
    return row

def parse(raw):
    def invalid(token):
        raise ValueError("nonfinite JSON " + token)
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique, parse_constant=invalid)

def valid_hash(text):
    return isinstance(text, str) and re.fullmatch("[0-9a-f]{64}", text) is not None

def pinned(path, expected):
    need(valid_hash(expected), "unbound approval or artifact")
    raw = path.read_bytes()
    need(sha256(raw).hexdigest() == expected, "digest mismatch: " + path.name)
    return parse(raw)

def integer(value, target):
    return type(value) is int and value == target

def rate(values):
    need(isinstance(values, list) and values, "empty LR")
    for token in values:
        value = float.fromhex(token)
        need(math.isfinite(value) and value > 0 and value.hex() == token, "invalid LR")
    return values

def authorized(folder):
    # Pins represent externally verified signed documents, never self-asserted hashes.
    policy = pinned(folder / "policy.json", POLICY_SHA256)
    binding = pinned(folder / "parent_receipt.json", PARENT_RECEIPT_SHA256)
    need(policy["approval"] == "APPROVED" and policy["rule"] == "CL1211-relative-median-v1"
         and policy["config_sha256"] == CONFIG_SHA256 and policy["before_loss_access"] is True,
         "owner policy")
    for key in ("pair_limit", "window_limit", "min_scale"):
        value = policy[key]
        need(type(value) in (int, float) and math.isfinite(value) and value > 0, key)
    need(binding["approval"] == "APPROVED" and binding["policy_sha256"] == POLICY_SHA256
         and binding["config_sha256"] == CONFIG_SHA256 and binding["parent"] == PARENT
         and binding["child"] == CHILD and binding["training_curve_used"] is False, "parent approval")
    for key in ("signed_exception_sha256", "request_sha256", "replica_receipt_sha256",
                "forward_terminal_sha256", "checkpoint_sha256", "parent_log_sha256"):
        need(valid_hash(binding[key]), key)
    meta = pinned(folder / "cl89_meta.json", binding["meta_sha256"])
    tip = pinned(folder / "lineage_tip.json", binding["tip_sha256"])
    epoch = meta["epoch_completed"]
    need(type(epoch) is int and 1 <= epoch < 40 and meta["at_epoch_boundary"] is True
         and integer(meta["seed"], 20261007) and meta["root_id"] == PARENT
         and meta["resume_origin"] is None and integer(meta["global_step"], epoch * STEPS),
         "invalid checkpoint boundary")
    need(tip["kind"] == "checkpoint_complete" and tip["publication"]["sha_readback"] is True
         and tip["checkpoint_sha256"] == binding["checkpoint_sha256"]
         and integer(tip["epoch"], epoch) and integer(tip["global_step"], epoch * STEPS)
         and Path(tip["checkpoint_path"]).name == meta["checkpoint_name"], "lineage tip")
    for key in ("run_id", "branch_id", "root_id"):
        need(meta[key] and meta[key] == tip[key] == binding[key], "parent identity")
    need(meta["scheduler_last_epoch"] == [epoch] and integer(meta["scheduler_last_epoch"][0], epoch),
         "parent schedule")
    rate(meta["lr_hex"])
    return policy, binding, meta

def window(path, parent, evidence):
    # Parent is final. Child callback is synchronously blocked with exactly five closed rows.
    rows = deque(maxlen=5)
    h = sha256()
    count = 0
    with path.open("rb") as stream:
        start = os.fstat(stream.fileno())
        for raw in stream:
            count += 1
            h.update(raw)
            if parent or count <= 5:
                rows.append(raw)
        end = os.fstat(stream.fileno())
    evidence.update(path=str(path), count=count, sha256=h.hexdigest(),
                    rows=[dict(raw_b64=b64encode(r).decode("ascii"), sha256=sha256(r).hexdigest())
                          for r in rows])
    need((start.st_size, start.st_mtime_ns) == (end.st_size, end.st_mtime_ns)
         and os.path.samestat(end, path.stat()), "changing log")
    need(len(rows) == 5 and all(r.endswith(b"\n") for r in rows), "incomplete rows")
    return [parse(r) for r in rows]

def decode(row, epoch, batch):
    completed = batch + 1
    updates = STEPS if completed == BATCHES else completed // ACCUM
    expected = (epoch - 1) * STEPS + updates
    for key, value in (("epoch", epoch), ("batch_idx", batch), ("global_step", expected),
                       ("indices_count", min(BATCH, SAMPLES - batch * BATCH))):
        need(integer(row[key], value), "alignment: " + key)
    need(row["loss_dtype"] == "torch.float32" and re.fullmatch("[0-9a-f]{8}", row["loss_hex"]),
         "loss encoding")
    loss, = struct.unpack("<f", bytes.fromhex(row["loss_hex"]))
    need(math.isfinite(loss), "nonfinite loss")
    rate(row["lr_hex"])
    scheduler, = row["scheduler_states"]
    need(integer(scheduler["last_epoch"], epoch if completed == BATCHES else epoch - 1),
         "scheduler step")
    return loss

def evaluate(folder, evidence):
    policy, binding, meta = authorized(folder)
    epoch = meta["epoch_completed"]
    rows = []
    for side, attempt, run in (("before", PARENT, meta["run_id"]), ("after", CHILD, binding["child_run_id"])):
        need(re.fullmatch("[0-9a-f]{32}", run) and binding["child_run_id"] != meta["run_id"], "run ID")
        path = Path(binding["runs_root"]) / attempt / "runs" / run / "step_log_rank0.jsonl"
        need(path.is_absolute() and path.resolve(strict=True) == path, "log path")
        evidence[side] = {}
        rows.append(window(path, side == "before", evidence[side]))
    need(evidence["before"]["sha256"] == binding["parent_log_sha256"]
         and evidence["before"]["count"] == epoch * BATCHES and evidence["after"]["count"] == 5,
         "wrong parent log or synchronous hold missed")
    before, after = rows
    left = [decode(row, epoch, BATCHES - 5 + i) for i, row in enumerate(before)]
    right = [decode(row, epoch + 1, i) for i, row in enumerate(after)]
    need(before[-1]["lr_hex"] == meta["lr_hex"] and
         all(r["lr_hex"] == meta["lr_hex"] for r in after), "restored LR")
    need(all(r["lr_hex"] == before[0]["lr_hex"] for r in before[:-1]), "within-epoch LR")
    scale = median(map(abs, left))
    evidence.update(left=left, right=right, scale=scale, epoch=epoch, step=meta["global_step"],
                    checkpoint=binding["checkpoint_sha256"], child_run_id=binding["child_run_id"])
    need(scale > policy["min_scale"], "zero or uncertain scale")
    pair = (right[0] - left[-1]) / scale
    shift = (median(right) - median(left)) / scale
    need(math.isfinite(pair) and math.isfinite(shift), "nonfinite statistic")
    evidence.update(pair=pair, shift=shift, limits=policy)
    need(abs(pair) <= policy["pair_limit"] and abs(shift) <= policy["window_limit"], "loss jump")

def main(folder, output):
    result = dict(status="STOP", policy_sha256=POLICY_SHA256, parent_sha256=PARENT_RECEIPT_SHA256)
    try:
        evaluate(folder, result)
        result["status"] = "PASS"
    except Exception as error:
        result["error"] = type(error).__name__ + ": " + str(error)
    with output.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, allow_nan=False, sort_keys=True)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    return 0 if result["status"] == "PASS" else 2

if __name__ == "__main__":
    inputs, destination = sys.argv[1:]
    sys.exit(main(Path(inputs), Path(destination)))
