"""Subprocess helper for test_p5_window_counts.py: run the REAL bound UniTraj base_dataset (c190bd89) preprocess ->
process on given scene files (AutoBot instance from the deployed dev_filter_confirm.native_instance, writer CONFIG of
W 74afc0e0), capture the obj_trajs_past argument of get_agent_data and evaluate base_dataset L601 on it:
  valid_past_mask = np.logical_not(obj_trajs_past[:, :, -1].sum(axis=-1) == 0)
Prints JSON per scene: centre ids (S), L601 count, per-centre number of occupied agent slots in the output.
argv: <stubs> <unitraj_root> <e_dir> <deploy_dir> <scene.pkl>..."""
import copy
import json
import pickle
import sys

import numpy as np

sys.dont_write_bytecode = True
stubs, unitraj_root, e_dir, deploy = sys.argv[1:5]
sys.path[:0] = [stubs, deploy]
import dev_filter_confirm as DF  # noqa: E402

ds, _ = DF.native_instance({'unitraj_root': unitraj_root,
                            'unitraj_source_sha256': {
                                'unitraj/datasets/base_dataset.py': DF.BASE_SHA,
                                'unitraj/datasets/autobot_dataset.py': '620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41'},
                            'e_dir': e_dir,
                            'writer_sha256': '74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c'})
captured = {}
original = type(ds).get_agent_data


def wrapped(self, center_objects, obj_trajs_past, obj_trajs_future, track_index_to_predict, sdc_track_index, timestamps, obj_types):
    captured['l601'] = int(np.logical_not(obj_trajs_past[:, :, -1].sum(axis=-1) == 0).sum())
    captured['num_objects'] = int(obj_trajs_past.shape[0])
    captured['past_frames'] = int(obj_trajs_past.shape[1])
    return original(self, center_objects, obj_trajs_past, obj_trajs_future, track_index_to_predict, sdc_track_index,
                    timestamps, obj_types)


ds.get_agent_data = wrapped.__get__(ds)
out = []
for path in sys.argv[5:]:
    with open(path, 'rb') as f:
        scene = pickle.load(f)
    captured.clear()
    internal = ds.preprocess(copy.deepcopy(scene))
    row = {'path': path, 'scenario_id': str(scene['metadata']['scenario_id']), 'preprocess_none': internal is None}
    if internal is not None:
        ids = list(internal['track_infos']['object_id'])
        ret = ds.process(internal)
        centres = [str(x) for x in (ret['center_objects_id'] if isinstance(ret, dict) else [r['center_objects_id'] for r in ret])]
        mask = ret['obj_trajs_mask'] if isinstance(ret, dict) else np.stack([r['obj_trajs_mask'] for r in ret])
        occupied = [int((np.asarray(m).sum(axis=-1) > 0).sum()) for m in mask]
        row.update({'centres': centres, 'l601_count': captured.get('l601'), 'num_objects': captured.get('num_objects'),
                    'past_frames': captured.get('past_frames'), 'occupied_slots': occupied,
                    'max_num_agents': int(ds.config['max_num_agents']), 'object_ids': [str(i) for i in ids]})
    out.append(row)
print(json.dumps(out))
