"""CL94 rev2: structured environment issues and the exact approval table (user 16:35, items 1-5).  Pure logic and stand-ins.  Every value
is synthetic: no entry here says anything about a real environment, and nothing in the template or product is pre-filled."""
import json
import os
import tempfile
import types
import unittest
from unittest import mock

import fixture_factory as ff
import entry_checkpoint as ck
import entry_config as ec
import entry_env as env
import train_entry
from test_flow_standin import SEGMENT, run

SHA = 'a' * 64
PATH = '/syn/site/mod/__init__.py'


def issue(kind='outside_purelib', **over):
    row = {'kind': kind, 'module': 'metadrive', 'raw_path': '/link/mod/__init__.py', 'real_path': PATH, 'sha256': SHA, 'version_attribute': '1', 'metadata_version': '2'}
    row.update(over)
    return row


def entry(kind='outside_purelib', **over):
    row = {'kind': kind, 'module': 'metadrive', 'real_path': PATH, 'sha256': SHA}
    if kind in env.VERSION_KINDS:
        row.update(version_attribute='1', metadata_version='2')
    row.update(over)
    return row


class ModuleBase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94e')
        self.addCleanup(self.tmp.cleanup)
        self.base = os.path.realpath(self.tmp.name)
        self.purelib = os.path.join(self.base, 'purelib')
        os.makedirs(self.purelib)

    def module(self, inside=True, version='1.0', name='mod.py'):
        folder = self.purelib if inside else os.path.join(self.base, 'elsewhere')
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, name)
        with open(path, 'w', encoding='utf-8') as handle:
            handle.write('# synthetic\n')
        return types.SimpleNamespace(__file__=path, __version__=version) if version else types.SimpleNamespace(__file__=path)

    def report(self, modules, metadata='1.0', **kwargs):
        with mock.patch.object(env, '_metadata_version', return_value=metadata):
            return env.import_report(modules, {}, self.purelib, kwargs.pop('unitraj_root', None), **kwargs)

    def only(self, report, kind):
        rows = [r for r in report['issues'] if r['kind'] == kind]
        self.assertEqual(len(rows), 1, report['issues'])
        return rows[0]


