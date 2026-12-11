# -*- coding: utf-8 -*-
"""CPU tests for native model v4, trainer v6 and the diagnostic recorder (2026-11-08 raw stabilization).

Run in WSL with the server-equivalent interpreter:
  /home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B test_raw_stab_diag_wsl_v1.py REPORT.json
Every test name is a key under "results" in the report.
"""
from __future__ import annotations

import io
import json
import math
import struct
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
BATCH = HERE.parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
STAB = BATCH / "POST_20261107_STABILIZATION_V1"
DEPLOY = BATCH / "POST_20261108_STABILIZED_DEPLOY_V1"
BUNDLE = BATCH / "POST_20261107_RAW_REPLAY_DIAG_V1/RAW_RERUN_V1/bundle"
sys.path[:0] = [str(HERE), str(STAB), str(DEPLOY), str(ROOT / "aris-handoff/tools")]

import torch
from torch import nn

import formal_native_model_v2 as native2
import formal_native_model_v3 as native3
import formal_native_model_v4 as native4
import formal_prefix_artifacts_v3 as prefix
import formal_s6_diag_record_v1 as rec
import formal_s6_train_v2 as legacy
import formal_s6_train_v5 as trainer5
import formal_s6_train_v6 as trainer6

torch.set_num_threads(2)
CPU = torch.device("cpu")
SOURCES = {"utils": ("model_utils.py", "5a45d9f0b448256bf83c01076eed3c5a8f0f36533fc7b1b6a6225309340484b0"),
           "fourier": ("model_fourier.py", "328ddb03166d5dcee2b36c32c679fc4488945e5adfa81c67eec18558ebfc1ad8"),
           "state": ("model_state.py", "b95184caea6467cfb5d18e140b999ec559d32aae8d9243ad7737b9f350bc383f"),
           "codec": ("model_codec.py", "d804147cff306ec8bab881995cb8851bfa945ef6426a6545c81707e17b8fd85f")}
RESULTS = {}
_NS = {}


def native_namespace():
    if not _NS:
        entries = {key: {"path": str(BUNDLE / name), "sha256": sha} for key, (name, sha) in SOURCES.items()}
        _NS["v"] = native2.native_types(entries, codec_only=False)
    return _NS["v"]


def codec_instance(ns, seed=7):
    torch.manual_seed(seed)
    return ns["TrajectoryVAE"](latent_dim=8, traj_len=30, feature_dim=2, hidden_dim=128)


def records(count, seed):
    """Synthetic native inputs: ego fully valid, partial neighbours and lanes, metric-scale coordinates."""
    g = torch.Generator().manual_seed(seed)
    rows = []
    for _ in range(count):
        agents_n = int(torch.randint(2, 8, (1,), generator=g))
        lanes_n = int(torch.randint(3, 12, (1,), generator=g))
        agents = torch.randn(agents_n, 20, 9, generator=g)
        agents[..., :2] *= 20.0
        matrix = torch.randn(lanes_n, 20, 32, generator=g)
        matrix[..., -4:] *= 30.0
        agent_valid = torch.rand(agents_n, 20, generator=g) > 0.2
        agent_valid[0] = True
        map_valid = torch.rand(lanes_n, 20, generator=g) > 0.1
        rows.append({"agents": agents.numpy(), "matrix": matrix.numpy(),
                     "agent_valid_mask": agent_valid.numpy(), "map_valid_mask": map_valid.numpy()})
    return rows


def data(updates=20, head="raw_waypoint", **spec_extra):
    ns, config = native_namespace()
    d0, v0 = records(40, 11), records(6, 12)
    g = torch.Generator().manual_seed(13)
    d0_t, v0_t = torch.randn(40, 30, 2, generator=g) * 10, torch.randn(6, 30, 2, generator=g) * 10
    spec = {"seed": 1001, "head": head, "learning_rate": 3e-4, "updates": updates, "q": "full",
            "shared_resource_timing": False, **spec_extra}
    codec = None if head == "raw_waypoint" else codec_instance(ns)
    return [ns, config, d0, d0_t, v0, v0_t, spec, codec, CPU, lambda: None]


