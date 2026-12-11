"""Count CausalAgents coverage by scenario_id only."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path('/mnt/evo/thsxw/womd_eval/formal_v1')
PROTO = Path('/home/thsxw/cl131/cl196_womd_stage0/compiled_proto')
assert hashlib.sha256((PROTO/'causal_labels_pb2.py').read_bytes()).hexdigest() == (
    'fd2617b038c98cc35efff070d9aaae746831758e7f92d2d58947ddc05a7ac843'
)
sys.path.insert(0, str(PROTO))
import tensorflow as tf
from causal_labels_pb2 import CausalLabels


def scenario_ids(path):
    with path.open(encoding='utf-8') as stream:
        return {json.loads(line)['scenario_id'] for line in stream}


def main():
    tf.config.set_visible_devices([], 'GPU')
    assert not tf.config.list_physical_devices('GPU')
    before = scenario_ids(ROOT/'stage0/windows.jsonl')
    after = scenario_ids(ROOT/'cache/WINDOWS.jsonl')
    assert after <= before
    source = '/mnt/evo/thsxw/womd_probe/raw/causal_labels.tfrecord'
    labels = set()
    for raw in tf.data.TFRecordDataset(source).as_numpy_iterator():
        record = CausalLabels()
        record.ParseFromString(raw)
        assert record.scenario_id
        labels.add(record.scenario_id)
    with (ROOT/'ANNOTATION_COVERAGE.json').open('x') as stream:
        json.dump(dict(windows_with_annotation_before=len(labels & before),
                       windows_with_annotation_after=len(labels & after)), stream, indent=2)


if __name__ == '__main__':
    main()
