"""CL v0.99 rev10: the formal branch and the controlled stop (RULINGS_2026-11-02_1423 part one).  The four targeted cases the ruling
names, the formal refusals, the server_test branch held to rev9's values, workers 0 and >0, and the T8 data path.  Stand-ins for
Lightning, the model and the data, as in every rev9 flow test: no real Lightning, no GPU, no real 20 roots, no 100-epoch timing.
The non-test cases run the real launcher and the bound ledger's semantics on loopback (test_launcher_spec.ServerPhaseFlowTests)."""
import copy
import importlib.util
import json
import os
import sys
import threading
import time
import unittest
from unittest import mock

import fixture_factory as ff
import entry_checkpoint as ck
import entry_config as ec
import entry_stop
import lineage_check as lc
import test_flow_standin as fs
import test_launcher_spec as ls
import train_entry

REV9_SRC = os.path.join(os.path.dirname(os.path.dirname(ff.DELIVERY)), 'tpack_t7r1', 'rev9', 'src')
TARGET = ec.FIXED_MAX_EPOCHS
REV11_NEUTRAL = {'data_order_seed': 20261006, 'h5_path_map': None, 'local_budget': None, 'gpu_bus_id': None}  # CL117: the fixture's rev10-path values
REV11_NEUTRAL['cpu_numerics_env'] = None  # CL123 rev12: the one new field, at the value that keeps the rev11 path


def without_rev11(values):
    return {k: v for k, v in values.items() if k not in REV11_NEUTRAL}


def load_rev9(name):
    spec = importlib.util.spec_from_file_location('rev9_' + name, os.path.join(REV9_SRC, name + '.py'))
    module = importlib.util.module_from_spec(spec)
    saved = sys.modules.get('entry_env')
    spec.loader.exec_module(module)
    if saved is not None:
        sys.modules['entry_env'] = saved
    return module


def lines(path):
    with open(path, encoding='utf-8') as handle:
        return [json.loads(x) for x in handle if x.strip()]


def request_bytes(identity, **over):
    doc = {'schema': entry_stop.SCHEMA, 'run_identity': identity['run_identity'], 'run_id': identity['run_id'],
           'branch_id': identity['branch_id'], 'request_id': 'stop-0001'}
    doc.update(over)
    return json.dumps(doc, sort_keys=True).encode('utf-8')


def write_file(path, data):
    with open(path, 'xb') as handle:
        handle.write(data)


def watch_budget(values):
    runs = os.path.join(values['output_dir'], 'runs')
    return os.path.join(runs, os.listdir(runs)[0], 'budget_log.jsonl')


class TestModeBase(fs.FlowBase):
    """Test mode, formal branch: deterministic placement of a request through a wrapper on the one read point."""

    def formal(self, *, at=None, content=None, workers=0, env=None, overrides=None, output_name='out'):
        path, sha, values = self.fx.write_formal_branch_config(output_name=output_name, workers=workers, overrides=overrides)
        control = values['controlled_stop']['control_path']
        real = entry_stop.StopWatch.at_epoch_boundary
        seen = []

        def wrapped(watch, epoch):
            lineage = os.path.join(values['output_dir'], lc.LINEAGE_FILE)
            published = [r['epoch'] for r in lc.checkpoints(lc.load_lines(lineage))]
            budget = [json.loads(x) for x in open(watch_budget(values), encoding='utf-8')]
            self.assertEqual(published[-1:], [epoch], 'the read comes after the lineage line of this epoch')
            self.assertTrue([r for r in budget if r.get('event') == 'post_complete' and r.get('epoch') == epoch], 'and after its accounting')
            seen.append(epoch)
            if at is not None and epoch == at and not os.path.lexists(control):
                write_file(control, content(watch.identity) if content else request_bytes(watch.identity))
            return real(watch, epoch)

        with mock.patch.object(entry_stop.StopWatch, 'at_epoch_boundary', wrapped):
            code, payload = fs.run(path, sha, env=env)
        return code, payload, values, seen