def bits(test, a, b, path="root"):
    test.assertIs(type(a), type(b), path)
    if isinstance(a, torch.Tensor):
        test.assertEqual((a.dtype, tuple(a.shape)), (b.dtype, tuple(b.shape)), path)
        test.assertEqual(a.detach().numpy().tobytes(), b.detach().numpy().tobytes(), path)
    elif isinstance(a, dict):
        test.assertEqual(set(a), set(b), path)
        for key in a:
            bits(test, a[key], b[key], path + "." + str(key))
    elif isinstance(a, (list, tuple)):
        test.assertEqual(len(a), len(b), path)
        for i, (x, y) in enumerate(zip(a, b)):
            bits(test, x, y, "%s[%d]" % (path, i))
    elif isinstance(a, float):
        test.assertEqual(struct.pack("!d", a), struct.pack("!d", b), path)
    else:
        test.assertEqual(a, b, path)


class MemoryRecorder:
    """In-memory stand-in with the recorder interface; keeps payloads for replay tests."""

    def __init__(self):
        self.steps, self.diagnostics, self.snapshots, self.flushed = [], [], {}, 0

    def step(self, row):
        self.steps.append(row)

    def diagnostic(self, row):
        self.diagnostics.append(row)

    def snapshot(self, kind, payload):
        # Serialize immediately, as the file recorder does (state_dict tensors are live references).
        stream = io.BytesIO()
        torch.save(payload, stream)
        stream.seek(0)
        self.snapshots.setdefault(kind, []).append(torch.load(stream, weights_only=False))

    def flush(self):
        self.flushed += 1


def strip(result):
    out = dict(result)
    out.pop("training_seconds")
    return out


class Sampler(unittest.TestCase):
    def test_sampler_equals_v2_batches(self):
        torch.manual_seed(1001)
        old = legacy.batches(37, 32)
        a = [next(old) for _ in range(500)]
        torch.manual_seed(1001)
        new = trainer6.ResumableBatches(37, 32)
        b = [next(new) for _ in range(500)]
        self.assertEqual(a, b)
        torch.manual_seed(5)
        s = trainer6.ResumableBatches(37, 32)
        [next(s) for _ in range(7)]
        state, rng = s.state(), torch.random.get_rng_state()
        tail = [next(s) for _ in range(9)]
        torch.random.set_rng_state(rng)
        resumed = trainer6.ResumableBatches(state["count"], state["size"], state["pending"])
        self.assertEqual(tail, [next(resumed) for _ in range(9)])
        RESULTS["sampler_equals_v2_batches_and_resumes"] = True


