"""CL v0.98 user request d5984f3d... point 2: the real compare_runs, the real resume binding check and the real launcher, on the cpu fixture.  Runs that differ only in run_identity and output_dir must compare clean; a child with another identity must be accepted.
The stand-ins are the model, Lightning and the data, as in every flow test here; the comparison and the refusals are the real code.  With the old rule, an exp_name per run, the same flows give what the server gave: the one field in every checkpoint, and resume refused."""
import json
import os
import unittest

import fixture_factory as ff  # noqa: F401  (puts the entry source on sys.path)
import compare_runs as cr
import entry_checkpoint as ck
import test_launcher_spec as ls
import train_entry

DECLARED = {'agent_mask_branches': ['synthetic-branch-a'], 'deterministic_op_paths': ['synthetic-path-a']}


class Base(unittest.TestCase):
    setUp = ls.ServerPhaseFlowTests.setUp
    tearDown = ls.ServerPhaseFlowTests.tearDown
    config = ls.ServerPhaseFlowTests.config
    launch = ls.ServerPhaseFlowTests.launch

    def fields(self, path):
        with open(path, encoding='utf-8') as handle:
            return {k: v['value'] for k, v in json.load(handle)['fields'].items()}

    def merged(self, path):
        """What the entry sees: the fixture writes its values into synthetic_test_values or the fields, depending on the mode."""
        with open(path, encoding='utf-8') as handle:
            doc = json.load(handle)
        out = {k: v['value'] for k, v in doc['fields'].items()}
        out.update(doc.get('synthetic_test_values') or {})
        return out

    def run_two(self, epochs, name_a='fixed', name_b='fixed'):
        cfg_a, cfg_b = self.config('whole', epochs, exp_name=name_a, write_domain=self.fx.base), self.config('part', epochs, exp_name=name_b, write_domain=self.fx.base)
        code, a = self.launch('segment', *cfg_a)
        self.assertEqual(code, 0, a)
        code, b = self.launch('segment', *cfg_b)
        self.assertEqual(code, 0, b)
        return cfg_a, cfg_b, a, b

    def resume(self, parent, parent_name, child_name, epochs):
        origin = train_entry.lineage_check.checkpoints(train_entry.lineage_check.load_lines(parent['lineage']))[-1]
        values = self.fx.resume_values([('part', os.path.dirname(parent['lineage']))])
        return self.launch('resume', *self.config('rest', epochs, resume=values, exp_name=child_name), '--resume-checkpoint', origin['checkpoint_path'], '--resume-sha256', origin['checkpoint_sha256'],
                           '--resume-run-id', origin['run_id'], '--resume-root-id', 'part')


class FixedName(Base):
    def test_two_runs_differ_only_in_identity_and_root_and_compare_clean(self):
        cfg_a, cfg_b, a, b = self.run_two(2)
        va, vb = self.merged(cfg_a[0]), self.merged(cfg_b[0])
        self.assertEqual({k for k in set(va) | set(vb) if va.get(k) != vb.get(k)}, {'run_identity', 'output_dir'})
        result = cr.compare_runs(a['run_dir'], b['run_dir'], a['lineage'], b['lineage'], [1, 2], DECLARED)
        self.assertEqual(result['differences'], [])
        self.assertTrue(result['identical'])
        self.assertEqual(result['checkpoint_epochs_compared'], [1, 2])

    def test_a_real_step_log_was_compared(self):
        """Not clean because nothing was there: several distinct losses, and a changed row is found."""
        _ca, _cb, a, b = self.run_two(2)
        rows = ls.lines(a['run_dir'], 'step_log_rank0.jsonl')
        self.assertGreater(len(rows), 2)
        self.assertGreater(len({r['loss_hex'] for r in rows}), 1)
        self.assertTrue(cr.compare_step_logs(a['run_dir'], a['run_dir']) == [])

    def test_a_child_with_another_identity_is_accepted(self):
        _ca, _cb, whole, part = self.run_two(2)
        code, rest = self.resume(part, 'fixed', 'fixed', 3)
        self.assertEqual(code, 0, rest)
        self.assertEqual(rest['root_id'], 'rest')
        self.assertEqual(rest['status'], 'finished')
        status = {r['task_id']: r['state'] for r in self.sched.status()['reservations']}
        self.assertEqual(status['autobot_training:rest'], 'COMMITTED')
        kinds = [r['kind'] for r in ls.lines(rest['run_dir'], 'run_events.jsonl')]
        self.assertIn('rng_restored', kinds)


class NamePerRun(Base):
    """The old rule, kept as a test of the checks: this is what the first server run met."""

    def test_the_one_field_in_every_checkpoint(self):
        _ca, _cb, a, b = self.run_two(2, 'whole', 'part')
        result = cr.compare_runs(a['run_dir'], b['run_dir'], a['lineage'], b['lineage'], [1, 2], DECLARED)
        self.assertEqual([d['path'] for d in result['differences']], ['$.cl89_meta.binding_config_sha256'] * 2)
        self.assertFalse(result['identical'])

    def test_a_child_with_another_name_is_refused(self):
        _ca, _cb, whole, part = self.run_two(2, 'part', 'part')
        code, rest = self.resume(part, 'part', 'rest', 3)
        self.assertEqual(code, train_entry.EXIT_RESUME, rest)
        self.assertIn('binding_config_sha256 differs', str(rest))
        self.assertFalse(os.path.exists(os.path.join(self.fx.base, 'rest', 'checkpoints', 'epoch=003')))

    def test_the_checkpoint_check_itself_holds_the_binding(self):
        """The parent's lineage is checked first and stops this flow; the check on the checkpoint is a second guard, so it gets a test of its own."""
        meta = {'at_epoch_boundary': True, 'binding_config_sha256': 'a', 'manifest_sha256': 'm', 'source_sha256': 's', 'seed': 1}
        ck.verify_resume_binding(meta, dict(meta))
        with self.assertRaisesRegex(ck.ResumeRefused, 'binding_config_sha256 differs'):
            ck.verify_resume_binding(meta, dict(meta, binding_config_sha256='b'))

    def test_the_binding_leaves_identity_and_root_out_and_keeps_the_name(self):
        self.assertIn('run_identity', ck.BINDING_OUT)
        self.assertIn('output_dir', ck.BINDING_OUT)
        self.assertNotIn('exp_name', ck.BINDING_OUT)


if __name__ == '__main__':
    unittest.main()