class FourTargetedCases(TestModeBase):
    """14:23 part one: no request completes normally; an effective request stops at a complete epoch boundary; an old or wrong-identity
    request does not take effect; an early end without a request is not reported as finished."""

    def test_no_request_finishes_at_the_target(self):
        code, payload, values, seen = self.formal()
        self.assertEqual(code, 0, payload)
        self.assertEqual(payload['status'], 'finished')
        self.assertEqual(payload['completed_epochs'], TARGET)
        self.assertEqual(seen, list(range(1, TARGET + 1)), 'read once per published epoch, nowhere else')
        rows = lc.checkpoints(lc.load_lines(payload['lineage']))
        self.assertEqual([r['epoch'] for r in rows], list(range(1, TARGET + 1)), 'one checkpoint per epoch, all 100 kept')
        record = json.load(open(os.path.join(payload['run_dir'], 'run_end_record.json'), encoding='utf-8'))
        self.assertEqual((record['terminal_state'], record['completed_epochs'], record['target_epochs']), ('finished', TARGET, TARGET))
        self.assertEqual(record['last_complete_checkpoint']['checkpoint_sha256'], rows[-1]['checkpoint_sha256'])
        self.assertIn('COMMITTED is ledger billing', record['notice'])
        self.assertEqual(payload['settlement'], {'state': 'FIXTURE_COMMITTED'})
        self.assertFalse(os.path.lexists(values['controlled_stop']['control_path']), 'the entry writes no request')

    def test_effective_request_stops_at_a_complete_epoch_boundary(self):
        code, payload, values, seen = self.formal(at=3)
        self.assertEqual(code, train_entry.EXIT_CONTROLLED_STOP, payload)
        self.assertEqual(payload['status'], 'controlled_stopped')
        self.assertEqual(payload['completed_epochs'], 3)
        self.assertEqual(seen, [1, 2, 3])
        rows = lc.checkpoints(lc.load_lines(payload['lineage']))
        self.assertEqual([r['epoch'] for r in rows], [1, 2, 3])
        self.assertEqual(payload['last_complete_checkpoint']['checkpoint_sha256'], rows[-1]['checkpoint_sha256'])
        self.assertEqual(lc.sha256_file(rows[-1]['checkpoint_path']), rows[-1]['checkpoint_sha256'])
        accepted = fs.events(payload['run_dir'], 'controlled_stop_accepted')
        self.assertEqual(len(accepted), 1)
        self.assertEqual((accepted[0]['epoch'], accepted[0]['request_id']), (3, 'stop-0001'))
        self.assertEqual(accepted[0]['content_sha256'], lc.sha256_file(values['controlled_stop']['control_path']))
        budget = lines(os.path.join(payload['run_dir'], 'budget_log.jsonl'))
        self.assertTrue([r for r in budget if r.get('event') == 'post_complete' and r.get('epoch') == 3], 'accounting of epoch 3 came before the read')
        steps = lines(os.path.join(payload['run_dir'], 'step_log_rank0.jsonl'))
        self.assertEqual(sorted({r['epoch'] for r in steps}), [1, 2, 3], 'no batch of epoch 4 ran')
        record = json.load(open(os.path.join(payload['run_dir'], 'run_end_record.json'), encoding='utf-8'))
        self.assertEqual((record['terminal_state'], record['completed_epochs'], record['target_epochs']), ('controlled_stopped', 3, TARGET))
        self.assertIn('planned early interruption', record['notice'])
        self.assertIn('grants no resume', record['notice'])
        self.assertEqual(payload['settlement'], {'state': 'FIXTURE_COMMITTED'}, 'integrity holds: billing settles as usual')
        self.assertTrue(os.path.exists(values['controlled_stop']['control_path']), 'the entry never removes the request')

    def test_request_arriving_mid_epoch_takes_effect_only_at_the_boundary(self):
        path, sha, values = self.fx.write_formal_branch_config()
        control = values['controlled_stop']['control_path']
        real_record = train_entry.entry_samples.ExposureRecorder.record
        holder = {}
        real_init = entry_stop.StopWatch.__init__

        def init(watch, *a, **kw):
            real_init(watch, *a, **kw)
            holder['watch'] = watch

        def record(recorder, epoch, batch_idx, global_step, indices):
            if (epoch, batch_idx) == (2, 1):
                write_file(control, request_bytes(holder['watch'].identity))
            return real_record(recorder, epoch, batch_idx, global_step, indices)

        with mock.patch.object(entry_stop.StopWatch, '__init__', init), mock.patch.object(train_entry.entry_samples.ExposureRecorder, 'record', record):
            code, payload = fs.run(path, sha)
        self.assertEqual(code, train_entry.EXIT_CONTROLLED_STOP, payload)
        self.assertEqual(payload['completed_epochs'], 2)
        steps = lines(os.path.join(payload['run_dir'], 'step_log_rank0.jsonl'))
        self.assertEqual([r['batch_idx'] for r in steps if r['epoch'] == 2], [0, 1, 2], 'epoch 2 ran to its end')
        self.assertEqual(sorted({r['epoch'] for r in steps}), [1, 2])

    def test_wrong_identity_requests_do_not_take_effect(self):
        cases = {'run_id': lambda i: request_bytes(i, run_id='0' * 32), 'branch_id': lambda i: request_bytes(i, branch_id='b' + '0' * 16),
                 'old_identity': lambda i: request_bytes(i, run_identity='an-earlier-run'), 'schema': lambda i: request_bytes(i, schema='cl99-stop-request-v0'),
                 'request_id': lambda i: request_bytes(i, request_id='../x'), 'extra_key': lambda i: request_bytes(i, note='x'),
                 'not_json': lambda i: b'stop', 'too_big': lambda i: request_bytes(i, request_id='x' * 10).ljust(entry_stop.MAX_BYTES + 1, b' ')}
        for name, content in cases.items():
            with self.subTest(name):
                code, payload, values, seen = self.formal(at=2, content=content, output_name='out_' + name)
                self.assertEqual(code, 0, payload)
                self.assertEqual(payload['status'], 'finished')
                self.assertEqual(payload['completed_epochs'], TARGET)
                ignored = fs.events(payload['run_dir'], 'controlled_stop_seen')
                self.assertEqual(len(ignored), 1, 'logged once, not once per epoch')
                self.assertIs(ignored[0]['effective'], False)
                self.assertTrue(ignored[0]['problems'])
                self.assertEqual(fs.events(payload['run_dir'], 'controlled_stop_accepted'), [])
                os.remove(values['controlled_stop']['control_path'])  # the test's own file; the entry removes nothing

    def test_request_present_at_start_refuses_the_start(self):
        path, sha, values = self.fx.write_formal_branch_config()
        write_file(values['controlled_stop']['control_path'], b'{}')
        code, payload = fs.run(path, sha)
        self.assertEqual(code, train_entry.EXIT_CONFIG, payload)
        self.assertIn('already at', payload['refused'])
        self.assertFalse(os.path.lexists(values['output_dir']), 'refused before the reservation and the root')

    def test_early_return_without_a_request_is_a_failure(self):
        code, payload, values, seen = self.formal(env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '3'})
        self.assertEqual(code, train_entry.EXIT_EARLY_RETURN, payload)
        self.assertNotIn('status', payload)
        self.assertIn('without an effective stop request', payload['failed'])
        self.assertEqual(payload['settlement'], {'state': 'FIXTURE_HELD'})
        run_dir = [os.path.join(values['output_dir'], 'runs', d) for d in os.listdir(os.path.join(values['output_dir'], 'runs'))][0]
        self.assertFalse(os.path.exists(os.path.join(run_dir, 'run_end_record.json')))
        failed = fs.events(run_dir, 'run_failed')
        self.assertEqual((failed[0]['type'], failed[0]['completed_epochs'], failed[0]['last_complete_checkpoint']['epoch']), ('EarlyReturn', 3, 3))

    def test_trainer_ignoring_an_accepted_stop_fails(self):
        with self.assertRaises(RuntimeError) as caught:
            self.formal(at=2, env={'CL99_STANDIN_IGNORE_SHOULD_STOP': '1'})
        self.assertIn('after an accepted stop request', str(caught.exception))
        self.assertEqual(caught.exception.settlement, {'state': 'FIXTURE_HELD'})

    def test_formal_application_row_mismatch_refused_before_the_root(self):
        path, sha, values = self.fx.write_formal_branch_config(output_name='rowmis')
        with open(values['formal_run_application']['path'], encoding='utf-8') as handle:
            app = json.load(handle)
        app['runs'][0]['budget_log_reserve_bytes'] += 1
        ff.write_json(values['formal_run_application']['path'], app)
        with open(path, encoding='utf-8') as handle:
            doc = json.load(handle)
        doc['synthetic_test_values']['formal_run_application'] = ff.binding(values['formal_run_application']['path'])
        ff.write_json(path, doc)
        code, payload = fs.run(path, ff.sha_file(path))
        self.assertEqual(code, train_entry.EXIT_BUDGET, payload)
        self.assertIn('budget_log_reserve_bytes', payload['stopped'])
        self.assertFalse(os.path.lexists(values['output_dir']), 'refused before the reservation and the root')

    def test_request_seen_at_the_target_changes_nothing(self):
        code, payload, values, seen = self.formal(at=TARGET)
        self.assertEqual(code, 0, payload)
        self.assertEqual(payload['status'], 'finished')
        self.assertIs(fs.events(payload['run_dir'], 'controlled_stop_seen')[0]['effective'], False)