class ModelV4(unittest.TestCase):
    def test_v4_standard_and_qk_keep_v3_parameters(self):
        ns, config = native_namespace()
        for head in ("raw_waypoint", "output_only_frozen_D"):
            models = {}
            for name, factory in (("v3", lambda c: native3.SceneModel(ns, config, "full", head, c)),
                                  ("v4", lambda c: native4.SceneModel(ns, config, "full", head, c)),
                                  ("q", lambda c: native4.SceneModel(ns, config, "full", head, c, attention="qk_rms"))):
                codec = None if head == "raw_waypoint" else codec_instance(ns)
                torch.manual_seed(1001)
                models[name] = factory(codec)
                models[name + "_rng"] = torch.random.get_rng_state()
            bits(self, models["v3"].state_dict(), models["v4"].state_dict())
            bits(self, models["v3"].state_dict(), models["q"].state_dict())
            self.assertTrue(torch.equal(models["v3_rng"], models["v4_rng"]) and torch.equal(models["v3_rng"], models["q_rng"]))
            packed = native4.pack_inputs(records(4, 3), CPU)
            target = torch.randn(4, 30, 2, generator=torch.Generator().manual_seed(2))
            losses = {}
            for name in ("v3", "v4", "q"):
                torch.manual_seed(77)
                models[name].train()
                losses[name] = models[name].loss(packed, target)
            bits(self, losses["v3"], losses["v4"])
            self.assertNotEqual(losses["v3"].item(), losses["q"].item())
        RESULTS["v4_standard_bitwise_v3_and_qk_same_parameters_no_rng"] = True

    def test_mask_none_fix(self):
        ns, config = native_namespace()
        torch.manual_seed(1001)
        model = native4.SceneModel(ns, config, "full", "raw_waypoint")
        block = model.backbone.encoder.blocks[1]
        block.eval()
        x = torch.randn(2, 20, 81, 256)
        with torch.no_grad():
            a = block(x)
            b = block(x, torch.zeros(2, 20, 81, dtype=torch.bool))
        bits(self, a, b)
        base = type(block).__mro__[1]
        with self.assertRaises(UnboundLocalError):
            with torch.no_grad():
                base.forward(block, x)
        RESULTS["encoder_block_mask_none_fixed_masked_path_unchanged"] = True

    def test_qk_layer_semantics_and_no_fast_path_bypass(self):
        ns, config = native_namespace()
        torch.manual_seed(1001)
        std = native4.SceneModel(ns, config, "full", "raw_waypoint")
        torch.manual_seed(1001)
        qk = native4.SceneModel(ns, config, "full", "raw_waypoint", attention="qk_rms")
        layer_std, layer_q = std.backbone.encoder.blocks[1].tfm_layer, qk.backbone.encoder.blocks[1].tfm_layer
        x = torch.randn(6, 81, 256) * 3
        pad = torch.zeros(6, 81, dtype=torch.bool)
        pad[:, 60:] = True
        mask = ns["get_src_mask"](pad, 2)

        def manual(layer, normalize):
            _, _, v, logits = native4.attention_parts(layer, layer.norm1(x), mask, normalize=normalize)
            out = torch.matmul(torch.softmax(logits, -1), v).transpose(1, 2).reshape(6, 81, 256)
            y = x + layer.self_attn.out_proj(out)
            return y + layer.linear2(layer.activation(layer.linear1(layer.norm2(y))))

        for layer in (layer_std, layer_q):
            layer.eval()
        fast = torch.backends.mha.get_fastpath_enabled()
        try:
            with torch.no_grad():
                torch.backends.mha.set_fastpath_enabled(False)
                reference = layer_std(x, src_mask=mask)
                torch.backends.mha.set_fastpath_enabled(True)
                q_out = layer_q(x, src_mask=mask)
                plain = manual(layer_std, False)
                normalized = manual(layer_q, True)
        finally:
            torch.backends.mha.set_fastpath_enabled(fast)
        err_plain = (plain - reference).abs().max().item()
        err_q = (q_out - normalized).abs().max().item()
        self.assertLess(err_plain, 1e-4)
        self.assertLess(err_q, 1e-5)
        self.assertGreater((q_out - reference).abs().max().item(), 1e-3)
        _, _, _, logits = native4.attention_parts(layer_q, layer_q.norm1(x), None, normalize=True)
        self.assertLessEqual(logits.abs().max().item(), math.sqrt(128) + 1e-3)
        RESULTS["qk_layer"] = {"manual_unnormalized_vs_pytorch_max_abs": err_plain,
                               "qk_eval_with_fastpath_on_vs_manual_max_abs": err_q,
                               "qk_logit_bound_sqrt_dh": logits.abs().max().item()}


