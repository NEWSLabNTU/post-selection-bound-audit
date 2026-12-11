# -*- coding: utf-8 -*-
"""CPU tests for native model v4, trainer v6 and the diagnostic recorder (2026-11-08 raw stabilization), revision 2.

Run in WSL with the server-equivalent interpreter:
  /home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B test_raw_stab_diag_wsl_v1.py REPORT.json
Every test name is a key under "results" in the report.
"""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import math
import os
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

import numpy as np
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

torch.set_num_threads(8)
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


class IdList(list):
    """D0 stand-in with the loader's `record_ids` attribute (aligned with indexing)."""

    def __init__(self, rows, prefix_):
        super().__init__(rows)
        self.record_ids = ["%s%04d" % (prefix_, i) for i in range(len(rows))]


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
        map_valid[-1] = False  # one fully empty lane in every record
        rows.append({"agents": agents.numpy(), "matrix": matrix.numpy(),
                     "agent_valid_mask": agent_valid.numpy(), "map_valid_mask": map_valid.numpy()})
    return rows


def data(updates=20, head="raw_waypoint", **spec_extra):
    ns, config = native_namespace()
    d0, v0 = IdList(records(40, 11), "d"), records(6, 12)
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
    """In-memory stand-in with the recorder interface; rows go through the real JSON encoder, snapshots through
    torch.save, so the same serialization failures would surface here."""

    def __init__(self):
        self.steps, self.diagnostics, self.snapshots, self.flushed = [], [], {}, 0

    def step(self, row):
        self.steps.append(json.loads(rec.line(row)))

    def diagnostic(self, row):
        self.diagnostics.append(json.loads(rec.line(row)))

    def snapshot(self, kind, payload):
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


