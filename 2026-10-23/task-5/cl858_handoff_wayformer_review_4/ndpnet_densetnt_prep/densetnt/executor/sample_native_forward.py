"""Exercise the candidate input bridge on the recovered, physical training Scenario."""
import argparse
import json
import random
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[3]
sys.path.insert(0, str(HERE / "m2i_src"))
sys.path.insert(0, str(HERE.parent.parent / "ndpnet/executor/graph_deps"))

import numpy as np
import torch
import yaml
from google.protobuf import descriptor_pb2, descriptor_pool, message_factory
from modeling.vectornet import VectorNet
import utils
from scenario_to_m2i import vector_input


def main():
    record = HERE / "records"
    meta = json.loads((record / "matched_training_member.json").read_bytes())
    pool = descriptor_pool.DescriptorPool()
    schema = descriptor_pb2.FileDescriptorSet.FromString((record / "scenario_descriptor_set.pb").read_bytes())
    for item in schema.file:
        pool.Add(item)
    cls = message_factory.GetMessageClass(pool.FindMessageTypeByName("waymo.open_dataset.Scenario"))
    scene = cls.FromString((record / "matched_training_scenario.pb").read_bytes())
    center = meta["center_id"]
    anchor, horizon = 20, 60
    tracks = {t.id: t for t in scene.tracks}
    state = tracks[center].states[anchor]
    neighbours = [t for t in scene.tracks if t.id != center and t.states[anchor].valid]
    neighbours.sort(key=lambda t: ((t.states[anchor].center_x - state.center_x) ** 2
                                   + (t.states[anchor].center_y - state.center_y) ** 2, t.id))
    ids = [center] + [t.id for t in neighbours[:31]]
    print("CASE", scene.scenario_id, "center", center, "sdc", meta["sdc_id"], "roster", ids, flush=True)
    parser = argparse.ArgumentParser()
    utils.add_argument(parser)
    args = parser.parse_args(["--waymo", "--do_train", "--future_frame_num", str(horizon),
                              "--agent_type", "vehicle", "--nms_threshold", "7.2"])
    source_config = T5 / "cl649_three_model_tech_survey/repos/M2I/configs/densetnt.yaml"
    for k, value in yaml.safe_load(source_config.read_text()).items():
        setattr(args, k, value)
    args.other_params = dict.fromkeys(args.other_params, True)
    args.log_dir = str(record / "sample_model_log")
    Path(args.log_dir).mkdir(exist_ok=True)
    utils.args = args
    random.seed(20261006)
    np.random.seed(20261006)
    torch.manual_seed(20261006)
    torch.set_num_threads(2)
    model = VectorNet(args)
    start = time.perf_counter()
    example = vector_input(scene, ids, anchor, horizon, args, with_train_labels=True)
    duration = time.perf_counter() - start
    print("MAPPING", json.dumps(dict(matrix=list(example["matrix"].shape),
          map_start=example["map_start_polyline_idx"], polylines=len(example["polyline_spans"]),
          goals=len(example["goals_2D"]), valid_steps=int(example["labels_is_valid"].sum()),
          matrix_bytes=example["matrix"].nbytes, adapter_seconds=duration)), flush=True)
    start = time.perf_counter()
    loss, _, _ = model([example], torch.device("cpu"))
    loss.backward()
    grad = [p.grad for p in model.parameters() if p.grad is not None]
    print("NATIVE_BACKWARD", json.dumps(dict(loss=loss.item(), gradients=len(grad),
          finite=all(torch.isfinite(g).all().item() for g in grad),
          elapsed_seconds=time.perf_counter()-start)), flush=True)
    model.zero_grad(set_to_none=True)
    args.do_train, args.do_eval = False, True
    model.eval()
    original = vector_input(scene, ids, anchor, horizon, args, with_train_labels=False)
    deleted_ids = [ids[0]] + ids[2:]
    deletion = vector_input(scene, deleted_ids, anchor, horizon, args, with_train_labels=False)
    def map_matrix(item):
        first = item["polyline_spans"][item["map_start_polyline_idx"]].start
        return item["matrix"][first:]
    with torch.no_grad():
        baseline_traj, baseline_scores, _ = model([original], torch.device("cpu"))
        deletion_traj, deletion_scores, _ = model([deletion], torch.device("cpu"))
    print("PAIRED_FORWARD", json.dumps(dict(deleted=ids[1], remaining_ids=deleted_ids,
          map_equal=np.array_equal(map_matrix(original), map_matrix(deletion)),
          goals_equal=np.array_equal(original["goals_2D"], deletion["goals_2D"]),
          baseline_shape=list(baseline_traj.shape), deletion_shape=list(deletion_traj.shape),
          scores_shape=list(baseline_scores.shape),
          finite=bool(np.isfinite(baseline_traj).all() and np.isfinite(deletion_traj).all()
                      and np.isfinite(baseline_scores).all() and np.isfinite(deletion_scores).all()))), flush=True)


if __name__ == "__main__":
    main()