class StructuredIssueTests(ModuleBase):
    def test_clean_module_has_no_issue(self):
        self.assertEqual(self.report({'torch': self.module()})['issues'], [])

    def test_version_attribute_missing(self):
        row = self.only(self.report({'torch': self.module(version=None)}), env.VERSION_ATTRIBUTE_MISSING)
        self.assertIsNone(row['version_attribute'])
        self.assertEqual(row['metadata_version'], '1.0')
        self.assertEqual(row['module'], 'torch')

    def test_metadata_missing(self):
        row = self.only(self.report({'torch': self.module()}, metadata=None), env.METADATA_MISSING)
        self.assertEqual(row['version_attribute'], '1.0')
        self.assertIsNone(row['metadata_version'])

    def test_both_missing_are_two_kinds_with_explicit_nulls(self):
        report = self.report({'torch': self.module(version=None)}, metadata=None)
        self.assertEqual(sorted(r['kind'] for r in report['issues']), ['metadata_missing', 'version_attribute_missing'])
        for row in report['issues']:
            self.assertIn('version_attribute', row)
            self.assertIn('metadata_version', row)
            self.assertIsNone(row['version_attribute'])
            self.assertIsNone(row['metadata_version'])

    def test_version_conflict_keeps_both_values(self):
        row = self.only(self.report({'torch': self.module(version='9')}, metadata='8'), env.VERSION_CONFLICT)
        self.assertEqual((row['version_attribute'], row['metadata_version']), ('9', '8'))

    def test_outside_purelib_records_paths_and_sha(self):
        module = self.module(inside=False)
        row = self.only(self.report({'metadrive': module}), env.OUTSIDE_PURELIB)
        self.assertEqual(row['raw_path'], module.__file__)
        self.assertEqual(row['real_path'], os.path.realpath(module.__file__))
        self.assertEqual(row['sha256'], env._sha_or_none(module.__file__))

    def test_not_imported_is_no_issue(self):
        """Editable or not: an unimported module cannot be outside anything, so no first-run stop is assumed."""
        self.assertEqual(self.report({})['issues'], [])

    def test_inside_purelib_is_no_issue_even_for_editable_name(self):
        self.assertEqual(self.report({'metadrive': self.module()})['issues'], [])

    def test_outside_unitraj_root(self):
        module = self.module(inside=False, name='unitraj_init.py')
        row = self.only(self.report({'unitraj': module}, unitraj_root=os.path.join(self.base, 'root')), env.OUTSIDE_UNITRAJ_ROOT)
        self.assertEqual(row['module'], 'unitraj')
        self.assertEqual(row['sha256'], env._sha_or_none(module.__file__))

    def test_early_heavy_import_has_evidence(self):
        module = self.module(name='torch_init.py')
        row = self.only(self.report({'torch': module}, early_heavy=['torch']), env.EARLY_HEAVY_IMPORT)
        self.assertEqual((row['module'], row['real_path']), ('torch', os.path.realpath(module.__file__)))

    def test_early_heavy_without_file_has_null_evidence(self):
        row = self.only(self.report({}, early_heavy=['scipy']), env.EARLY_HEAVY_IMPORT)
        self.assertEqual((row['raw_path'], row['real_path'], row['sha256']), (None, None, None))

    def test_unreadable_file_gives_null_sha_not_a_guess(self):
        module = self.module(inside=False)
        os.remove(module.__file__)
        row = self.only(self.report({'metadrive': module}), env.OUTSIDE_PURELIB)
        self.assertIsNone(row['sha256'])

    @unittest.skipUnless(os.name == 'posix', 'symlink creation needs POSIX here')
    def test_link_leading_out_of_the_root_is_outside(self):
        module = self.module(inside=False)
        link = os.path.join(self.purelib, 'linked.py')
        os.symlink(module.__file__, link)
        row = self.only(self.report({'metadrive': types.SimpleNamespace(__file__=link, __version__='1.0')}), env.OUTSIDE_PURELIB)
        self.assertEqual(row['raw_path'], link)
        self.assertEqual(row['real_path'], os.path.realpath(module.__file__))

    def test_link_rule_on_any_platform(self):
        """Windows cannot make the link in this account, so state the resolved path directly."""
        inside = os.path.join(self.purelib, 'linked.py')
        outside = os.path.join(self.base, 'elsewhere', 'linked.py')
        real = os.path.realpath
        with mock.patch.object(env.os.path, 'realpath', side_effect=lambda p: outside if p == inside else real(p)):
            self.assertFalse(env._really_inside(self.purelib, inside))

    def test_text_lists_are_kept_alongside(self):
        report = self.report({'metadrive': self.module(inside=False)}, metadata='9')
        self.assertTrue(report['conflicts'])
        self.assertEqual(len(report['conflicts']), len(report['issues']))


class MatchingTests(unittest.TestCase):
    def outcome(self, rows, table):
        return env.evaluate_environment(rows, table)

    def stops(self, row, table):
        result = self.outcome([row], table)
        self.assertEqual(len(result['unmatched']), 1)
        self.assertEqual(result['matched'], [])
        self.assertEqual(result['raw_issues'], [row])
        return result

    def test_empty_table_stops_every_issue(self):
        for kind in env.ISSUE_KINDS:
            self.assertEqual(self.stops(issue(kind), [])['unmatched'][0]['unmatched_because'], 'no exact approved entry')

    def test_exact_match(self):
        for kind in env.ISSUE_KINDS:
            result = self.outcome([issue(kind)], [entry(kind)])
            self.assertEqual(result['unmatched'], [], kind)
            self.assertEqual(result['matched'][0]['approved_entry'], entry(kind))
            self.assertEqual(result['raw_issues'], [issue(kind)], 'the observation stays')

    def test_wrong_kind(self):
        self.stops(issue('outside_purelib'), [entry('early_heavy_import')])

    def test_wrong_module(self):
        self.stops(issue(), [entry(module='numpy')])

    def test_wrong_path(self):
        self.stops(issue(), [entry(real_path='/syn/other.py')])

    def test_raw_path_is_not_what_matches(self):
        self.stops(issue(), [entry(real_path='/link/mod/__init__.py')])

    def test_wrong_sha(self):
        self.stops(issue(), [entry(sha256='b' * 64)])

    def test_wrong_version_attribute(self):
        self.stops(issue('version_conflict'), [entry('version_conflict', version_attribute='3')])

    def test_wrong_metadata_version(self):
        self.stops(issue('version_conflict'), [entry('version_conflict', metadata_version='3')])

    def test_null_version_is_a_value_that_must_match(self):
        row = issue('version_attribute_missing', version_attribute=None, metadata_version=None)
        self.stops(row, [entry('version_attribute_missing', version_attribute=None, metadata_version='2')])
        self.assertEqual(self.outcome([row], [entry('version_attribute_missing', version_attribute=None, metadata_version=None)])['unmatched'], [])

    def test_missing_evidence_never_passes(self):
        for field in ('real_path', 'sha256'):
            row = issue(**{field: None})
            result = self.stops(row, [entry(**{field: None})])
            self.assertIn('evidence missing', result['unmatched'][0]['unmatched_because'])

    def test_unused_entry_listed_and_offsets_nothing(self):
        spare = entry(module='numpy')
        result = self.stops(issue(), [spare])
        self.assertEqual(result['unused_approved_entries'], [spare])

    def test_one_entry_covers_only_its_issue(self):
        result = self.outcome([issue(), issue(module='scipy')], [entry()])
        self.assertEqual([r['module'] for r in result['unmatched']], ['scipy'])
        self.assertEqual(result['unused_approved_entries'], [])


