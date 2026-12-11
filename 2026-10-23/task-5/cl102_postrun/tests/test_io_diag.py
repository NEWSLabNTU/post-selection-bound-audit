"""Two tests, synthetic data only, in the tool's order: the sample pass first, the sequential read last.  The sample pass runs the rev10 route with rev10's test stand-ins: its "0.h5" is a pickle read by a
stand-in h5py, so a pass here says nothing about a real HDF5 read, real Lightning or the server's disk."""
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
DELIVERY = os.path.dirname(HERE)
REV10 = os.path.join(os.path.dirname(DELIVERY), 'cl98_server_test_d0_tools', 'cl99_formal', 'rev10')
for path in (DELIVERY, os.path.join(REV10, 'tests'), os.path.join(REV10, 'src')):
    if path not in sys.path:
        sys.path.insert(0, path)

import io_diag  # noqa: E402


class IoDiagTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.tmp.cleanup()

    def test_1_sample_pass_on_the_rev10_route_with_stand_ins(self):
        import fixture_factory as ff
        fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'), roots=2, samples=6, batch_size=4)
        path, sha = fx.write_config()
        rt, train_entry, values, cfg, read_root = io_diag.prepare(ff.ROOT, path, sha, 'test', 'syn-root-1', 'syn-root-0')
        self.assertEqual([r['root_id'] for r in values['train_roots']], ['syn-root-1'])
        self.assertEqual(read_root['root_id'], 'syn-root-0')
        self.assertEqual(os.environ['CUDA_VISIBLE_DEVICES'], '')
        out = io_diag.sample_pass(rt, train_entry, values, cfg, 0, [5, 0, 3, 2, 4])
        self.assertEqual((out['samples'], out['batches'], out['dataset_len']), (5, 2, 6))
        self.assertEqual([r['n'] for r in out['rows']], [4, 1])
        self.assertTrue(all(k.startswith('syn-root-1_sample-') for k in out['sample_keys']))
        self.assertGreaterEqual(out['h5_total_s'], 0)
        self.assertGreaterEqual(out['collate_total_s'], 0)

    def test_2_sequential_read_of_a_synthetic_h5(self):
        path = os.path.join(self.tmp.name, '0.h5')
        data = bytes(range(256)) * (3 * 4096) + b'\r\n\x1a' * 10  # 3 MiB plus bytes text mode would alter
        with open(path, 'wb') as fh:
            fh.write(data)
        part = io_diag.sequential_read(path, 2 << 20)
        self.assertEqual((part['file_bytes'], part['read_bytes'], part['whole_file']), (len(data), 2 << 20, False))
        whole = io_diag.sequential_read(path, 2 << 30)
        self.assertEqual((whole['read_bytes'], whole['whole_file']), (len(data), True))
        self.assertGreater(whole['mb_per_s'], 0)


if __name__ == '__main__':
    unittest.main()