@unittest.skipIf(os.name == 'nt' and not hasattr(os, 'symlink'), 'no links here')
class RequestFileForm(unittest.TestCase):
    def setUp(self):
        import tempfile
        self.tmp = tempfile.TemporaryDirectory(prefix='cl99stop')
        self.addCleanup(self.tmp.cleanup)
        self.path = os.path.join(self.tmp.name, 'stop_request.json')
        self.identity = {'run_identity': 'r', 'run_id': 'a' * 32, 'branch_id': 'b' + 'a' * 16}

    def test_symlink_is_refused(self):
        target = os.path.join(self.tmp.name, 'real.json')
        write_file(target, request_bytes(self.identity))
        try:
            os.symlink(target, self.path)
        except (OSError, NotImplementedError):
            self.skipTest('this account cannot make symlinks')
        state, facts = entry_stop.read_request(self.path)
        self.assertEqual((state, facts['why']), ('invalid', 'a link, not a request file'))

    def test_hard_link_is_refused(self):
        target = os.path.join(self.tmp.name, 'real.json')
        write_file(target, request_bytes(self.identity))
        os.link(target, self.path)
        state, facts = entry_stop.read_request(self.path)
        self.assertEqual(state, 'invalid')
        self.assertIn('hard links', facts['why'])

    def test_directory_is_refused(self):
        os.mkdir(self.path)
        self.assertEqual(entry_stop.read_request(self.path)[0], 'invalid')

    def test_whole_request_is_read_with_its_sha(self):
        data = request_bytes(self.identity)
        write_file(self.path, data)
        state, facts = entry_stop.read_request(self.path)
        self.assertEqual(state, 'read')
        self.assertEqual(facts['content_sha256'], ff.sha_bytes(data))
        self.assertEqual(entry_stop.judge(facts['document'], self.identity), [])

    def test_control_path_must_be_outside_the_output_root(self):
        out = os.path.join(self.tmp.name, 'out')
        for bad in (os.path.join(out, 'stop.json'), out, os.path.join(out, 'x', 'y.json')):
            with self.subTest(bad):
                with self.assertRaises(entry_stop.StopRefused):
                    entry_stop.check_at_start({'control_path': bad}, out)
        for bad in ({'control_path': 'relative.json'}, {'control_path': self.path, 'max_bytes': 1}, {}):
            with self.assertRaises(entry_stop.StopRefused):
                entry_stop.check_at_start(bad, out)
        self.assertEqual(entry_stop.check_at_start({'control_path': self.path}, out)['present_at_start'], False)