class TrainerV6(unittest.TestCase):
    def test_v6_bitwise_v5_without_and_with_recorder(self):
        started = time.monotonic()
        state5, result5 = trainer5.train_s6(*data())
        state6, result6 = trainer6.train_s6(*data())
        memory = MemoryRecorder()
        state6r, result6r = trainer6.train_s6(*data(), recorder=memory, diag_every=3, anomaly_norm=0.0,
                                              anomaly_gap=2, snapshot_every=10)
        bits(self, state5, state6)
        bits(self, state6, state6r)
        a, b = strip(result5), strip(result6)
        for key in ("attention", "diagnostic_variant", "diagnostic_observation", "step0_V0_ADE",
                    "diagnostic_records", "initialization"):
            b.pop(key)
        a.pop("initialization")
        bits(self, a, b)
        c, d = strip(result6), strip(result6r)
        self.assertEqual((c.pop("diagnostic_records"), d.pop("diagnostic_records") > 0), (0, True))
        bits(self, c, d)
        self.assertEqual(len(memory.steps), 20)
        self.assertTrue(all(len(row["batch"]) == 32 and "grad_norm_fp32" in row and "clip_coefficient" in row
                            for row in memory.steps))
        kinds = [row["kind"] for row in memory.diagnostics]
        self.assertEqual(kinds[0], "step0_V0")
        self.assertIn("scheduled", kinds)
        self.assertIn("anomaly", kinds)
        diag = next(row for row in memory.diagnostics if row["kind"] == "scheduled")
        self.assertEqual(sorted(diag["attention"]), ["encoder.0.temporal", "encoder.1.spacial", "encoder.2.temporal",
                                                     "encoder.3.spacial", "encoder.4.temporal", "encoder.5.spacial",
                                                     "roadgraph.0"])
        self.assertIn("backbone.encoder.blocks.1.tfm_layer.self_attn.in_proj_weight[k]",
                      diag["gradients"]["tracked_grad_norms"])
        self.assertIn("backbone.pos_emb_interact.freqs.weight", diag["parameters"])
        self.assertIsNotNone(diag["parameters"]["_global"]["eps_dominated_share"])
        self.assertEqual([p["completed_updates"] for p in memory.snapshots["rolling"]], [10, 20])
        RESULTS["v6_bitwise_v5_and_recorder_changes_nothing"] = {
            "updates": 20, "diagnostic_rows": len(memory.diagnostics), "seconds": round(time.monotonic() - started, 1),
            "spacial_block1_abs_logit_max": diag["attention"]["encoder.1.spacial"]["abs_logit"]["max"],
            "roadgraph_abs_logit_max": diag["attention"]["roadgraph.0"]["abs_logit"]["max"]}

    def test_snapshot_replay_reproduces_trajectory(self):
        memory = MemoryRecorder()
        trainer6.train_s6(*data(), recorder=memory, diag_every=1000, snapshot_every=10)
        first, last = memory.snapshots["rolling"]
        args = data()
        model, optimizer, scheduler = trainer6.build(args[0], args[1], args[6], args[7], CPU)
        sampler = trainer6.restore_snapshot(first, model, optimizer, scheduler)
        d0, d0_t = args[2], args[3]
        for step in range(11, 21):
            model.train()
            batch = next(sampler)
            loss = model.loss(native4.pack_inputs([d0[i] for i in batch], CPU), d0_t[batch])
            optimizer.zero_grad(set_to_none=True)
            loss.backward()
            trainer6.clip_s6_gradients(model, optimizer, step, {"ordinary_clipped": 0}, {})
            optimizer.step()
            scheduler.step()
            self.assertEqual(loss.item(), memory.steps[step - 1]["loss"])
        bits(self, model.state_dict(), last["model"])
        RESULTS["rolling_snapshot_replay_bitwise"] = True

    def test_variant_rules(self):
        ok = trainer6.resolve_variant({"diagnostic_variant": "Q", "diagnostic_observation": True,
                                       "learning_rate": 3e-4, "head": "raw_waypoint"})
        self.assertEqual(ok, (3e-4, "qk_rms", "Q"))
        self.assertEqual(trainer6.resolve_variant({"diagnostic_variant": "L", "diagnostic_observation": True,
                                                   "learning_rate": 1e-4, "head": "output_only_frozen_D"}),
                         (1e-4, "standard", "L"))
        bad = [{"diagnostic_variant": "Q", "learning_rate": 3e-4, "head": "raw_waypoint"},
               {"diagnostic_variant": "Q", "diagnostic_observation": False, "learning_rate": 3e-4, "head": "raw_waypoint"},
               {"diagnostic_variant": "L", "diagnostic_observation": True, "learning_rate": 3e-4, "head": "raw_waypoint"},
               {"diagnostic_variant": "X", "diagnostic_observation": True, "learning_rate": 3e-4, "head": "raw_waypoint"},
               {"diagnostic_variant": "B", "diagnostic_observation": True, "learning_rate": 3e-4, "head": "joint_original"}]
        for spec in bad:
            with self.assertRaises(ValueError):
                trainer6.resolve_variant(spec)
        self.assertEqual(trainer6.resolve_variant({"learning_rate": 1e-3, "head": "raw_waypoint"}),
                         (1e-3, "standard", None))
        RESULTS["variant_rules"] = len(bad)

    def test_q_variant_trains_with_bounded_logits(self):
        memory = MemoryRecorder()
        _, result = trainer6.train_s6(*data(diagnostic_variant="Q", diagnostic_observation=True),
                                      recorder=memory, diag_every=10, snapshot_every=1000)
        self.assertEqual(result["attention"], "qk_rms")
        self.assertTrue(all(math.isfinite(row["loss"]) for row in result["losses"]))
        diag = next(row for row in memory.diagnostics if row["kind"] == "scheduled")
        for name in ("encoder.%d.%s" % (i, "temporal" if i % 2 == 0 else "spacial") for i in range(6)):
            self.assertTrue(diag["attention"][name]["normalized"])
            self.assertLessEqual(diag["attention"][name]["abs_logit"]["max"], math.sqrt(128) + 1e-3)
        self.assertFalse("normalized" in diag["attention"]["roadgraph.0"])
        RESULTS["q_variant_trains_logits_bounded"] = {
            "step0_V0": result["step0_V0_ADE"], "final_loss": result["losses"][-1]["loss"]}

    def test_nonfinite_gradient_names_batch_and_failure_snapshot(self):
        args = data()
        target = "backbone.encoder.blocks.1.tfm_layer.self_attn.in_proj_weight"
        original = native4.SceneModel.__init__
        counter = {"n": 0}

        def poisoned_init(self, *a, **k):
            original(self, *a, **k)
            parameter = dict(self.named_parameters())[target]

            def hook(grad):
                counter["n"] += 1
                if counter["n"] == 4:  # the FLOPs pass is call 1, so this is update 3
                    grad = grad.clone()
                    grad[0, 0] = float("nan")
                    grad[1, 1] = float("inf")
                return grad
            parameter.register_hook(hook)

        memory, reports = MemoryRecorder(), []
        with tempfile.TemporaryDirectory() as tmp:
            writer = prefix.PrefixWriter(Path(tmp) / "p", {"updates": 20, "interval": 1}, 1 << 26)
            with patch.object(native4.SceneModel, "__init__", poisoned_init):
                with self.assertRaises(ValueError):
                    trainer6.train_s6(*args, recorder=memory, on_failure=reports.append,
                                      on_validation=writer.record)
        report = reports[0]
        detail = report["failure_detail"]
        self.assertEqual(report["last_completed_update"], 2)
        self.assertEqual(detail["update"], 3)
        self.assertEqual(len(detail["batch"]), 32)
        bad = detail["nonfinite_gradient_parameters"]
        self.assertEqual([(row["parameter"], row["nan"], row["posinf"]) for row in bad], [(target, 1, 1)])
        self.assertNotIn("pre_step_rng", detail)
        failure = memory.snapshots["failure"][0]
        self.assertEqual(failure["state_position"], "before_failing_update")
        self.assertEqual(failure["failing_batch"], detail["batch"])
        torch.random.set_rng_state(failure["rng"]["cpu"])
        resumed = trainer6.ResumableBatches(40, 32, failure["rng"]["sampler_pending_before_draw"])
        self.assertEqual(next(resumed), detail["batch"])
        self.assertEqual(memory.diagnostics[-1]["kind"], "failure")
        self.assertGreaterEqual(memory.flushed, 1)
        json.dumps(rec.finite_json({k: v for k, v in report.items()}))
        RESULTS["nonfinite_gradient_recorded_with_names_batch_snapshot"] = bad

    def test_nonfinite_loss_value_recorded(self):
        args = data()
        original = native4.SceneModel.loss
        calls = {"n": 0}

        def loss(self, packed, target):
            calls["n"] += 1
            value = original(self, packed, target)
            return value * float("inf") if calls["n"] == 3 else value
        reports = []
        with patch.object(native4.SceneModel, "loss", loss):
            with self.assertRaises(ValueError):
                trainer6.train_s6(*args, recorder=MemoryRecorder(), on_failure=reports.append)
        detail = reports[0]["failure_detail"]
        self.assertEqual((detail["update"], detail["loss"]), (2, "inf"))
        RESULTS["nonfinite_loss_value_recorded"] = detail["loss"]

    def test_post_update_finiteness(self):
        model = nn.Sequential(nn.Linear(4, 4), nn.Linear(4, 2))
        optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)
        model(torch.randn(3, 4)).sum().backward()
        optimizer.step()
        trainer6.check_after_update(model, optimizer, 1)
        with torch.no_grad():
            model[1].weight[0, 0] = float("nan")
        with self.assertRaises(ValueError) as caught:
            trainer6.check_after_update(model, optimizer, 2)
        self.assertIn("1.weight", str(caught.exception))
        with torch.no_grad():
            model[1].weight[0, 0] = 0.0
        optimizer.state[model[0].bias]["exp_avg_sq"][0] = float("inf")
        with self.assertRaises(ValueError) as caught:
            trainer6.check_after_update(model, optimizer, 3)
        self.assertIn("0.bias:exp_avg_sq", str(caught.exception))
        RESULTS["post_update_parameter_and_adam_state_checks"] = True


