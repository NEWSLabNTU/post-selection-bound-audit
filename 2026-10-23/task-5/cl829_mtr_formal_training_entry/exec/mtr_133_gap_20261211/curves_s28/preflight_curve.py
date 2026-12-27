"""CPU preflight of one curve folder: no card, no forward pass, no labels; writes nothing.
usage (cwd = the folder, environment as the driver sets it, CURVE_SEED set, CUDA_VISIBLE_DEVICES=""):
  runtime/bin/python -B tools/preflight_curve.py
1 the seed's real model build with the card calls replaced (run configuration, environment, shared paths, anchors, Torch,
  checkpoint digest, receipt identity, recomputed tensor digests), then the input digests;
2 the amplitude check: the three registered pairs pass; misread values, swapped indices and an altered entry table are refused;
3 on 32 replaceable windows across the manifest, per amplitude and kind: every try of N1 and the first 62 of N1b, as fed,
  recomputed from the registration text, bit for bit; at amplitude 0 the inputs equal S0 bit for bit;
4 the same comparison must refuse an input built 0.1 % too large, with another amplitude's angles, or with a float32 displacement.
"""
import json
import os
import sys
from pathlib import Path

import noise_curve as c

b, z, np = c.b, c.z, c.np
real_adapter = b.mtr_adapter.Adapter
b.torch.cuda.set_device = lambda *a, **k: None
b.torch.cuda.get_device_name = lambda *a, **k: "preflight on the CPU"
b.mtr_adapter.Adapter = lambda model, nms, pred, ident, dev: ("no adapter", ident["run_identity"])
root = Path.cwd()
inputs = root / "full_inputs"
bad = []


def refused(f, *a):
    try:
        f(*a)
    except b.Refused as exc:
        return str(exc)
    return None


def need(name, ok, note=""):
    print("PFC", "PASS" if ok else "FAIL", name, note, flush=True)
    if not ok:
        bad.append(name)


_, ident, _ = z.build_real(root)
need("1_model_build", ident["seed"] == int("202610" + os.environ["CURVE_SEED"]), json.dumps({k: ident[k] for k in ("seed", "run_identity", "checkpoint_sha256", "epoch")}))
need("1_inputs", [b.sha256_file(str(inputs / n)) for n in ("INPUT.json", "SELECTION.json")] == [z.INPUT_SHA, z.SELECTION_SHA])
need("2_registered_pairs_accepted", all(refused(c.check_amplitude, i, t) is None for i, t in ((1, "0.3"), (2, "1.0"), (3, "3.0"))))
for i, t in ((1, "0.5"), (1, "1.0"), (2, "0.3"), (3, "0.3"), (0, "0.1"), (4, "10.0"), (1, "0.30"), (1, "")):
    why = refused(c.check_amplitude, i, t)
    need("2_misread_%s_%s" % (i, t or "empty"), why is not None, why or "ACCEPTED")
keep = b.N1_AMPLITUDES
b.N1_AMPLITUDES = (0.1, 0.5, 1.0, 3.0)
why = refused(c.check_amplitude, 1, "0.3")
b.N1_AMPLITUDES = keep
need("2_entry_table_altered", why is not None, why or "ACCEPTED")

items = [i for i in json.loads((inputs / "INPUT.json").read_text())["windows"] if i["meta"]["cand_ids"]]
picks = [items[k * len(items) // 32] for k in range(32)]
tries, wrong = {}, 0
for item in picks:
    meta, arrays, _, _ = b.load_window(inputs, item)
    s0 = {f: arrays["s0_" + f] for f in b.AGENT_FIELDS}
    for idx in (1, 2, 3):
        amp = b.N1_AMPLITUDES[idx]
        for kind in c.KINDS:
            table = b.noise_tries(kind, meta, idx)
            n = len(table["try_index"]) if kind == "n1" else min(62, len(table["try_index"]))
            x, _, _ = c.registered_batch(kind, s0, table, 0, n, amp)
            wrong += not c.recompute(kind, meta, arrays, idx, x, n)
            x0, _, _ = c.registered_batch(kind, s0, table, 0, 1, 0.0)
            wrong += not all(b.bitwise_equal(x0[f][0], s0[f]) for f in b.AGENT_FIELDS)
            tries[kind, amp] = tries.get((kind, amp), 0) + n
need("3_inputs_equal_registration", wrong == 0, "windows %d tries %s" % (len(picks), {"%s %s m" % k: v for k, v in tries.items()}))

meta, arrays, _, _ = b.load_window(inputs, picks[0])
s0 = {f: arrays["s0_" + f] for f in b.AGENT_FIELDS}
budget = b.Budget(1e12, 1e12)


class NoForward:
    def forward(self, *a):
        raise RuntimeError("reached the model")


def feed(kind, idx):
    c.FED.update(meta=meta, arrays=arrays, amp_idx=idx)
    try:
        b.noise_try_window(NoForward(), kind, meta, arrays, idx, budget, {"edit_s": 0.0, "forward_s": 0.0})
    except b.Refused as exc:
        return "refused: " + str(exc)
    except RuntimeError as exc:
        return str(exc)
    finally:
        c.FED.clear()


need("4_right_input_reaches_the_model", feed("n1", 1) == feed("n1b", 3) == "reached the model")
plain, old_tries = c.registered_batch, b.noise_tries
c.registered_batch = lambda kind, s0, t, lo, hi, amp: plain(kind, s0, t, lo, hi, amp * 1.001)
need("4_amplitude_0.1pct_large", (feed("n1", 1) or "").startswith("refused"), feed("n1", 1) or "")
c.registered_batch = plain
b.N1_AMPLITUDES = (0.1, 1.0, 1.0, 3.0)
need("4_amplitude_table_wrong_while_running", (feed("n1b", 1) or "").startswith("refused"), feed("n1b", 1) or "")
b.N1_AMPLITUDES = keep
b.noise_tries = lambda kind, meta, idx: old_tries(kind, meta, 2)
need("4_angles_of_another_amplitude", (feed("n1", 1) or "").startswith("refused"), feed("n1", 1) or "")
b.noise_tries = old_tries


def float32_first(kind, s0, t, lo, hi, amp):
    real = np.stack
    x, touch, vec = plain(kind, s0, t, lo, hi, 0.0)
    th = t["theta"][lo:hi]
    v = real([amp * np.cos(th), amp * np.sin(th)], axis=-1).astype(np.float32)
    full = np.zeros((hi - lo, 32, 2), np.float32)
    full[:, 1:] = v
    b.translate(x, touch, full)
    return x, touch, vec


hits = 0
for item in picks:  # the difference is one rounding step in some values, so not every window shows it in 8 tries
    meta, arrays, _, _ = b.load_window(inputs, item)
    c.registered_batch = float32_first
    hits += (feed("n1b", 3) or "").startswith("refused")
c.registered_batch = plain
need("4_float32_displacement", hits > 0, "refused in %d of %d windows at 3.0 m" % (hits, len(picks)))
print("PFC_ALL_PASS" if not bad else "PFC_FAILED %s" % bad, os.environ["CURVE_SEED"], flush=True)
sys.exit(0 if not bad else 3)