class FormalConfigRules(unittest.TestCase):
    """Non-test mode resolution: formal opens only with a bound application, every F field filled, F7 word for word; server_test as rev9."""

    def setUp(self):
        import tempfile
        self.tmp = tempfile.TemporaryDirectory(prefix='cl99cfg')
        self.addCleanup(self.tmp.cleanup)
        self.fx = ff.Fixture(os.path.join(os.path.realpath(self.tmp.name), 'fx'))

    def formal_doc(self, drop=(), **over):
        doc = ec.template()
        values = self.fx.formal_values()
        values.update(over)
        values.pop('test_application')
        for key, value in values.items():
            if key in doc['fields'] and key not in drop:
                doc['fields'][key]['value'] = value
        return doc

    def test_formal_without_application_refused(self):
        """Without a bound application: rev9's path exactly.  A complete rev9-style config resolves and check_flow refuses the phase (exit 3); with other problems, they are listed (exit 2), as in rev9."""
        rev9_config = load_rev9('entry_config')
        for drop in (('formal_run_application',), ()):
            doc = self.formal_doc(drop=drop)
            doc['fields']['formal_run_application']['value'] = ec.PENDING
            doc['fields']['test_application']['value'] = self.fx.application([])
            for name in ec.FORMAL_BRANCH_FIELDS:
                doc['fields'][name]['value'] = ec.PENDING
            values = ec.resolve(copy.deepcopy(doc), 'train')
            self.assertFalse(ec.is_formal_branch(values))
            with self.assertRaises(ec.FormalRefused) as caught:
                ec.check_flow(values, 'train', 'train')
            self.assertEqual(caught.exception.problems, ['run_phase formal is refused: formal training has no approval'])
            rev9_doc = rev9_config.template()
            for key in rev9_doc['fields']:
                rev9_doc['fields'][key]['value'] = doc['fields'][key]['value']
            self.assertEqual(rev9_config.resolve(rev9_doc, 'train'), without_rev11(values), 'the same values as rev9')  # CL117: plus the four rev11 fields
            self.assertEqual({k: values[k] for k in REV11_NEUTRAL}, REV11_NEUTRAL)
        doc['fields']['seed']['value'] = ec.PENDING
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve(doc, 'train')
        self.assertNotIsInstance(caught.exception, ec.FormalRefused)

    def test_formal_resolves_with_every_f_field(self):
        values = ec.resolve(self.formal_doc(), 'train')
        self.assertTrue(ec.is_formal_branch(values))
        self.assertIsNone(values['test_application'])
        ec.check_flow(values, 'train', 'train')
        with self.assertRaises(ec.ConfigRefused):
            ec.check_flow(values, 'segment', 'segment')

    def test_formal_needs_every_f_field(self):
        for name in ('controlled_stop', 'formal_stage_cap_bytes', 'preregistered_recovery_reasons', 'first_seed_lineage_sha256'):
            with self.subTest(name):
                doc = self.formal_doc()
                doc['fields'][name]['value'] = ec.PENDING
                with self.assertRaises(ec.ConfigRefused) as caught:
                    ec.resolve(doc, 'train')
                self.assertTrue(any(name in p for p in caught.exception.problems), caught.exception.problems)

    def test_formal_recovery_reasons_exact(self):
        self.assertEqual(ec.F7_RECOVERY_REASONS, ['有证据的基础设施中断', 'checkpoint 完整性故障', '与评分无关的入口／运行错误'])
        for bad in (ec.F7_RECOVERY_REASONS[:2], ec.F7_RECOVERY_REASONS + ['训练慢'], ['有证据的基础设施中断（含维护）'] + ec.F7_RECOVERY_REASONS[1:], list(reversed(ec.F7_RECOVERY_REASONS))):
            with self.assertRaises(ec.ConfigRefused):
                ec.resolve(self.formal_doc(preregistered_recovery_reasons=bad), 'train')

    def test_formal_test_application_stays_pending(self):
        doc = self.formal_doc()
        doc['fields']['test_application']['value'] = self.fx.application([])
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve(doc, 'train')
        self.assertIn('test_application stays pending', ' '.join(caught.exception.problems))

    def test_server_test_keeps_new_fields_pending(self):
        doc = self.formal_doc(run_phase='server_test')
        doc['fields']['test_application']['value'] = self.fx.application([])
        for name in ec.STAGE_F_ONLY:
            doc['fields'][name]['value'] = ec.PENDING
        doc['fields']['controlled_stop']['value'] = {'control_path': os.path.join(self.fx.base, 'c.json')}
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve(doc, 'segment')
        self.assertIn('controlled_stop is an F field and stays pending in a server_test config', caught.exception.problems)

    def test_server_test_values_and_binding_equal_rev9(self):
        """Every server_test config rev9 accepts resolves to the same values and binding SHA in rev10 (section 1.1)."""
        rev9_config = load_rev9('entry_config')
        rev9_ck = load_rev9('entry_checkpoint')
        rev9_template = rev9_config.template()
        values = dict(self.fx.synthetic_values(), run_phase='server_test', train_batch_size=1, devices=1)
        for key, value in values.items():
            if key in rev9_template['fields'] and key not in rev9_config.STAGE_F_ONLY:
                rev9_template['fields'][key]['value'] = value
        a = rev9_config.resolve(copy.deepcopy(rev9_template), 'segment')
        doc = ec.template()
        for key, value in values.items():
            if key in doc['fields'] and key not in ec.STAGE_F_ONLY:
                doc['fields'][key]['value'] = value
        b = ec.resolve(doc, 'segment')
        self.assertEqual(a, without_rev11(b))  # CL117 rev11: the same values plus the four new fields at their rev10-path values
        self.assertEqual({k: b[k] for k in REV11_NEUTRAL}, REV11_NEUTRAL)
        self.assertEqual(rev9_ck.binding_config_sha256(a), ck.binding_config_sha256(without_rev11(b)))  # the full rev11 binding also covers the new fields
        rev9_doc = copy.deepcopy(rev9_template)  # a rev9 template has no rev10 fields at all: rev10 resolved it alike; rev11 refuses it, the new fields must be explicit
        self.assertEqual(rev9_config.resolve(copy.deepcopy(rev9_doc), 'segment'), a)
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve(rev9_doc, 'segment')
        self.assertEqual(sorted(p for p in caught.exception.problems), sorted('required field missing: %s' % k for k in REV11_NEUTRAL))

    def test_binding_leaves_out_the_run_specific_formal_fields(self):
        a = ec.resolve(self.formal_doc(), 'train')
        b = dict(a, formal_run_application={'path': '/elsewhere', 'sha256': '1' * 64}, controlled_stop={'control_path': '/other/stop.json'},
                 formal_stage_cap_bytes=a['formal_stage_cap_bytes'] + 1)
        self.assertEqual(ck.binding_config_sha256(a), ck.binding_config_sha256(b), 'a resume under a new application keeps the binding')
        self.assertNotEqual(ck.binding_config_sha256(a), ck.binding_config_sha256(dict(a, load_num_workers=2)))


