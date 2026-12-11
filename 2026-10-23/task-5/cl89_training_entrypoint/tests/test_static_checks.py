"""Source and call-chain checks on the entry's own files (part of 1403 line 17; not a full-run access record)."""
import ast
import os
import re
import unittest

import fixture_factory as ff

ENTRY_FILES = ('train_entry.py', 'entry_config.py', 'entry_samples.py', 'entry_checkpoint.py', 'entry_budget.py',
               'entry_determinism.py', 'lineage_check.py')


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
            self.assertNotIn('is_validation', names)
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
                        self.assertNotIn(alias.name, ('ledger_client', 'shared_budget', 'cross_stage_ledger', 'socket', 'sqlite3'))
                if isinstance(node, ast.ImportFrom):
                    self.assertNotIn(node.module, ('ledger_client', 'shared_budget', 'cross_stage_ledger'))
        self.assertNotIn('autobot_h5', source('entry_budget.py'))

    def test_entry_does_not_call_cuda_outside_device_guard(self):
        """torch.cuda is touched only behind a check that the trainer's device really is cuda."""
        for name in ENTRY_FILES:
            lines = source(name).splitlines()
            for number, line in enumerate(lines):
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
