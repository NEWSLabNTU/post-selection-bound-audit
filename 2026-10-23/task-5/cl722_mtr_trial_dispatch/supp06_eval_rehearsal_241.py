"""Exercise the released history-only writer with generated arrays on 241."""

import json
import pickle
import sys
import types
from pathlib import Path

import numpy as np


def load_candidate(path):
    source = path.read_bytes().split(b"<<'SUPP06_WOMD_HISTORY_SOURCE'\n", 1)[1]
    source = source.split(b'\nSUPP06_WOMD_HISTORY_SOURCE\n', 1)[0] + b'\n'
    m = types.ModuleType('released_evaluation_candidate_rehearsal')
    exec(compile(source, m.__name__, 'exec'), m.__dict__)
    return m


class GuardedSample(dict):
    def __getitem__(self, key):
        if key.startswith('center_gt_') or 'future' in key:
            raise ValueError('Rehearsal opened a simulated future field')
        return super().__getitem__(key)


class SyntheticDataset:
    def preprocess(self, scene):
        assert not np.any(scene['tracks']['ego']['state']['position'][21:])
        assert np.all(scene['tracks']['ego']['state']['position'][:21] == 1)
        assert len(scene['dynamic_map_states']['light']['state']['signal']) == 21
        assert not any(scene['metadata']['ts'][21:]) and 'object_summary' not in scene['metadata']
        return scene

    def process(self, scene):
        return [GuardedSample(scenario_id='synthetic-window', center_objects_id='ego', center_objects_type='VEHICLE',
                              dataset_name='synthetic', obj_trajs=np.zeros((32, 21, 39), dtype=np.float32),
                              obj_trajs_mask=np.ones((32, 21), dtype=bool), track_index_to_predict=np.int64(0),
                              obj_trajs_pos=np.zeros((32, 21, 3), dtype=np.float32),
                              obj_trajs_last_pos=np.zeros((32, 3), dtype=np.float32),
                              center_objects_world=np.zeros((10,), dtype=np.float32),
                              map_center=np.zeros((3,), dtype=np.float32),
                              map_polylines=np.zeros((768, 20, 9), dtype=np.float32),
                              map_polylines_mask=np.ones((768, 20), dtype=bool),
                              map_polylines_center=np.zeros((768, 3), dtype=np.float32),
                              center_gt_trajs='synthetic forbidden field')]


def main():
    candidate, fixture = map(Path, sys.argv[1:])
    module = load_candidate(candidate)
    module.CONVERTED = fixture / 'synthetic_source'
    module.WINDOW_SHA = 'fixture-only'
    module.CONVERTED.mkdir()
    source = module.CONVERTED / 'synthetic.pkl'
    scene = {'tracks': {'ego': {'state': {'position': np.ones((81, 3))}}},
             'dynamic_map_states': {'light': {'state': {'signal': np.ones(81)}}},
             'metadata': {'ts': list(range(81)), 'object_summary': 'synthetic'}}
    source.write_bytes(pickle.dumps(scene))
    target = fixture / 'writer_output'
    target.mkdir()
    module.build(SyntheticDataset(), target, ['synthetic-window'], {'synthetic-window': (source, 'ego')})
    receipt = json.loads((target / 'eval_build_receipt.json').read_bytes())
    assert receipt['records'] == 1 and len(receipt['fields']) == 14
    module.history_only(scene)
    try:
        module.unique_prediction(SyntheticDataset(), scene, 'synthetic-window', 'different-center')
    except ValueError as exc:
        print('SUPP06_EVAL_SYNTHETIC_EXPECTED_REFUSAL', str(exc))
    else:
        raise ValueError('Synthetic center mismatch escaped the guard')
    print('SUPP06_EVAL_SYNTHETIC_PASS', module.WINDOW_SHA, 'one readback-verified fixture record and one center refusal')


if __name__ == '__main__':
    main()
