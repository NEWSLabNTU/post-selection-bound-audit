"""CL v0.98 rev9, T7 candidates: the real compare_runs, tpack_compare and resume binding at batch 64 and 128 with 805 samples, on the cpu machine with accelerator gpu named in the config.  Stand-ins: model, Lightning and data.  It shows the pieces fit at these batch sizes, not what a real allocator or a GPU does."""
import ast
import json
import math
import os
import struct
import unittest

import fixture_factory as ff
import compare_runs as cr
import entry_config as ec
import test_launcher_spec as ls
import tpack_compare
import train_entry

DECLARED = {'agent_mask_branches': ['synthetic-branch-a'], 'deterministic_op_paths': ['synthetic-path-a']}
SAMPLES = 805


class Base(unittest.TestCase):
    config = ls.ServerPhaseFlowTests.config
    launch = ls.ServerPhaseFlowTests.launch
    tearDown = ls.ServerPhaseFlowTests.tearDown

    def setUp(self):
        ls.ServerPhaseFlowTests.setUp(self)
        self.fx = ff.Fixture(os.path.join(self.project, 'fx805'), roots=1, samples=SAMPLES, shuffle=False)
        self.row_values = dict(self.row_values, devices=[0])
        rows = [dict(self.row_values, run_identity=n, output_dir=os.path.join(self.fx.base, n)) for n in ('whole', 'part', 'rest')]
        self.application = self.fx.application(rows, name='server_application.json')
        self.indices = ff.write_json(os.path.join(self.fx.base, 'indices805.json'), list(range(SAMPLES)))

    def run_config(self, name, epochs, batch, **over):
        segment = dict(self.fx.synthetic_values()['segment'], max_epochs=epochs, compare_checkpoint_epochs=[epochs], sample_indices_file=ff.binding(self.indices))
        return self.config(name, epochs, accelerator='gpu', devices=[0], train_batch_size=batch, exp_name='fixed', write_domain=self.fx.base, gpu_allocator_limit_mib=None, train_shuffle=False, float32_matmul_precision='medium', segment=segment, **over)

    def rows(self, report, name):
        return ls.lines(report['run_dir'], name)