def wrapped_build(**hooks):
    """Patch for trainer6.build that installs failure injections on the real optimizer/scheduler."""
    real = trainer6.build
    counter = {"optimizer": 0, "scheduler": 0}

    def build(*args, **kwargs):
        model, optimizer, scheduler = real(*args, **kwargs)

        def post(opt, *_):
            counter["optimizer"] += 1
            if "after_optimizer" in hooks:
                hooks["after_optimizer"](counter["optimizer"], model, opt)
        optimizer.register_step_post_hook(post)
        if "scheduler_raise_at" in hooks:
            base = type(scheduler)

            class Raising(base):  # a class swap keeps scheduler.__dict__ (and so state_dict) unchanged
                def step(self, *a, **k):
                    counter["scheduler"] += 1
                    if counter["scheduler"] == hooks["scheduler_raise_at"]:
                        raise RuntimeError("synthetic scheduler failure")
                    return base.step(self, *a, **k)
            scheduler.__class__ = Raising
        return model, optimizer, scheduler
    return build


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
            reloaded = native4.SceneModel(ns, config, "full", head, None if head == "raw_waypoint" else codec_instance(ns),
                                          attention="qk_rms")
            reloaded.load_state_dict(models["q"].state_dict())
            bits(self, reloaded.state_dict(), models["q"].state_dict())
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
        self.assertIsNone(b["step0_V0_ADE"])
        for key in ("attention", "diagnostic_variant", "diagnostic_observation", "step0_V0_ADE",
                    "diagnostic_records", "initialization"):
            b.pop(key)
        a.pop("initialization")
        bits(self, a, b)
        c, d = strip(result6), strip(result6r)
        self.assertEqual((c.pop("diagnostic_records"), d.pop("diagnostic_records") > 0), (0, True))
        self.assertEqual((c.pop("step0_V0_ADE"), isinstance(d.pop("step0_V0_ADE"), float)), (None, True))
        bits(self, c, d)
        self.assertEqual(len(memory.steps), 20)
        self.assertTrue(all(len(row["batch"]) == 32 and "record_ids" not in row for row in memory.steps))
        ids = data()[2].record_ids
        expected = hashlib.sha256(json.dumps(ids, separators=(",", ":")).encode("utf-8")).hexdigest()
        self.assertEqual(memory.diagnostics[0]["d0_record_ids"], {"count": 40, "sha256": expected})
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
            "spacial_block1_abs_logit_max": diag["attention"]["encoder.1.spacial"]["pooled"]["abs_logit"]["max"],
            "roadgraph_abs_logit_max": diag["attention"]["roadgraph.0"]["pooled"]["abs_logit"]["max"]}

    def test_first_v0_access_without_recorder_is_at_first_validation(self):
        seen = []
        real = trainer6.evaluate
        state = {"losses": None}
        original_loop = trainer6._loop

        def loop(*a, **k):
            state["losses"] = a[11]
            return original_loop(*a, **k)

        def spy(model, inputs, targets, device, check):
            seen.append(None if state["losses"] is None else len(state["losses"]))
            return real(model, inputs, targets, device, check)
        with patch.object(trainer6, "evaluate", spy), patch.object(trainer6, "_loop", loop):
            _, result = trainer6.train_s6(*data())
        self.assertEqual(seen[0], 1)  # V0 first read after update 1 (= U/20), as in v5
        self.assertIsNone(result["step0_V0_ADE"])
        memory = MemoryRecorder()
        seen.clear()
        state["losses"] = None
        with patch.object(trainer6, "evaluate", spy), patch.object(trainer6, "_loop", loop):
            _, result = trainer6.train_s6(*data(), recorder=memory, diag_every=1000, snapshot_every=1000)
        self.assertEqual(seen[0], None)  # step-0 V0, before the loop starts
        self.assertEqual(seen[1], 1)
        self.assertEqual(result["validations"][0]["update"], 1)
        self.assertTrue(all(v["update"] > 0 for v in result["validations"]))
        self.assertNotEqual(result["best_update"], 0)
        with self.assertRaises(ValueError):
            trainer6.train_s6(*data(diagnostic_variant="B", diagnostic_observation=True))
        RESULTS["first_v0_access_without_recorder_at_U_over_20_and_step0_never_a_validation"] = True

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
        q_model, q_opt, q_sched = trainer6.build(args[0], args[1], dict(args[6], diagnostic_variant="Q",
                                                                        diagnostic_observation=True), None, CPU)
        with self.assertRaises(ValueError):
            trainer6.restore_snapshot(first, q_model, q_opt, q_sched)
        changed = dict(first, backend=dict(first["backend"], tf32_matmul=not first["backend"]["tf32_matmul"]))
        with self.assertRaises(ValueError):
            trainer6.restore_snapshot(changed, model, optimizer, scheduler)
        trainer6.restore_snapshot(changed, model, optimizer, scheduler, check_backend=False)
        RESULTS["rolling_snapshot_replay_bitwise_and_refusals"] = True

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
        args = data()
        args[2] = list(args[2])  # no record_ids
        with self.assertRaises(ValueError):
            trainer6.train_s6(*args, recorder=MemoryRecorder())
        RESULTS["variant_and_recorder_preconditions"] = len(bad) + 2

    def test_q_variant_trains_with_bounded_logits(self):
        memory = MemoryRecorder()
        _, result = trainer6.train_s6(*data(diagnostic_variant="Q", diagnostic_observation=True),
                                      recorder=memory, diag_every=10, snapshot_every=1000)
        self.assertEqual(result["attention"], "qk_rms")
        self.assertTrue(all(math.isfinite(row["loss"]) for row in result["losses"]))
        diag = next(row for row in memory.diagnostics if row["kind"] == "scheduled")
        for name in ("encoder.%d.%s" % (i, "temporal" if i % 2 == 0 else "spacial") for i in range(6)):
            self.assertTrue(diag["attention"][name]["normalized"])
            self.assertLessEqual(diag["attention"][name]["pooled"]["abs_logit"]["max"], math.sqrt(128) + 1e-3)
        self.assertFalse("normalized" in diag["attention"]["roadgraph.0"])
        RESULTS["q_variant_trains_logits_bounded"] = {
            "step0_V0": result["step0_V0_ADE"], "final_loss": result["losses"][-1]["loss"]}

    def test_attention_validity_irregular_padding_and_empty_lanes(self):
        ns, config = native_namespace()
        torch.manual_seed(1001)
        model = native4.SceneModel(ns, config, "full", "raw_waypoint")
        rows = records(2, 21)
        rows[0]["agent_valid_mask"][1, :7] = False
        packed = native4.pack_inputs(rows, CPU)
        _, _, agent_valid, map_valid = packed
        lane_valid = map_valid.any(-1)
        tokens = int(20 * lane_valid.sum() + agent_valid.sum() + 20 * len(rows))
        stats = trainer6.attention_stats(model, packed)
        for name, row in stats.items():
            if name.startswith("encoder."):
                self.assertEqual(row["pooled"]["valid_query_rows"], 2 * tokens, name)
                self.assertEqual([h["valid_query_rows"] for h in row["per_head"]], [tokens, tokens], name)
                self.assertLess(row["pooled"]["masked_mass_max"], 1e-12, name)
                self.assertIn("q_rms_median", row["per_head"][1])
        road = stats["roadgraph.0"]
        self.assertEqual(road["pooled"]["valid_query_rows"], 4 * int(map_valid.sum()))
        self.assertEqual(len(road["per_head"]), 4)
        self.assertLess(road["pooled"]["masked_mass_max"], 1e-12)
        self.assertIn("k_rms_median", road["pooled"])
        RESULTS["attention_validity"] = {"valid_tokens": tokens, "road_valid_points": int(map_valid.sum()),
                                         "padded_tokens_excluded": 2 * 20 * 81 - tokens}

    def test_anomaly_gradients_read_before_clipping_including_offschedule_fallback(self):
        original = native4.SceneModel.loss
        calls = {"n": 0}

        def loss(self, packed, target):
            calls["n"] += 1
            value = original(self, packed, target)
            return value * 1e30 if calls["n"] == 8 else value  # FLOPs pass is call 1, so update 7
        memory = MemoryRecorder()
        with patch.object(native4.SceneModel, "loss", loss):
            _, result = trainer6.train_s6(*data(), recorder=memory, diag_every=1000, anomaly_norm=0.0, anomaly_gap=1,
                                          snapshot_every=1000)
        rows = {row["update"]: row for row in memory.diagnostics if row["kind"] == "anomaly"}
        self.assertEqual(sorted(rows), list(range(1, 21)))
        steps = {row["update"]: row for row in memory.steps}
        for update, row in rows.items():
            self.assertIsNotNone(row["gradients"])
            if not steps[update]["rescaled"]:
                self.assertAlmostEqual(row["gradients"]["preclip_total_norm_fp64"] / steps[update]["grad_norm_fp32"],
                                       1.0, delta=1e-5)
        self.assertTrue(rows[7]["rescaled"] and steps[7]["rescaled"])
        self.assertGreater(rows[7]["gradients"]["preclip_total_norm_fp64"], 1e19)
        self.assertGreater(max(r["gradients"]["preclip_total_norm_fp64"] for u, r in rows.items() if u != 7), 5.0)
        self.assertEqual(result["gradient_norm_rescaled_count"], 1)
        RESULTS["anomaly_gradients_preclip"] = {"fallback_update": 7,
                                                "fallback_preclip_norm": rows[7]["gradients"]["preclip_total_norm_fp64"]}

    def _real_recorder_failure(self, tmp, name, patches, expect_position, expect_key=None, expect_phase=None):
        recorder = rec.DiagnosticRecorder(Path(tmp) / name, 1 << 30)
        reports = []
        with contextlib.ExitStack() as stack:
            if patches.get("trainer"):
                stack.enter_context(patch.multiple(trainer6, **patches["trainer"]))
            if patches.get("model"):
                stack.enter_context(patch.multiple(native4.SceneModel, **patches["model"]))
            with self.assertRaises(Exception) as caught:
                trainer6.train_s6(*data(), recorder=recorder, on_failure=reports.append,
                                  diag_every=1000, snapshot_every=1000)
        recorder.close()
        rows = [json.loads(x) for x in (Path(tmp) / name / rec.DIAG).read_text().splitlines()]
        failure = rows[-1]
        self.assertEqual(failure["kind"], "failure", name)
        detail = failure["failure_detail"]
        for key in ("update", "phase", "batch", "record_ids", "learning_rate_used", "beta1_used"):
            self.assertIn(key, detail, name)
        if expect_key:
            self.assertTrue(detail[expect_key], name)
        if expect_phase:
            self.assertEqual(detail["phase"], expect_phase, name)
        snap = torch.load(Path(tmp) / name / "snapshot_failure.pt", weights_only=False)
        self.assertEqual(snap["state_position"], expect_position, name)
        self.assertEqual(snap["failing_batch"], detail["batch"], name)
        self.assertEqual(reports[0]["recording_errors"], [], name)
        steps = [json.loads(x) for x in (Path(tmp) / name / rec.STEPS).read_text().splitlines()]
        self.assertEqual(len(steps), detail["update"] - 1, name)
        return caught.exception, detail, snap

    def test_real_recorder_keeps_failure_rows_and_snapshots(self):
        args = data()
        original = native4.SceneModel.loss
        calls = {"n": 0}

        def bad_loss(self, packed, target):
            calls["n"] += 1
            value = original(self, packed, target)
            return value * float("inf") if calls["n"] == 3 else value

        target = "backbone.encoder.blocks.1.tfm_layer.self_attn.in_proj_weight"
        original_init = native4.SceneModel.__init__
        hook_calls = {"n": 0}

        def poisoned_init(self, *a, **k):
            original_init(self, *a, **k)

            def hook(grad):
                hook_calls["n"] += 1
                if hook_calls["n"] == 4:
                    grad = grad.clone()
                    grad[0, 0], grad[1, 1] = float("nan"), float("inf")
                return grad
            dict(self.named_parameters())[target].register_hook(hook)

        def nan_param(count, model, optimizer):
            if count == 3:
                with torch.no_grad():
                    dict(model.named_parameters())["regressor.weight"][0, 0] = float("nan")

        def inf_step(count, model, optimizer):
            if count == 3:
                optimizer.state[dict(model.named_parameters())["regressor.bias"]]["step"].fill_(float("inf"))

        outcome = {}
        with tempfile.TemporaryDirectory() as tmp:
            calls["n"] = 0
            _, detail, snap = self._real_recorder_failure(tmp, "loss", {"model": {"loss": bad_loss}},
                                                          "before_optimizer_step", expect_phase="forward")
            self.assertEqual(detail["loss"], "inf")
            model, optimizer, scheduler = trainer6.build(args[0], args[1], args[6], args[7], CPU)
            sampler = trainer6.restore_snapshot(snap, model, optimizer, scheduler)
            self.assertEqual(next(sampler), detail["batch"])
            outcome["nonfinite_loss"] = detail["phase"]
            _, detail, _ = self._real_recorder_failure(tmp, "grad", {"model": {"__init__": poisoned_init}},
                                                       "before_optimizer_step", "nonfinite_gradient_parameters",
                                                       expect_phase="clipping")
            self.assertEqual([(r["name"], r["nan"], r["posinf"]) for r in detail["nonfinite_gradient_parameters"]],
                             [(target, 1, 1)])
            outcome["nonfinite_gradient"] = detail["nonfinite_gradient_parameters"]
            _, detail, snap = self._real_recorder_failure(
                tmp, "param", {"trainer": {"build": wrapped_build(after_optimizer=nan_param)}},
                "after_failing_update", "nonfinite_after_update", expect_phase="scheduler_stepped")
            self.assertEqual(detail["nonfinite_after_update"][0]["name"], "regressor.weight")
            with self.assertRaises(ValueError):
                trainer6.restore_snapshot(snap, model, optimizer, scheduler)
            outcome["nonfinite_parameter_after_update"] = detail["nonfinite_after_update"]
            _, detail, _ = self._real_recorder_failure(
                tmp, "step", {"trainer": {"build": wrapped_build(after_optimizer=inf_step)}},
                "after_failing_update", "nonfinite_after_update")
            self.assertEqual(detail["nonfinite_after_update"][0]["name"], "regressor.bias:step")
            outcome["adam_step_inf_after_update"] = detail["nonfinite_after_update"][0]["name"]
            _, detail, snap = self._real_recorder_failure(
                tmp, "sched", {"trainer": {"build": wrapped_build(scheduler_raise_at=3)}},
                "after_optimizer_before_scheduler", expect_phase="optimizer_stepped")
            outcome["scheduler_failure_position"] = snap["state_position"]
        RESULTS["real_recorder_failure_rows_snapshots_positions"] = outcome

    def test_recording_errors_isolated_and_original_raised(self):
        class Broken(MemoryRecorder):
            def diagnostic(self, row):
                if row["kind"] == "failure":
                    raise OSError("synthetic disk failure on the failure row")
                super().diagnostic(row)
        original = native4.SceneModel.loss
        calls = {"n": 0}

        def bad_loss(self, packed, target):
            calls["n"] += 1
            value = original(self, packed, target)
            return value * float("nan") if calls["n"] == 2 else value
        memory, reports = Broken(), []
        with patch.object(native4.SceneModel, "loss", bad_loss):
            with self.assertRaises(ValueError) as caught:
                trainer6.train_s6(*data(), recorder=memory, on_failure=reports.append)
        self.assertIn("nonfinite S6 loss", str(caught.exception))
        self.assertEqual([e["step"] for e in reports[0]["recording_errors"]], ["failure_row"])
        self.assertIn("failure", memory.snapshots)
        self.assertEqual(memory.flushed, 1)
        RESULTS["recording_errors_isolated"] = reports[0]["recording_errors"]

    def test_post_update_finiteness(self):
        model = nn.Sequential(nn.Linear(4, 4), nn.Linear(4, 2))
        optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)
        model(torch.randn(3, 4)).sum().backward()
        optimizer.step()
        detail = {}
        trainer6.check_after_update(model, optimizer, 1, detail)
        with torch.no_grad():
            model[1].weight[0, 0] = float("nan")
        with self.assertRaises(ValueError):
            trainer6.check_after_update(model, optimizer, 2, detail)
        self.assertEqual(detail["nonfinite_after_update"][0]["name"], "1.weight")
        with torch.no_grad():
            model[1].weight[0, 0] = 0.0
        optimizer.state[model[0].bias]["step"].fill_(float("inf"))
        with self.assertRaises(ValueError):
            trainer6.check_after_update(model, optimizer, 3, detail)
        self.assertEqual(detail["nonfinite_after_update"][0]["name"], "0.bias:step")
        RESULTS["post_update_parameter_and_all_adam_state_checks"] = True

    def test_post_update_check_never_stacks_across_devices(self):
        """Review 2, B2, verified without a GPU: parameters/moments on one device (meta) and AdamW `step` on the
        CPU, as default AdamW lays them out on CUDA. A strict stand-in for torch.stack refuses mixed devices
        (as the native CUDA path does). The reviewed attempt-2 version is refused; the fix is not."""
        import importlib.util
        spec = importlib.util.spec_from_file_location("trainer6_attempt2",
                                                      HERE / "REVIEWED_ATTEMPT2_FILES/formal_s6_train_v6.py")
        old = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(old)
        model = nn.Linear(4, 2, device="meta")
        optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)
        for p in model.parameters():
            optimizer.state[p] = {"step": torch.tensor(3.0), "exp_avg": torch.empty_like(p),
                                  "exp_avg_sq": torch.empty_like(p)}
        real_stack, calls = torch.stack, []

        def strict_stack(tensors, *a, **k):
            devices = {t.device for t in tensors}
            calls.append(sorted(str(d) for d in devices))
            if len(devices) != 1:
                raise RuntimeError("mixed devices in one stack: %s" % sorted(map(str, devices)))
            return torch.tensor(True)  # meta values cannot be read; the test is about device grouping
        with patch.object(torch, "stack", strict_stack):
            with self.assertRaises(RuntimeError):
                old.check_after_update(model, optimizer, 1, {})
            calls.clear()
            trainer6.check_after_update(model, optimizer, 1, {})
        self.assertEqual(sorted(map(tuple, calls)), [("cpu",), ("meta",)])
        self.assertIs(torch.stack, real_stack)
        RESULTS["post_update_check_groups_by_device_attempt2_refused"] = calls

    @unittest.skipUnless(torch.cuda.is_available(), "needs a CUDA device")
    def test_cuda_default_adamw_layout_and_short_training(self):
        """Real CUDA: default AdamW keeps `step` on the CPU; a healthy update passes; a bad value on either device
        is reported by name; a short real-model v6 run with a recorder completes on the GPU."""
        cuda = torch.device("cuda")
        model = nn.Sequential(nn.Linear(4, 8), nn.Linear(8, 2)).to(cuda)
        optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=1e-4, eps=1e-4)
        model(torch.randn(3, 4, device=cuda)).sum().backward()
        optimizer.step()
        step_device = optimizer.state[model[0].weight]["step"].device.type
        moment_device = optimizer.state[model[0].weight]["exp_avg"].device.type
        detail = {}
        trainer6.check_after_update(model, optimizer, 1, detail)
        optimizer.state[model[1].bias]["exp_avg"][0] = float("nan")
        with self.assertRaises(ValueError):
            trainer6.check_after_update(model, optimizer, 2, detail)
        self.assertEqual(detail["nonfinite_after_update"][0]["name"], "1.bias:exp_avg")
        optimizer.state[model[1].bias]["exp_avg"][0] = 0.0
        optimizer.state[model[0].bias]["step"].fill_(float("inf"))
        with self.assertRaises(ValueError):
            trainer6.check_after_update(model, optimizer, 3, detail)
        self.assertEqual(detail["nonfinite_after_update"][0]["name"], "0.bias:step")
        args = data(q="ego_only")
        args[8] = cuda
        memory = MemoryRecorder()
        _, result = trainer6.train_s6(*args, recorder=memory, diag_every=5, snapshot_every=10)
        self.assertEqual(len(result["losses"]), 20)
        self.assertEqual([p["completed_updates"] for p in memory.snapshots["rolling"]], [10, 20])
        RESULTS["cuda_default_adamw_and_short_training"] = {
            "step_device": step_device, "moment_device": moment_device, "device": torch.cuda.get_device_name(0),
            "final_loss": result["losses"][-1]["loss"], "peak_mib": torch.cuda.max_memory_allocated() // (1 << 20)}

    def test_entropy_fields_are_positive_entropy(self):
        scores = torch.zeros(1, 1, 2, 2)
        valid = torch.ones(1, 2, dtype=torch.bool)
        q = torch.ones(1, 1, 2, 4)
        row = trainer6._attention_summary(scores, scores, valid, valid, q, q)["pooled"]
        self.assertAlmostEqual(row["entropy_over_valid_keys"]["p50"], math.log(2), places=6)
        self.assertAlmostEqual(row["entropy_min"], math.log(2), places=6)
        self.assertAlmostEqual(row["entropy_over_valid_keys"]["max"], math.log(2), places=6)
        RESULTS["entropy_fields_positive"] = row["entropy_over_valid_keys"]


class Recorder(unittest.TestCase):
    def test_files_cap_peak_and_io_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = rec.DiagnosticRecorder(Path(tmp) / "d", 1 << 20, flush_rows=2)
            for i in range(5):
                r.step({"update": i + 1, "loss": float("nan") if i == 2 else 0.5})
            r.diagnostic({"kind": "x", "value": float("inf"), "rng": np.random.get_state(), "obj": object()})
            self.assertTrue(r.snapshot("rolling", {"w": torch.zeros(10)}))
            self.assertTrue(r.snapshot("rolling", {"w": torch.ones(10)}))
            r.close()
            rows = [json.loads(x) for x in (Path(tmp) / "d" / rec.STEPS).read_text().splitlines()]
            self.assertEqual([row["update"] for row in rows], [1, 2, 3, 4, 5])
            self.assertEqual(rows[2]["loss"], "nan")
            diag = json.loads((Path(tmp) / "d" / rec.DIAG).read_text())
            self.assertEqual(diag["rng"][0], "MT19937")
            self.assertTrue(diag["obj"].startswith("<object>"))
            self.assertFalse(list((Path(tmp) / "d").glob("*.pending")))
            cap = rec.TRUNCATED_RESERVE + 6000
            small = rec.DiagnosticRecorder(Path(tmp) / "s", cap, flush_rows=1)
            peaks = []
            real_replace = os.replace

            def measuring_replace(a, b):
                peaks.append(sum(p.stat().st_size for p in (Path(tmp) / "s").iterdir()))
                return real_replace(a, b)
            with patch.object(rec.os, "replace", measuring_replace):
                for i in range(200):
                    small.step({"update": i, "pad": "x" * 40})
                    if i % 20 == 0:
                        small.snapshot("rolling", {"w": torch.zeros(20 + i)})
                self.assertFalse(small.snapshot("rolling", {"w": torch.zeros(100000)}))
            small.close()
            total = sum(p.stat().st_size for p in (Path(tmp) / "s").iterdir())
            self.assertLessEqual(total, cap)
            self.assertTrue(peaks and max(peaks) <= cap)
            truncated = json.loads((Path(tmp) / "s" / rec.TRUNCATED).read_text())
            self.assertIn("snapshot_rolling.pt", truncated["skipped"])
            self.assertIn("steps.jsonl", truncated["skipped"])
            broken = rec.DiagnosticRecorder(Path(tmp) / "b", 1 << 20)
            with patch.object(rec.os, "fsync", side_effect=OSError("synthetic I/O failure")):
                with self.assertRaises(OSError):
                    broken.snapshot("rolling", {"w": torch.zeros(4)})
            broken.close()
            self.assertFalse(list((Path(tmp) / "b").glob("*.pending")))
            with self.assertRaises(ValueError):
                rec.DiagnosticRecorder(Path(tmp) / "tiny", rec.TRUNCATED_RESERVE)
        RESULTS["recorder_cap_counts_all_files_at_peak_skips_never_raise_io_errors_raise"] = {
            "cap": cap, "final_total": total, "peak_during_replace": max(peaks)}

    def test_gate_table(self):
        def v(values, start=960):
            return [{"update": start * (i + 1), "V0_ADE": x} for i, x in enumerate(values)]
        good_values = [2.0, 1.0, 0.7, 0.6, 0.5, 0.45, 0.44, 0.43, 0.42, 0.41,
                       0.40, 0.40, 0.39, 0.39, 0.38, 0.38, 0.37, 0.37, 0.36, 0.36]
        good = v(good_values)

        def gate(values=None, curve=None, step0=2.5, completed=19200, rescaled=0, zeroed=0, finite=True):
            return rec.diagnostic_gates(step0, curve if curve is not None else v(values), completed, 19200,
                                        rescaled, zeroed, finite)
        spike = list(good_values)
        spike[5], spike[6] = 1.6, 1.7  # updates 5,760 and 6,720; best before 5,760 is 0.5
        single = list(good_values)
        single[5] = 1.6
        early = list(good_values)
        early[3], early[4] = 3.1, 3.2  # 3,840 and 4,800: the first point is not after 3,840
        exact = list(good_values)
        exact[5], exact[6] = 1.5, 1.6  # exactly 3 x 0.5 at 5,760: not strictly above
        cases = {
            "pass": (gate(good_values)["pass"], True),
            "five_points_only": (gate(curve=good[:5], completed=4800)["pass"], False),
            "five_points_claiming_complete": (gate(curve=good[:5])["pass"], False),
            "last_point_inf": (gate(good_values[:-1] + [float("inf")])["pass"], False),
            "nan_point": (gate(good_values[:3] + [float("nan")] + good_values[4:])["pass"], False),
            "missing_point": (gate(curve=good[:10] + good[11:])["pass"], False),
            "duplicate_point": (gate(curve=good[:10] + [good[9]] + good[11:])["pass"], False),
            "out_of_order": (gate(curve=good[:9] + [good[10], good[9]] + good[11:])["pass"], False),
            "bool_value": (gate(good_values[:-1] + [True])["pass"], False),
            "step0_inf": (gate(good_values, step0=float("inf"))["pass"], False),
            "step0_missing": (gate(good_values, step0=None)["pass"], False),
            "incomplete_updates": (gate(good_values, completed=19199)["pass"], False),
            "rescaled": (gate(good_values, rescaled=1)["pass"], False),
            "zeroed": (gate(good_values, zeroed=1)["pass"], False),
            "not_finite_flag": (gate(good_values, finite=False)["pass"], False),
            "not_learning": (gate(good_values, step0=0.3)["pass"], False),
            "alarm": (gate(spike)["alarm_update"], 6720),
            "alarm_needs_two": (gate(single)["alarm_update"], None),
            "no_alarm_with_first_point_at_3840": (gate(early)["alarm_update"], None),
            "no_alarm_at_exactly_three_times": (gate(exact)["alarm_update"], None),
        }
        for name, (got, want) in cases.items():
            self.assertEqual(got, want, name)
        # Review 2, B5: an invalid input fails both gates, each asserted separately.
        invalid = {"step0_none": gate(good_values, step0=None), "step0_nan": gate(good_values, step0=float("nan")),
                   "step0_inf": gate(good_values, step0=float("inf")),
                   "horizon_zero_empty_curve": rec.diagnostic_gates(2.5, [], 0, 0, 0, 0, True),
                   "horizon_not_multiple_of_20": rec.diagnostic_gates(2.5, good, 19201, 19201, 0, 0, True),
                   "horizon_not_int": rec.diagnostic_gates(2.5, good, 19200, 19200.0, 0, 0, True),
                   "validations_none": rec.diagnostic_gates(2.5, None, 19200, 19200, 0, 0, True),
                   "rows_not_dicts": rec.diagnostic_gates(2.5, [1, 2], 19200, 19200, 0, 0, True)}
        for name, result in invalid.items():
            self.assertEqual((result["numerical_gate"], result["learning_gate"], result["pass"]),
                             (False, False, False), name)
            self.assertTrue(result["reasons"], name)
        self.assertEqual(gate(good_values)["reasons"], [])
        RESULTS["diagnostic_gate_table"] = sorted(cases) + sorted("invalid_" + n for n in invalid)


if __name__ == "__main__":
    out = sys.argv.pop(1) if len(sys.argv) > 1 else None
    program = unittest.main(exit=False, verbosity=2)
    report = {"status": "PASS" if program.result.wasSuccessful() else "FAIL",
              "tests_run": program.result.testsRun, "failures": len(program.result.failures),
              "errors": len(program.result.errors), "skipped": [str(t) for t, _ in program.result.skipped],
              "cuda_visible": torch.cuda.is_available(), "python": sys.version.split()[0], "torch": torch.__version__,
              "executable": sys.executable, "results": RESULTS}
    text = json.dumps(report, indent=1, sort_keys=True, default=str)
    print(text)
    if out:
        with open(out, "x", encoding="utf-8") as stream:
            stream.write(text + "\n")
    sys.exit(0 if program.result.wasSuccessful() else 1)
