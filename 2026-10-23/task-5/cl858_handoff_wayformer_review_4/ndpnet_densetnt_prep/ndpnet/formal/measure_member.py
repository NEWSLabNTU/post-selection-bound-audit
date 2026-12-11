"""Measure one genuine training member and its no-refill deletion on the chosen device."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import torch
from womd_data import HISTORY, SingleSceneFeatures, load_scenario, native_scene, target_graph
from train_womd import build_model, center_prediction
from torch_geometric.data import Batch


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("payload", type=Path)
    parser.add_argument("schema", type=Path)
    parser.add_argument("member", type=Path)
    parser.add_argument("--device", choices=("cpu", "cuda"), required=True)
    args = parser.parse_args()
    torch.manual_seed(20261006)
    torch.set_num_threads(2)
    metadata = json.loads(args.member.read_text(encoding="utf-8"))
    payload = args.payload.read_bytes()
    if hashlib.sha256(payload).hexdigest() != metadata["sha256"]:
        raise ValueError("Input payload mismatch")
    scene = load_scenario(payload, args.schema.read_bytes())
    center = int(metadata["center_id"])
    features = SingleSceneFeatures(str(args.member.parent), split="train", num_historical_steps=HISTORY,
                                  num_future_steps=70)
    t0 = time.perf_counter()
    record = native_scene(scene, features, metadata["member_track_ids"])
    graph = target_graph(record, center)
    t1 = time.perf_counter()
    model = build_model().to(args.device)
    optimizer = model.configure_optimizers()[0][0]
    batch = Batch.from_data_list([graph]).to(args.device)
    if args.device == "cuda":
        torch.cuda.reset_peak_memory_stats()
        torch.cuda.synchronize()
    t2 = time.perf_counter()
    model.train()
    parts = model.center_losses(batch, model(batch))
    total = sum(parts.values())
    total.backward()
    grads = [x.grad for x in model.parameters() if x.grad is not None]
    if not grads or not all(torch.isfinite(g).all().item() for g in grads):
        raise ValueError("Missing or non-finite gradients on the training example")
    optimizer.step()
    optimizer.zero_grad(set_to_none=True)
    if args.device == "cuda":
        torch.cuda.synchronize()
    t3 = time.perf_counter()
    roster = graph["agent"].id.tolist()
    reduced = [roster[0]] + roster[2:]
    model.eval()
    with torch.inference_mode():
        outputs = []
        for requested in (roster, reduced):
            one = target_graph(record, center, requested, training=False)
            if one["agent"].id.tolist() != requested:
                raise ValueError("Node set or center changed during no-refill deletion")
            modes, scores, top = center_prediction(model, Batch.from_data_list([one]).to(args.device))
            if not (torch.isfinite(modes).all() and torch.isfinite(scores).all()):
                raise ValueError("Non-finite target prediction")
            outputs.append((modes.shape, scores.shape, top.shape))
    a = graph["agent"]
    mask = a.loss_valid[0]
    print(json.dumps(dict(scenario=record["scenario_id"], center=center, sdc_id=record["sdc_id"],
                          ranks=record["ranks"][center], baseline=roster, deleted=roster[1], survivors=reduced,
                          physical_member_ids=metadata["member_track_ids"], target_count=int(a.target_mask.sum()),
                          native_history=HISTORY, supervision_steps=len(mask), valid_label_count=int(mask.sum()),
                          score_horizons_valid=mask[[29,49]].tolist(),
                          device=args.device, gpu=torch.cuda.get_device_name() if args.device=="cuda" else None,
                          peak_allocated=torch.cuda.max_memory_allocated() if args.device=="cuda" else None,
                          scene_build_seconds=t1-t0, train_example_seconds=t3-t2, output_shapes=outputs,
                          finite_gradient_parameters=len(grads), losses={k:float(v.detach()) for k,v in parts.items()})))


if __name__ == "__main__":
    main()