class AtTheBatchSizes(Base):
    def check_batch(self, batch):
        code, a = self.launch('segment', *self.run_config('whole', 2, batch))
        self.assertEqual(code, 0, a)
        code, b = self.launch('segment', *self.run_config('part', 2, batch))
        self.assertEqual(code, 0, b)
        steps = self.rows(a, 'step_log_rank0.jsonl')
        per_epoch = math.ceil(SAMPLES / batch)
        self.assertEqual(len(steps), 2 * per_epoch)
        self.assertEqual([r['indices_count'] for r in steps if r['epoch'] == 2], [batch] * (per_epoch - 1) + [37])
        with open(os.path.join(a['run_dir'], 'coverage.json'), encoding='utf-8') as handle:
            self.assertEqual(json.load(handle)['tail_batch'], {'sizes': [37]})
        result = cr.compare_runs(a['run_dir'], b['run_dir'], a['lineage'], b['lineage'], [1, 2], DECLARED)
        self.assertEqual(result['differences'], [])
        self.assertTrue(result['identical'])
        return a

    def test_64_two_runs_compare_clean(self):
        self.check_batch(64)

    def test_128_two_runs_compare_clean(self):
        self.check_batch(128)

    def test_part_and_rest_equal_the_whole_from_epoch_2(self):
        code, whole = self.launch('segment', *self.run_config('whole', 2, 64))
        self.assertEqual(code, 0, whole)
        code, part = self.launch('segment', *self.run_config('part', 1, 64))
        self.assertEqual(code, 0, part)
        origin = train_entry.lineage_check.checkpoints(train_entry.lineage_check.load_lines(part['lineage']))[-1]
        values = self.fx.resume_values([('part', os.path.dirname(part['lineage']))])
        code, rest = self.launch('resume', *self.run_config('rest', 2, 64, **values), '--resume-checkpoint', origin['checkpoint_path'], '--resume-sha256', origin['checkpoint_sha256'], '--resume-run-id', origin['run_id'], '--resume-root-id', 'part')
        self.assertEqual(code, 0, rest)
        roots = [{'root_id': name, 'path': os.path.dirname(r['lineage']), 'lineage_sha256': train_entry.lineage_check.sha256_file(r['lineage'])} for name, r in (('part', part), ('rest', rest))]
        differences = tpack_compare.compare_resume({'run_a': whole['run_dir'], 'run_b': rest['run_dir'], 'lineage_a': whole['lineage'], 'lineage_b': rest['lineage'], 'from_epoch': 2, 'final_epoch': 2, 'root_b': 'rest', 'bound_roots': roots})
        self.assertEqual(differences, [])

    def test_another_batch_cannot_resume_the_part(self):
        code, part = self.launch('segment', *self.run_config('part', 1, 64))
        self.assertEqual(code, 0, part)
        origin = train_entry.lineage_check.checkpoints(train_entry.lineage_check.load_lines(part['lineage']))[-1]
        values = self.fx.resume_values([('part', os.path.dirname(part['lineage']))])
        code, rest = self.launch('resume', *self.run_config('rest', 2, 128, **values), '--resume-checkpoint', origin['checkpoint_path'], '--resume-sha256', origin['checkpoint_sha256'], '--resume-run-id', origin['run_id'], '--resume-root-id', 'part')
        self.assertEqual(code, train_entry.EXIT_RESUME, rest)
        self.assertIn('binding_config_sha256 differs', str(rest))

    def test_timing_is_a_file_of_its_own_and_outside_the_compared_rows(self):
        a = self.check_batch(64)
        timing = self.rows(a, 'timing_rank0.jsonl')
        steps = self.rows(a, 'step_log_rank0.jsonl')
        self.assertEqual([(r['epoch'], r['batch_idx']) for r in timing], [(r['epoch'], r['batch_idx']) for r in steps])
        self.assertTrue(all(r['batch_s'] >= 0 and r['before_batch_s'] >= 0 for r in timing))
        self.assertEqual(sum(r['samples'] for r in timing if r['epoch'] == 2), SAMPLES)
        self.assertFalse(any(k in steps[0] for k in ('batch_s', 'before_batch_s', 'end_s')))

    def test_the_peaks_are_recorded_with_no_limit(self):
        a = self.check_batch(128)
        kinds = [r['kind'] for r in self.rows(a, 'run_events.jsonl')]
        self.assertEqual(kinds.count('gpu_memory_peak'), 1)
        self.assertEqual(kinds.count('gpu_allocator_limit'), 0)


JOB_SCRIPT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'job_t7.py')


def job_readers():
    """The job's own readers, from its text: a stand-in writer must not hide a field the real entry names differently."""
    with open(JOB_SCRIPT, encoding='utf-8') as handle:
        tree = ast.parse(handle.read())
    names = ('jsonl_of', 'run_events', 'run_checks', 'gpu_memory_record', 'second_epoch_timing', 'measure', 'lineage_rows', 'origin_row')
    ns = {'PAYLOAD': {'samples': SAMPLES}, 'json': json, 'math': math, 'struct': struct, 'Refused': ValueError}
    exec(compile(ast.Module([n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names], []), 'job_readers', 'exec'), ns)
    return ns