class TableShapeTests(unittest.TestCase):
    def refused(self, table):
        self.assertIsNotNone(env.approved_entry_problem(table), table)

    def test_empty_is_valid(self):
        self.assertIsNone(env.approved_entry_problem([]))

    def test_exact_entries_valid(self):
        for kind in env.ISSUE_KINDS:
            over = {'version_attribute': None} if kind == 'version_attribute_missing' else {'metadata_version': None} if kind == 'metadata_missing' else {}
            self.assertIsNone(env.approved_entry_problem([entry(kind, **over)]), kind)

    def test_generic_forms_refused(self):
        for table in ('all', True, {'conflicts': 'ignore'}, {'missing': 'ignore'}, None, ['conflicts'], [{'ignore': 'conflicts'}], [{'kind': 'conflicts'}],
                      [{'kind': '*', 'module': '*', 'real_path': '*', 'sha256': '*'}]):
            self.refused(table)

    def test_whole_kind_or_module_entry_refused(self):
        for drop in ('module', 'real_path', 'sha256'):
            row = entry()
            del row[drop]
            self.refused([row])

    def test_wildcards_refused(self):
        self.refused([entry(module='*')])
        self.refused([entry(module='metadrive*')])
        self.refused([entry(module='all')])
        self.refused([entry(real_path='/syn/*')])
        self.refused([entry(real_path='/syn/?.py')])
        self.refused([entry(real_path='*')])
        self.refused([entry(sha256='*')])
        self.refused([entry('version_conflict', version_attribute='*')])
        self.refused([entry('version_conflict', metadata_version='2.*')])

    def test_relative_path_refused(self):
        self.refused([entry(real_path='mod/__init__.py')])

    def test_short_or_upper_sha_refused(self):
        self.refused([entry(sha256='a' * 16)])
        self.refused([entry(sha256='A' * 64)])

    def test_version_entry_needs_both_fields(self):
        for drop in ('version_attribute', 'metadata_version'):
            row = entry('version_conflict')
            del row[drop]
            self.refused([row])

    def test_extra_key_refused(self):
        self.refused([dict(entry(), ignore=True)])
        self.refused([dict(entry(), version_attribute='1')])

    def test_version_fields_must_fit_the_kind(self):
        self.refused([entry('version_conflict', version_attribute='2')])
        self.refused([entry('version_conflict', version_attribute=None)])
        self.refused([entry('metadata_missing')])
        self.refused([entry('version_attribute_missing')])

    def test_repeated_entry_refused(self):
        self.refused([entry(), entry()])


class ConfigBindingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94e')
        self.addCleanup(self.tmp.cleanup)
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'))

    def test_template_ships_empty(self):
        with open(os.path.join(ff.DELIVERY, 'RUN_CONFIG_TEMPLATE_v2.json'), encoding='utf-8') as handle:
            self.assertEqual(json.load(handle)['fields']['approved_environment_exceptions']['value'], [])

    def test_field_missing_is_refused_not_defaulted(self):
        path, _ = self.fx.write_formal_config(overrides=dict(SEGMENT, run_phase='server_test'), keep_pending=ec.STAGE_F_ONLY)
        with open(path, encoding='utf-8') as handle:
            doc = json.load(handle)
        del doc['fields']['approved_environment_exceptions']
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve(doc, 'segment')
        self.assertIn('approved_environment_exceptions', ' | '.join(caught.exception.problems))

    def test_generic_table_refused_by_the_entry(self):
        for table in ('all', [{'ignore': 'conflicts'}], [entry(module='*')]):
            path, sha = self.fx.write_config(overrides=dict(SEGMENT, approved_environment_exceptions=table))
            code, payload = run(path, sha, sub='segment')
            self.assertEqual(code, train_entry.EXIT_CONFIG, table)
            self.assertIn('approved_environment_exceptions', ' | '.join(payload['refused']))

    def test_changing_the_table_changes_config_and_binding_sha(self):
        plain, plain_sha = self.fx.write_config(name='a.json', overrides=SEGMENT)
        table, table_sha = self.fx.write_config(name='b.json', overrides=dict(SEGMENT, approved_environment_exceptions=[entry()]))
        self.assertNotEqual(plain_sha, table_sha)
        values = {}
        for key, path in (('plain', plain), ('table', table)):
            with open(path, encoding='utf-8') as handle:
                values[key] = ec.resolve(json.load(handle), 'test')
        self.assertNotEqual(ck.binding_config_sha256(values['plain']), ck.binding_config_sha256(values['table']))

    def test_edited_table_fails_the_config_sha(self):
        path, sha = self.fx.write_config(overrides=dict(SEGMENT, approved_environment_exceptions=[entry()]))
        with open(path, encoding='utf-8') as handle:
            doc = json.load(handle)
        doc['fields']['approved_environment_exceptions']['value'] = []
        with open(path, 'w', encoding='utf-8', newline='\n') as handle:
            json.dump(doc, handle)
        code, payload = run(path, sha, sub='segment')
        self.assertEqual(code, train_entry.EXIT_CONFIG)
        self.assertIn('differs', payload['refused'])


class IntegrityNotReachedTests(unittest.TestCase):
    """Item 3: the table handles known environment differences and nothing else."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94e')
        self.addCleanup(self.tmp.cleanup)
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'))

    def test_bound_file_sha_problem_stops_with_a_full_table(self):
        path, sha = self.fx.write_config(overrides=dict(SEGMENT, approved_environment_exceptions=[entry()], bound_import_sha256={'key_module.py': '0' * 64}))
        code, payload = run(path, sha, '--stop-after', 'imports', sub='segment')
        self.assertEqual(code, train_entry.EXIT_CONFIG)
        self.assertIn('T0 binding', payload['refused'])

    def test_unreadable_bound_file_stops_with_a_full_table(self):
        path, sha = self.fx.write_config(overrides=dict(SEGMENT, approved_environment_exceptions=[entry()], bound_import_sha256={'no_such_file.py': 'a' * 64}))
        code, payload = run(path, sha, '--stop-after', 'imports', sub='segment')
        self.assertEqual(code, train_entry.EXIT_CONFIG)
        self.assertIn('T0 binding', payload['refused'])

    def test_bound_source_problem_stops_with_a_full_table(self):
        path, sha = self.fx.write_config(overrides=dict(SEGMENT, approved_environment_exceptions=[entry()], bound_source_sha256={'unitraj/models/__init__.py': '0' * 64}))
        code, payload = run(path, sha, '--stop-after', 'imports', sub='segment')
        self.assertEqual(code, train_entry.EXIT_CONFIG)
        self.assertIn('bound source', payload['refused'])

    def test_launcher_mismatch_stops_with_a_full_table(self):
        startup = dict(train_entry.STARTUP, launch_record_raw='{"schema": "other"}')
        path, sha = self.fx.write_config(overrides=dict(SEGMENT, approved_environment_exceptions=[entry()]))
        with mock.patch.object(train_entry, 'STARTUP', startup):
            code, payload = run(path, sha, '--stop-after', 'imports', sub='segment')
        self.assertEqual(code, train_entry.EXIT_LAUNCH, payload)

    def test_config_sha_mismatch_stops_with_a_full_table(self):
        path, _sha = self.fx.write_config(overrides=dict(SEGMENT, approved_environment_exceptions=[entry()]))
        code, payload = run(path, '0' * 64, '--stop-after', 'imports', sub='segment')
        self.assertEqual(code, train_entry.EXIT_CONFIG)

    def test_table_is_read_nowhere_near_the_integrity_checks(self):
        source = open(os.path.join(ff.ROOT, 'train_entry.py'), encoding='utf-8').read()
        self.assertLess(source.index("if imports['sha_problems']:"), source.index("values['approved_environment_exceptions']"))
        for name in ('entry_launcher.py', 'lineage_check.py', 'entry_ledger.py', 'settle_held.py', 'ledger_migration_l2.py'):
            self.assertNotIn('approved_environment_exceptions', open(os.path.join(ff.ROOT, name), encoding='utf-8').read(), name)


if __name__ == '__main__':
    unittest.main()