class WorkersAndT8Path(TestModeBase):
    """load_num_workers stays a field: 0 and >0 both run; and the formal train flow consumes the samples in the order T8's segment flow did."""

    def exposure(self, payload):
        return [(r['epoch'], r['batch_idx'], r['indices']) for r in lines(os.path.join(payload['run_dir'], 'exposure_rank0.jsonl'))]

    def test_entry_loader_same_order_with_zero_and_two_workers(self):
        """The entry's own build_loader on real torch DataLoader workers, over a picklable toy dataset: shuffle on and off, workers 0 and 2."""
        import types
        import torch
        import workers_toy
        rt = types.SimpleNamespace(DataLoader=torch.utils.data.DataLoader, Subset=torch.utils.data.Subset)
        for shuffle in (False, True):
            orders = {}
            for workers in (0, 2):
                values = {'devices': 1, 'train_batch_size': 4, 'load_num_workers': workers, 'train_shuffle': shuffle, 'drop_last': False}
                generator = torch.Generator()
                generator.manual_seed(20261006)
                loader = train_entry.build_loader(rt, values, train_entry.entry_samples.IdentityTrackingDataset(workers_toy.ToyDataset(23)), None, generator)
                self.assertEqual(loader.num_workers, workers)
                orders[workers] = [[b['cl89_sample_indices'] for b in loader] for _epoch in range(2)]
            self.assertEqual(orders[0], orders[2], 'shuffle %s' % shuffle)
            self.assertEqual(sorted(i for batch in orders[0][0] for i in batch), list(range(23)))

    def test_workers_zero_and_two_give_the_same_order(self):
        if os.name == 'nt':
            self.skipTest('spawned workers re-import unitraj.datasets, whose __init__ the bound route never runs; Linux fork is not affected: on the server or a Linux machine with torch')
        a = self.formal(at=2, workers=0, output_name='w0')
        b = self.formal(at=2, workers=2, output_name='w2')
        self.assertEqual((a[0], b[0]), (train_entry.EXIT_CONTROLLED_STOP,) * 2, (a[1], b[1]))
        self.assertEqual(self.exposure(a[1]), self.exposure(b[1]))
        sampler = fs.events(b[1]['run_dir'], 'sampler_record')[0]
        self.assertEqual(sampler['num_workers'], 2)

    def test_workers_value_is_bound_and_recorded(self):
        for workers in (0, 2):
            with self.subTest(workers):
                path, sha, values = self.fx.write_formal_branch_config(output_name='bw%d' % workers, workers=workers)
                self.assertEqual(values['load_num_workers'], workers)
        self.assertEqual(ec.FIELDS['load_num_workers'][0], ec.PENDING, 'no default: the value is the user\'s after WK')

    def test_formal_train_flow_matches_the_t8_segment_path(self):
        """T8: segment flow over Subset(0..N-1), shuffle off.  rev10 formal: the train flow over the dataset itself.  Same samples, same order, same batches."""
        n = 12
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx12'), shuffle=False, batch_size=1)  # the cpu segment flow takes batch 1 only
        with open(self.fx.indices_path, 'w', encoding='utf-8', newline='\n') as handle:
            json.dump(list(range(n)), handle)
        seg = ff.binding(self.fx.indices_path)
        path, sha = self.fx.write_config(name='seg.json', output_name='seg', overrides={'segment': {'max_epochs': 1, 'sample_indices_file': seg, 'compare_checkpoint_epochs': [1]}})
        code, t8_like = fs.run(path, sha, sub='segment')
        self.assertEqual(code, 0, t8_like)
        code, formal, _values, _seen = self.formal(at=1, output_name='formal12')
        self.assertEqual(code, train_entry.EXIT_CONTROLLED_STOP, formal)
        self.assertEqual(self.exposure(t8_like), self.exposure(formal))
        self.assertEqual([i for r in self.exposure(formal) for i in r[2]], list(range(n)))
        a, b = fs.events(t8_like['run_dir'], 'sampler_record')[0], fs.events(formal['run_dir'], 'sampler_record')[0]
        for key in ('sampler_class', 'batch_size', 'loader_drop_last', 'num_workers'):
            self.assertEqual(a.get(key), b.get(key), key)