class Recorder(unittest.TestCase):
    def test_files_cap_and_finite_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = rec.DiagnosticRecorder(Path(tmp) / "d", 1 << 20, flush_rows=2)
            for i in range(5):
                r.step({"update": i + 1, "loss": float("nan") if i == 2 else 0.5})
            r.diagnostic({"kind": "x", "value": float("inf")})
            self.assertTrue(r.snapshot("rolling", {"w": torch.zeros(10)}))
            self.assertTrue(r.snapshot("rolling", {"w": torch.ones(10)}))
            r.close()
            rows = [json.loads(x) for x in (Path(tmp) / "d" / rec.STEPS).read_text().splitlines()]
            self.assertEqual([row["update"] for row in rows], [1, 2, 3, 4, 5])
            self.assertEqual(rows[2]["loss"], "nan")
            self.assertEqual(torch.load(Path(tmp) / "d" / "snapshot_rolling.pt", weights_only=True)["w"].sum().item(), 10)
            self.assertFalse(list((Path(tmp) / "d").glob("*.pending")))
            small = rec.DiagnosticRecorder(Path(tmp) / "s", 300, flush_rows=1)
            for i in range(20):
                small.step({"update": i, "pad": "x" * 40})
            self.assertFalse(small.snapshot("rolling", {"w": torch.zeros(1000)}))
            small.close()
            truncated = json.loads((Path(tmp) / "s" / rec.TRUNCATED).read_text())
            self.assertEqual(sorted(truncated), ["snapshot_rolling.pt", "steps.jsonl"])
            self.assertLessEqual(sum(p.stat().st_size for p in (Path(tmp) / "s").glob("*.jsonl")), 300)
        RESULTS["recorder_files_cap_never_raises"] = True

    def test_gate_table(self):
        def v(values, start=960):
            return [{"update": start * (i + 1), "V0_ADE": x} for i, x in enumerate(values)]
        good = v([2.0, 1.0, 0.7, 0.6, 0.5, 0.45, 0.44, 0.43, 0.42, 0.41])
        cases = {
            "pass": (rec.diagnostic_gates(2.5, good, 9600, 9600, 0, 0, True)["pass"], True),
            "incomplete": (rec.diagnostic_gates(2.5, good, 9599, 9600, 0, 0, True)["pass"], False),
            "rescaled": (rec.diagnostic_gates(2.5, good, 9600, 9600, 1, 0, True)["pass"], False),
            "zeroed": (rec.diagnostic_gates(2.5, good, 9600, 9600, 0, 1, True)["pass"], False),
            "not_learning": (rec.diagnostic_gates(0.3, good, 9600, 9600, 0, 0, True)["pass"], False),
            "alarm": (rec.diagnostic_gates(2.5, v([2.0, 1.0, 0.7, 0.6, 0.5, 1.6, 1.7, 0.43, 0.42, 0.41]),
                                           9600, 9600, 0, 0, True)["alarm_update"], 6720),
            "alarm_needs_two": (rec.diagnostic_gates(2.5, v([2.0, 1.0, 0.7, 0.6, 0.5, 1.6, 0.44, 0.43, 0.42, 0.41]),
                                                     9600, 9600, 0, 0, True)["alarm_update"], None),
            "no_alarm_before_3840": (rec.diagnostic_gates(2.5, v([0.5, 1.6, 1.7, 0.6, 0.5, 0.45, 0.44, 0.43, 0.42,
                                                                   0.41]), 9600, 9600, 0, 0, True)["alarm_update"], None),
        }
        for name, (got, want) in cases.items():
            self.assertEqual(got, want, name)
        RESULTS["diagnostic_gate_table"] = sorted(cases)


if __name__ == "__main__":
    out = sys.argv.pop(1) if len(sys.argv) > 1 else None
    program = unittest.main(exit=False, verbosity=2)
    report = {"status": "PASS" if program.result.wasSuccessful() else "FAIL",
              "tests_run": program.result.testsRun, "failures": len(program.result.failures),
              "errors": len(program.result.errors), "python": sys.version.split()[0], "torch": torch.__version__,
              "executable": sys.executable, "results": RESULTS}
    text = json.dumps(report, indent=1, sort_keys=True, default=str)
    print(text)
    if out:
        with open(out, "x", encoding="utf-8") as stream:
            stream.write(text + "\n")
    sys.exit(0 if program.result.wasSuccessful() else 1)
