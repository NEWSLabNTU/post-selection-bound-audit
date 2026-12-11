"""Measure one authorized supervised update and a baseline/deletion pair."""
import argparse
import hashlib
import json
from pathlib import Path
import random
import struct
import sys
import time

root = Path(__file__).resolve().parent
formal = root/"densetnt/formal"
sys.path[:0] = [str(formal/"native"), str(formal), str(root/"shared")]
import numpy as np
import torch
import yaml
from google.protobuf import descriptor_pb2, descriptor_pool, message_factory
from modeling.vectornet import VectorNet
from scenario_to_m2i import vector_input
from womd_roster import ranked_track_ids
import utils

pool = descriptor_pool.DescriptorPool()
for dep in descriptor_pb2.FileDescriptorSet.FromString((root/"scenario_descriptor_set.pb").read_bytes()).file:
    pool.Add(dep)
Scenario = message_factory.GetMessageClass(pool.FindMessageTypeByName("waymo.open_dataset.Scenario"))
scene = Scenario.FromString((root/"matched_training_scenario.pb").read_bytes())
meta = json.loads((root/"matched_training_member.json").read_bytes())
assert scene.scenario_id == meta["scenario_id"]
ids = ranked_track_ids(scene, meta["center_id"])[:32]
parser = argparse.ArgumentParser()
utils.add_argument(parser)
args = parser.parse_args(["--waymo", "--do_train", "--future_frame_num", "60",
                          "--agent_type", "vehicle", "--nms_threshold", "7.2"])
for key, value in yaml.safe_load((formal/"densetnt.yaml").read_text()).items():
    setattr(args, key, value)
args.other_params = dict.fromkeys(args.other_params, True)
args.log_dir = str(root)
utils.args = args
device = torch.device("cuda:0")
random.seed(20261006)
np.random.seed(20261006)
torch.manual_seed(20261006)
model = VectorNet(args).to(device)
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
start = time.perf_counter()
ex = vector_input(scene, ids, 20, 60, args, with_train_labels=True)
center_rows = ex["matrix"][ex["polyline_spans"][0]]
print("INPUT", scene.scenario_id, ids, "matrix", ex["matrix"].shape, "valid", ex["labels_is_valid"].sum(),
      "history_slots", np.where(center_rows[:,31:41].any(axis=0))[0].tolist(),
      np.where(center_rows[:,60:70].any(axis=0))[0].tolist(), "actor_type_columns",
      np.where(center_rows[:,50:55].any(axis=0))[0].tolist(), "seconds", time.perf_counter()-start, flush=True)
torch.cuda.synchronize()
torch.cuda.reset_peak_memory_stats()
start = time.perf_counter()
loss, _, _ = model([ex], device)
loss.backward()
grads = [p for p in model.parameters() if p.grad is not None]
assert torch.isfinite(loss) and all(p.grad.isfinite().all().item() for p in grads)
parameter = next(p for p in grads if p.grad.abs().max().item()>0)
before = parameter.detach().clone()
optimizer.step()
torch.cuda.synchronize()
elapsed = time.perf_counter()-start
delta = (before-parameter.detach()).abs().max().item()
assert delta > 0
print("UPDATE", json.dumps(dict(gpu=torch.cuda.get_device_name(), torch=torch.__version__,
      loss=loss.item(), finite_grads=len(grads), max_parameter_delta=delta, seconds=elapsed,
      peak_alloc_bytes=torch.cuda.max_memory_allocated(), peak_reserved_bytes=torch.cuda.max_memory_reserved())), flush=True)
optimizer.zero_grad(set_to_none=True)

# Read the first real endpoint-valid, partially observed member if found near the beginning of the same shard.
case = Path("/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/shards/00008.json")
raw = Path("/home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202/training/training.tfrecord-00008-of-01000")
if case.is_file():
    selected = {(str(s),str(i)) for s,i in json.loads(case.read_bytes())["selected_ids"]}
    partial = None
    with raw.open("rb") as stream:
        for i in range(20):
            header = stream.read(12)
            if not header:
                break
            length, _ = struct.unpack("<QI",header)
            current = Scenario.FromString(stream.read(length))
            stream.read(4)
            for track in current.tracks:
                if (current.scenario_id, str(track.id)) not in selected or not track.states[80].valid:
                    continue
                count = sum(x.valid for x in track.states[21:81])
                if 0 < count < 60:
                    partial = (current,track.id,count)
                    break
            if partial:
                break
    if partial:
        current, track_id, count = partial
        sample = vector_input(current, ranked_track_ids(current,track_id)[:32],20,60,args,True)
        with torch.no_grad():
            value, _, _ = model([sample],device)
        assert torch.isfinite(value) and int(sample["labels_is_valid"].sum())==count
        print("PARTIAL",current.scenario_id,track_id,count,"endpoint_valid",bool(sample["labels_is_valid"][-1]),"loss",value.item(),flush=True)
    else:
        print("PARTIAL unavailable in bounded prefix",flush=True)

args.do_train, args.do_eval = False, True
model.eval()
baseline=vector_input(scene,ids,20,60,args,False)
remaining=[ids[0]] + ids[2:]
deletion=vector_input(scene,remaining,20,60,args,False)
def map_rows(mapping):
    start=mapping["polyline_spans"][mapping["map_start_polyline_idx"]].start
    return mapping["matrix"][start:]
assert np.array_equal(map_rows(baseline),map_rows(deletion)) and np.array_equal(baseline["goals_2D"],deletion["goals_2D"])
with torch.no_grad():
    for label, mapping in (("baseline",baseline),("deletion",deletion)):
        tracks, scores, _ = model([mapping],device)
        assert tracks.shape==(1,6,60,2) and scores.shape==(1,6) and np.isfinite(tracks).all() and np.isfinite(scores).all()
        print("INFERENCE",label,tracks.shape,scores.shape,"roster",ids if label=="baseline" else remaining,flush=True)
