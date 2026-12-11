"""Source and call-chain checks on the entry's own files (part of 1403 line 17; not a full-run access record)."""
import ast
import os
import re
import unittest

import fixture_factory as ff

ENTRY_FILES = ('train_entry.py', 'entry_config.py', 'entry_samples.py', 'entry_checkpoint.py', 'entry_budget.py',
               'entry_determinism.py', 'lineage_check.py', 'entry_env.py', 'entry_launcher.py', 'entry_ledger.py', 'entry_verification.py')
LEDGER_SIDE = ('entry_ledger.py',)


def source(name):
    with open(os.path.join(ff.ROOT, name), encoding='utf-8') as handle:
        return handle.read()


def string_constants(name):
    tree = ast.parse(source(name))
    doc_nodes = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant):
                doc_nodes.add(id(first.value))
    return [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in doc_nodes]


def calls(name):
    return [n for n in ast.walk(ast.parse(source(name))) if isinstance(n, ast.Call)]


class StaticTests(unittest.TestCase):
    def test_entry_has_no_dev_path_constant(self):
        pattern = re.compile(r'(/|\\)(dev|val|validation)([-_/\\]|$)|dev-v1|dev_scene|dev_targets|data/h5|/mnt/', re.I)
        for name in ENTRY_FILES:
            for text in string_constants(name):
                self.assertIsNone(pattern.search(text), '%s: %r' % (name, text))

    def test_entry_never_builds_val(self):
        text = source('train_entry.py')
        self.assertIn('rt.build_dataset(cfg, val=False)', text)
        self.assertNotIn('val=True', text)
        self.assertEqual(text.count('rt.build_dataset('), 1)
        for call in calls('train_entry.py'):
            names = {k.arg for k in call.keywords}
            self.assertNotIn('val_dataloaders', names)
        # The route's constructor call is the one place is_validation appears; the value is its own parameter, and that function's only caller passes False.
        self.assertEqual(text.count('is_validation='), 1)
        self.assertIn('dataset_class(config=config, is_validation=val)', text)
        code = ast.parse(text)
        for node in ast.walk(code):
            if isinstance(node, ast.FunctionDef):
                self.assertFalse(node.name.startswith('validation'))

    def test_source_has_no_mtime_search(self):
        for name in ENTRY_FILES:
            text = source(name)
            for word in ('getmtime', 'st_mtime', 'find_latest_checkpoint', 'glob.glob'):
                self.assertNotIn(word, text, name)
        for name in ('train_entry.py', 'entry_checkpoint.py'):  # lineage_check.py names 'best' only to refuse that field
            for word in ("'last'", '"last"', "'best'", '"best"'):
                self.assertNotIn(word, source(name), name)

    def test_entry_does_not_touch_ledger(self):
        for name in ENTRY_FILES:
            text = source(name)
            for word in ('ledger_client', 'shared_budget', 'cross_stage_ledger', 'autobot_h5', 'wayformer_h5'):
                self.assertNotIn(word + '\n', text, name)
            tree = ast.parse(text)
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        self.assertNotIn(alias.name, ('ledger_client', 'shared_budget', 'cross_stage_ledger', 'sqlite3'))
                        if name not in LEDGER_SIDE:
                            self.assertNotEqual(alias.name, 'socket', name)
                if isinstance(node, ast.ImportFrom):
                    self.assertNotIn(node.module, ('ledger_client', 'shared_budget', 'cross_stage_ledger'))
        self.assertNotIn('autobot_h5', source('entry_budget.py'))
        self.assertNotIn('autobot_h5', source('entry_ledger.py'))

    def test_entry_ledger_has_no_extend_call(self):
        """A shortage is a stop: no extend RPC exists on this side, and no stage other than the ruled one can be named."""
        constants = string_constants('entry_ledger.py')
        self.assertNotIn('extend', constants)
        self.assertEqual([c for c in constants if c in ('scenes', 'wayformer_h5', 'autobot_h5')], [])
        for call in calls('entry_ledger.py'):
            if isinstance(call.func, ast.Attribute) and call.func.attr == '_call':
                self.assertIn(call.args[0].value, ('status', 'reserve', 'authorize_write', 'commit', 'hold'))

    def test_every_run_file_goes_through_the_controlled_path(self):
        """After the reservation, the entry and publisher open nothing for writing themselves."""
        for name in ('train_entry.py', 'entry_checkpoint.py', 'entry_samples.py'):
            for call in calls(name):
                if isinstance(call.func, ast.Name) and call.func.id == 'open' and len(call.args) >= 2:
                    self.assertNotIn(call.args[1].value[0], ('a', 'x'), '%s line %d' % (name, call.lineno))
            self.assertNotIn('append_line', source(name), name)
            self.assertNotIn('os.makedirs', source(name), name)

    def test_entry_first_statement_registers_before_any_import(self):
        tree = ast.parse(source('train_entry.py'))
        body = tree.body[1:]  # after the docstring
        self.assertIsInstance(body[0], ast.Import)
        self.assertEqual(body[0].names[0].name, 'entry_env')
        self.assertIn('capture_startup', ast.dump(body[1]))

    def test_launcher_and_env_import_standard_library_only(self):
        allowed = {'hashlib', 'json', 'os', 'subprocess', 'sys', 'importlib', 'importlib.metadata', 'entry_determinism', 'random', 'ntpath', 'posixpath', 're'}
        for name in ('entry_launcher.py', 'entry_env.py', 'entry_determinism.py'):
            for node in ast.walk(ast.parse(source(name))):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        self.assertIn(alias.name, allowed, name)
                elif isinstance(node, ast.ImportFrom):
                    self.fail('%s: from-import %s' % (name, node.module))

    def test_environment_check_precedes_heavy_imports_in_main(self):
        tree = ast.parse(source('train_entry.py'))
        main = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'main'][0]
        text = ast.get_source_segment(source('train_entry.py'), main)
        self.assertLess(text.index('check_startup'), text.index('run_inner('))
        self.assertLess(text.index('check_required_env'), text.index('run_inner('))
        inner = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'run_inner'][0]
        self.assertNotIn('check_required_env', ast.get_source_segment(source('train_entry.py'), inner))

    def test_entry_does_not_call_cuda_outside_device_guard(self):
        """torch.cuda is touched only behind a check that the trainer's device really is cuda; rev8's two functions open with their own guard on the configured accelerator."""
        guarded = {}
        for node in ast.parse(source('train_entry.py')).body:
            if isinstance(node, ast.FunctionDef) and node.name in ('apply_gpu_allocator_limit', 'record_gpu_peak', 'check_gpu_bus'):  # CL117 rev11: check_gpu_bus, same guard
                guarded[node.name] = (node.lineno, node.end_lineno)
                self.assertIn("values['accelerator'] != 'gpu'", ast.unparse(next(n for n in node.body if isinstance(n, ast.If))), node.name)
        self.assertEqual(sorted(guarded), ['apply_gpu_allocator_limit', 'check_gpu_bus', 'record_gpu_peak'])
        for name in ENTRY_FILES:
            lines = source(name).splitlines()
            for number, line in enumerate(lines):
                if name == 'train_entry.py' and any(a <= number + 1 <= b for a, b in guarded.values()):
                    continue
                if 'torch.cuda.' in line and not line.lstrip().startswith(('#', '"""')):
                    window = '\n'.join(lines[max(0, number - 3):number + 1])
                    self.assertRegex(window, r'if cuda_device|if _on_cuda', '%s line %d' % (name, number + 1))

    def test_entry_never_opens_a_file_in_truncating_mode(self):
        """Run outputs are created exclusively or appended to, so nothing already there can be overwritten."""
        for name in ENTRY_FILES:
            for call in calls(name):
                if isinstance(call.func, ast.Name) and call.func.id == 'open' and len(call.args) >= 2:
                    mode = call.args[1]
                    self.assertIsInstance(mode, ast.Constant, '%s line %d' % (name, call.lineno))
                    self.assertNotIn('w', str(mode.value), '%s line %d' % (name, call.lineno))


if __name__ == '__main__':
    unittest.main()