class TheJobReadsWhatTheEntryWrites(Base):
    def setUp(self):
        if not os.path.exists(JOB_SCRIPT):
            self.skipTest('a mutation copy of the entry: the job script is not beside it')
        super().setUp()
        self.job = job_readers()

    def check_batch(self, batch):
        code, report = self.launch('segment', *self.run_config('whole', 2, batch))
        self.assertEqual(code, 0, report)
        for key in ('run_dir', 'lineage', 'root_id', 'status'):
            self.assertIn(key, report)
        self.assertEqual(self.job['run_checks']({'epochs': 2}, {}, report, batch), [])
        record, problem = self.job['gpu_memory_record'](report)
        self.assertIsNone(problem, record)
        self.assertEqual(self.job['second_epoch_timing'](report)[1], [])
        measured = self.job['measure'](report, [], {'epochs': 2})
        self.assertEqual((measured['window'], measured['samples']), ('epoch 2', SAMPLES))
        self.assertGreater(measured['samples_per_s'], 0)

    def test_at_64(self):
        self.check_batch(64)

    def test_at_128(self):
        self.check_batch(128)

    def test_the_resume_rows_are_where_the_job_looks(self):
        code, part = self.launch('segment', *self.run_config('part', 1, 64))
        self.assertEqual(code, 0, part)
        self.assertEqual(self.job['measure'](part, [], {'epochs': 1})['second_epoch_measure'], 'not_applicable')
        row = self.job['origin_row']({'lineage': part['lineage']}, 1)
        self.assertTrue(os.path.exists(row['checkpoint_path']))
        self.assertTrue(row['checkpoint_sha256'] and row['run_id'])

    def test_the_rest_passes_the_job_checks_from_epoch_2(self):
        code, part = self.launch('segment', *self.run_config('part', 1, 128))
        self.assertEqual(code, 0, part)
        origin = train_entry.lineage_check.checkpoints(train_entry.lineage_check.load_lines(part['lineage']))[-1]
        values = self.fx.resume_values([('part', os.path.dirname(part['lineage']))])
        code, rest = self.launch('resume', *self.run_config('rest', 2, 128, **values), '--resume-checkpoint', origin['checkpoint_path'], '--resume-sha256', origin['checkpoint_sha256'], '--resume-run-id', origin['run_id'], '--resume-root-id', 'part')
        self.assertEqual(code, 0, rest)
        self.assertEqual(self.job['run_checks']({'epochs': 2}, {'parent': 'part'}, rest, 128), [])
        self.assertEqual(self.job['second_epoch_timing'](rest)[1], [])


class BatchRule(unittest.TestCase):
    def problems(self, **over):
        values = dict({'run_phase': 'server_test', 'accelerator': 'gpu', 'devices': [0], 'train_batch_size': 64, 'accumulate_grad_batches': 1, 'lr_scale_with_batch': False, 'segment': {}, 'gpu_allocator_limit_mib': None}, **over)
        try:
            ec.check_flow(values, 'segment', 'segment')
        except ec.ConfigRefused as exc:
            return exc.problems
        return []

    def test_gpu_takes_1_64_and_128_and_nothing_else(self):
        for batch in (1, 64, 128):
            self.assertEqual(self.problems(train_batch_size=batch), [], batch)
        for batch in (2, 32, 63, 65, 127, 256, None, '64'):
            self.assertTrue(self.problems(train_batch_size=batch), batch)

    def test_cpu_still_takes_only_1(self):
        self.assertEqual(self.problems(accelerator='cpu', devices=1, train_batch_size=1), [])
        for batch in (64, 128):
            self.assertTrue(self.problems(accelerator='cpu', devices=1, train_batch_size=batch), batch)

    def test_accumulation_is_still_held_at_1(self):
        self.assertTrue(self.problems(accumulate_grad_batches=2))

    def test_scaling_is_still_refused(self):
        self.assertTrue(self.problems(lr_scale_with_batch=True))


class CpuUnchanged(Base):
    def test_no_timing_file_on_cpu(self):
        fx = ff.Fixture(os.path.join(self.project, 'fxcpu'))
        path, sha = fx.write_config()
        from test_flow_standin import run
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertEqual(code, 0, payload)
        self.assertFalse(os.path.exists(os.path.join(payload['run_dir'], 'timing_rank0.jsonl')))
        self.assertNotIn('gpu_memory_peak', [r['kind'] for r in ls.lines(payload['run_dir'], 'run_events.jsonl')])


if __name__ == '__main__':
    unittest.main()
