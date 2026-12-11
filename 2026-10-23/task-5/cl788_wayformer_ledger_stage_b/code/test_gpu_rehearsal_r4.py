"""Synthetic controls for the r4 GPU admission and 10% training guard."""
import argparse
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock, patch

import gpu_rehearsal_r4 as g

ROOT = None
LISTING = '\n'.join((
    f'GPU 0: NVIDIA A100 (UUID: {g.MIG_PARENT})',
    f' MIG 7g.40gb Device 0: (UUID: {g.MIG_UUID})',
    f'GPU 1: NVIDIA A100 (UUID: {g.TRAIN_UUID})',
))
TRAIN_PID = 101

def append_rows(path, first, n, seconds):
    with path.open('ab') as stream:
        for i in range(first, first+n):
            stream.write((json.dumps(dict(epoch=83, batch_idx=i, batch_s=seconds))+'\n').encode())

class Tests(unittest.TestCase):
    def test_gpu_admission_and_scope(self):
        self.assertEqual(g.gpu0_admission(LISTING, f'{g.TRAIN_UUID}, {TRAIN_PID}', g.MIG_UUID),
                         [dict(uuid=g.TRAIN_UUID, pid=TRAIN_PID)])
        with self.assertRaisesRegex(ValueError, 'occupied'):
            g.gpu0_admission(LISTING, f'{g.MIG_PARENT}, 44', g.MIG_UUID)
        with self.assertRaisesRegex(ValueError, 'identity'):
            g.gpu0_admission(LISTING, '', g.TRAIN_UUID)
        print('P1 same MIG with trainer on GPU 1 accepted; foreign GPU 0 PID and wrong UUID refused', flush=True)

    def test_new_rows_and_10_percent_boundary(self):
        path = ROOT / 'timing.jsonl'
        append_rows(path, 0, 63, .4)
        st = path.stat()
        identity = st.st_dev, st.st_ino
        head = g.timing_window(path, identity)
        self.assertEqual((head['rows'], head['median_batch_s']), (60, .4))
        append_rows(path, 63, 5, .46)
        with path.open('ab') as stream:
            stream.write(b'{"epoch":')
        live = g.timing_window(path, identity, head['end_offset'])
        self.assertEqual((live['rows'], live['median_batch_s']), (5, .46))
        self.assertTrue(g.guard_decision(head, live)[1])
        self.assertFalse(g.guard_decision({'median_batch_s':10}, {'median_batch_s':11})[1])
        with self.assertRaisesRegex(ValueError, 'source changed'):
            g.timing_window(path, (st.st_dev, st.st_ino+1), head['end_offset'])
        print('P2 complete-row median: 0.400 before, 0.460 after, stop above 10%; equality allowed', flush=True)

    def test_trigger_targets_the_evaluation(self):
        watch = g.GPURehearsal('formal', dict(destination=str(ROOT/'forward'), training_watch=dict(gpu_receipt=str(ROOT/'gpu.json'))))
        watch.done = Mock()
        watch.done.wait.return_value = False
        watch.observed = Mock(return_value=True)
        watch.abort = Mock()
        watch.monitor()
        watch.abort.assert_called_once()
        self.assertIn('110%', watch.abort.call_args[0][0])
        print('P3 guard uses its own evaluation abort, with no trainer action', flush=True)

    def test_byte_scope_and_adapter_metrics(self):
        code = Path(__file__).resolve().parent
        old = (code/'run_stage_b_r3.py').read_text(encoding='utf-8')
        new = (code/'run_stage_b_r4.py').read_text(encoding='utf-8')
        start = "    elif op in ('model_check', 'formal', 'certificate'):\n"
        end = "    elif op == 'compare':\n"
        self.assertEqual(old.split(start, 1)[0], new.split(start, 1)[0])
        self.assertEqual(old.split(end, 1)[1], new.split(end, 1)[1])
        self.assertIn("permits GPU evaluation on the four signed windows", new)
        self.assertNotIn("GPU work waits until the training run finishes", new)
        adapter = Mock()
        expected = object()
        adapter.forward.return_value = expected
        obj = Mock()
        obj.forwards = []
        with patch('torch.cuda.synchronize'), patch('torch.cuda.reset_peak_memory_stats'), \
             patch('torch.cuda.max_memory_allocated', return_value=700), \
             patch('torch.cuda.max_memory_reserved', return_value=900):
            measured = g.MeasuredAdapter(adapter, obj)
            self.assertIs(measured.forward({'obj_trajs': [1, 2, 3]}), expected)
        metrics, = obj.forwards
        self.assertEqual((metrics['actions'], metrics['peak_allocated_bytes'], metrics['peak_reserved_bytes']), (3, 700, 900))
        print('P4 non-GPU branches match; measured adapter preserves output identity and records 3 rows', flush=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, required=True)
    ROOT = parser.parse_args().out
    ROOT.mkdir()
    unittest.main(argv=[sys.argv[0]], verbosity=2)