class FormalOnTheLedger(unittest.TestCase):
    """Non-test mode through the real launcher and the bound ledger's semantics on loopback."""
    setUp = ls.ServerPhaseFlowTests.setUp
    tearDown = ls.ServerPhaseFlowTests.tearDown
    launch = ls.ServerPhaseFlowTests.launch

    def formal_config(self, name, resume=None, control='control', **over):
        values = self.fx.formal_values(output_name=name, control_name=control, overrides=dict(self.row_values, run_identity=name, ledger_endpoint=self.endpoint, **over))
        values.update(resume or {})
        doc = ec.template()
        for key, value in values.items():
            if key in doc['fields'] and key != 'test_application':
                doc['fields'][key]['value'] = value
        if not resume:
            for key in ('parent_roots', 'verification_roots', 'approved_verification_rule_version'):
                doc['fields'][key]['value'] = ec.PENDING
        path = ff.write_json(os.path.join(self.fx.base, name + '.json'), doc)
        return path, ff.sha_file(path), values

    def wait_for_lineage(self, out, timeout=120):
        lineage = os.path.join(out, lc.LINEAGE_FILE)
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if os.path.exists(lineage):
                rows = lc.load_lines(lineage)
                if [r for r in rows if r['kind'] == 'checkpoint_complete']:
                    return [r for r in rows if r['kind'] == 'run_start'][0]
            time.sleep(0.05)
        raise AssertionError('no lineage')

    def test_external_request_stops_then_new_identity_resumes_to_100(self):
        path, sha, values = self.formal_config('part')
        result = {}
        thread = threading.Thread(target=lambda: result.update(out=self.launch('train', path, sha)))
        thread.start()
        start = self.wait_for_lineage(values['output_dir'])
        write_file(values['controlled_stop']['control_path'], request_bytes({'run_identity': 'part', 'run_id': start['run_id'], 'branch_id': start['branch_id']}))
        thread.join(600)
        code, part = result['out']
        self.assertEqual(code, train_entry.EXIT_CONTROLLED_STOP, part)
        k = part['completed_epochs']
        self.assertTrue(1 <= k < TARGET)
        rows = lc.checkpoints(lc.load_lines(part['lineage']))
        self.assertEqual([r['epoch'] for r in rows], list(range(1, k + 1)))
        status = self.sched.status()
        self.assertEqual({r['task_id']: r['state'] for r in status['reservations']}, {'autobot_training:part': 'COMMITTED'})
        origin = rows[-1]
        resume = self.fx.resume_values([('part', os.path.dirname(part['lineage']))])
        args = ('--resume-checkpoint', origin['checkpoint_path'], '--resume-sha256', origin['checkpoint_sha256'], '--resume-run-id', origin['run_id'], '--resume-root-id', 'part')
        path, sha, values = self.formal_config('rest_same_path', resume=resume)
        code, out = self.launch('resume', path, sha, *args)
        self.assertEqual(code, train_entry.EXIT_CONFIG, out)
        self.assertIn('an old request refuses the run', out['refused'], 'the request of the parent is still there: a run needs its own control path')
        path, sha, values = self.formal_config('rest', resume=resume, control='control_rest')
        code, rest = self.launch('resume', path, sha, '--resume-checkpoint', origin['checkpoint_path'], '--resume-sha256', origin['checkpoint_sha256'],
                                 '--resume-run-id', origin['run_id'], '--resume-root-id', 'part')
        self.assertEqual(code, 0, rest)
        self.assertEqual((rest['status'], rest['completed_epochs']), ('finished', TARGET))
        self.assertEqual([r['epoch'] for r in lc.checkpoints(lc.load_lines(rest['lineage']))], list(range(k + 1, TARGET + 1)))
        self.assertEqual(self.sched.status()['reservations'][-1]['state'], 'COMMITTED')

    def test_early_return_is_held_on_the_ledger(self):
        path, sha, values = self.formal_config('early')
        clean = {'CL89_STANDIN_STOP_AFTER_EPOCHS': '2'}
        with mock.patch.dict(os.environ, clean):
            code, out = self.launch('train', path, sha)
        self.assertEqual(code, train_entry.EXIT_EARLY_RETURN, out)
        self.assertEqual(out['settlement']['state'], 'HELD')
        self.assertEqual({r['task_id']: r['state'] for r in self.sched.status()['reservations']}, {'autobot_training:early': 'HELD'})

    def test_formal_cap_differing_from_the_stage_refused(self):
        path, sha, values = self.formal_config('cap', formal_stage_cap_bytes=ec.STAGE_TEST_CAP_BYTES * 2)
        code, out = self.launch('train', path, sha)
        self.assertIn(code, (train_entry.EXIT_FORMAL,), out)
        self.assertEqual(self.sched.status()['reservations'], [])

    def test_application_row_must_match(self):
        path, sha, values = self.formal_config('row')
        with open(values['formal_run_application']['path'], encoding='utf-8') as handle:
            doc = json.load(handle)
        doc['runs'][0]['load_num_workers'] = 3
        ff.write_json(values['formal_run_application']['path'], doc)
        values['formal_run_application'] = ff.binding(values['formal_run_application']['path'])
        with open(path, encoding='utf-8') as handle:
            cfg = json.load(handle)
        cfg['fields']['formal_run_application']['value'] = values['formal_run_application']
        ff.write_json(path, cfg)
        code, out = self.launch('train', path, ff.sha_file(path))
        self.assertEqual(code, train_entry.EXIT_BUDGET, out)
        self.assertIn('load_num_workers', out['stopped'])
        self.assertFalse(os.path.lexists(values['output_dir']))

    def test_formal_without_application_refused_by_the_launcher(self):
        path, sha, values = self.formal_config('noapp', formal_run_application=ec.PENDING)
        with open(path, encoding='utf-8') as handle:
            cfg = json.load(handle)
        cfg['fields']['formal_run_application']['value'] = ec.PENDING
        cfg['fields']['test_application']['value'] = self.application  # a rev9-style formal config: everything filled, no formal application
        for name in ec.FORMAL_BRANCH_FIELDS:
            cfg['fields'][name]['value'] = ec.PENDING
        ff.write_json(path, cfg)
        code, out = self.launch('train', path, ff.sha_file(path))
        self.assertEqual(code, train_entry.EXIT_FORMAL, out)
        self.assertEqual(out['refused'], ['run_phase formal is refused: formal training has no approval'])
        self.assertFalse(os.path.lexists(values['output_dir']))


if __name__ == '__main__':
    unittest.main()
