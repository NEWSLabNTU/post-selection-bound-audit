"""Route A (note dc8fa0db..., points 1-5): the fixed AutoBot route.  The cases run in their own process on a copy of a tree: the stand-in tree, or real_chain/, which holds the real files T0 retrieved from
the server plus local copies of types.py and visualization.py.  Third-party packages stay stand-ins except torch, numpy, scipy, matplotlib and PIL.  What this shows: which files run, with which constructor
arguments.  It says nothing about numerics, forward or training."""
import ast
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import types
import unittest

import fixture_factory as ff
import entry_env as env
import train_entry

HERE = os.path.dirname(os.path.abspath(__file__))
REAL_CHAIN = os.path.join(HERE, 'real_chain')
REAL_SHAS = {'unitraj/datasets/__init__.py': '0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485', 'unitraj/models/__init__.py': 'b9f44e55ab7cf669c2e82d8c6d28092249593f34503b45c56cb9b4eeacb7e120',
             'unitraj/datasets/autobot_dataset.py': '620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41', 'unitraj/datasets/base_dataset.py': 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3',
             'unitraj/datasets/common_utils.py': 'f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a', 'unitraj/models/autobot/autobot.py': 'ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431',
             'unitraj/models/base_model/base_model.py': '86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65'}
RECORDING_DATASET = """from .base_dataset import BaseDataset


class AutoBotDataset:
    def __init__(self, *args, **kwargs):
        self.seen = {'args': len(args), 'kwargs': sorted(kwargs), 'is_validation': kwargs.get('is_validation')}
"""
RECORDING_MODEL = """from unitraj.models.base_model.base_model import BaseModel


class AutoBotEgo:
    def __init__(self, *args, **kwargs):
        self.seen = {'args': len(args), 'kwargs': sorted(kwargs)}
"""


def sha(data):
    return hashlib.sha256(data).hexdigest()


class Tree:
    """A copy of the stand-in packages with `unitraj` directly under it: the root of one case."""

    def __init__(self, base, real=False):
        self.root = os.path.join(base, 'root')
        shutil.copytree(ff.STANDINS, self.root, ignore=shutil.ignore_patterns('__pycache__'))
        if real:
            shutil.rmtree(os.path.join(self.root, 'unitraj'))
            shutil.copytree(os.path.join(REAL_CHAIN, 'unitraj'), os.path.join(self.root, 'unitraj'))
        self.base = base

    def path(self, rel):
        return os.path.join(self.root, rel.replace('/', os.sep))

    def write(self, rel, text):
        os.makedirs(os.path.dirname(self.path(rel)), exist_ok=True)
        with open(self.path(rel), 'w', encoding='utf-8', newline='\n') as handle:
            handle.write(text)

    def bound(self):
        return ff.route_sources(self.root)

    def run(self, **spec):
        full = dict({'src': ff.ROOT, 'root': self.root, 'bound': self.bound()}, **spec)
        path = os.path.join(self.base, 'spec.json')
        with open(path, 'w', encoding='utf-8') as handle:
            json.dump(full, handle)
        done = subprocess.run([sys.executable, '-B', '-W', 'ignore', os.path.join(HERE, 'route_driver.py'), path], capture_output=True, encoding='utf-8', errors='replace', cwd=self.base, timeout=300)
        rows = [x for x in done.stdout.splitlines() if x.startswith('{')]
        return done.returncode, json.loads(rows[-1]) if rows else None, done.stderr

    def plain_import(self):
        """The control: what a plain import of the package does in this same tree."""
        return subprocess.run([sys.executable, '-B', '-c', 'import sys; sys.path.insert(0, %r); import unitraj.datasets' % self.root], capture_output=True, text=True, cwd=self.base, timeout=120)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl98r')
        self.base = os.path.realpath(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def tree(self, real=False):
        return Tree(self.base, real)


class FullInitNotExecuted(Base):
    def test_sentinel_init_files_do_not_run(self):
        """Control: run as a plain import, the same file does write its sentinel.  Through the route it does not."""
        tree = self.tree()
        sentinel = os.path.join(self.base, 'init_ran.txt')
        text = 'with open(%r, "a") as handle:\n    handle.write(__name__)\nraise AssertionError("a full init ran")\n' % sentinel
        tree.write('unitraj/datasets/__init__.py', text)
        tree.write('unitraj/models/__init__.py', text)
        digest = sha(text.encode('utf-8'))
        code, out, err = tree.run(bypassed={'unitraj/datasets/__init__.py': digest, 'unitraj/models/__init__.py': digest})
        self.assertEqual((code, out and out['status']), (0, 'routed'), err)
        self.assertFalse(os.path.exists(sentinel))
        self.assertEqual(sorted(out['record']['bypassed_init']), ['unitraj/datasets/__init__.py', 'unitraj/models/__init__.py'])
        for row in out['record']['bypassed_init'].values():
            self.assertIs(row['executed'], False)
            self.assertEqual(row['note'], 'deliberately not executed')
        self.assertNotEqual(tree.plain_import().returncode, 0)
        self.assertTrue(os.path.exists(sentinel), 'the control must really execute the file')

    def test_real_init_bytes_would_fail_and_are_bypassed(self):
        tree = self.tree()
        code, out, err = tree.run()
        self.assertEqual((code, out and out['status']), (0, 'routed'), err)
        self.assertNotIn('unitraj.datasets.MTR_dataset', out['unitraj_modules'])
        self.assertIn("No module named 'unitraj.datasets.MTR_dataset'", tree.plain_import().stderr)

    def test_a_full_init_loaded_beforehand_stops(self):
        tree = self.tree()
        _code, out, _err = tree.run(preload={'unitraj.datasets': {'__file__': tree.path('unitraj/datasets/__init__.py'), '__path__': [tree.path('unitraj/datasets')]}})
        self.assertEqual(out['status'], 'refused')
        self.assertIn('expected no initialization file', out['refused'])


class Dispatch(Base):
    def recording(self):
        tree = self.tree()
        tree.write('unitraj/datasets/autobot_dataset.py', RECORDING_DATASET)
        tree.write('unitraj/models/autobot/autobot.py', RECORDING_MODEL)
        return tree

    def test_only_autobot_and_upstream_keywords(self):
        code, out, err = self.recording().run(build=True)
        self.assertEqual(code, 0, err)
        self.assertEqual(out['dataset'], {'class': 'AutoBotDataset', 'seen': {'args': 0, 'kwargs': ['config', 'is_validation'], 'is_validation': False}})
        self.assertEqual(out['model'], {'class': 'AutoBotEgo', 'seen': {'args': 0, 'kwargs': ['config']}})

    def test_other_model_names_refused_without_constructing(self):
        tree = self.recording()
        for name in ('wayformer', 'MTR', 'forecast', 'MAE', 'EMP', 'SMART', 'AUTOBOT', ''):
            code, out, err = tree.run(build=True, model_name=name)
            self.assertEqual(code, 0, err)
            for label in ('dataset', 'model'):
                self.assertEqual(out[label].get('code'), train_entry.EXIT_CONFIG, (name, out[label]))
                self.assertIn('only takes model_name autobot', out[label]['refused'])

    def test_upstream_autobot_branch_is_what_the_route_does(self):
        """Read from the real upstream text, so a different binding of those two files could not pass unnoticed."""
        for rel, keywords, cls, imported in (('unitraj/datasets/__init__.py', {'config': 'config', 'is_validation': 'val'}, 'AutoBotDataset', 'from .autobot_dataset import AutoBotDataset'),
                                             ('unitraj/models/__init__.py', {'config': 'config'}, 'AutoBotEgo', 'from unitraj.models.autobot.autobot import AutoBotEgo')):
            with open(os.path.join(REAL_CHAIN, rel), encoding='utf-8') as handle:
                text = handle.read()
            self.assertIn(imported, text)
            tree = ast.parse(text)
            table = next(n.value for n in tree.body if isinstance(n, ast.Assign) and n.targets[0].id == '__all__')
            self.assertEqual({k.value: v.id for k, v in zip(table.keys, table.values)}['autobot'], cls)
            call = next(n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Subscript))
            self.assertEqual({k.arg: k.value.id for k in call.keywords}, keywords)
            self.assertEqual(call.args, [])
        with open(os.path.join(ff.ROOT, 'train_entry.py'), encoding='utf-8') as handle:
            text = handle.read()
        for piece in ("import_module('unitraj.datasets.autobot_dataset').AutoBotDataset", "autobot_module = importlib.import_module('unitraj.models.autobot.autobot')", 'model_class = autobot_module.AutoBotEgo', 'dataset_class(config=config, is_validation=val)', 'model_class(config=config)'):
            self.assertIn(piece, text)

    def test_one_route_for_every_flow(self):
        with open(os.path.join(ff.ROOT, 'train_entry.py'), encoding='utf-8') as handle:
            text = handle.read()
        self.assertEqual(text.count('load_autobot_route('), 2)  # its definition and load_runtime
        self.assertEqual(text.count('rt = load_runtime('), 1)
        self.assertNotIn("import_module('unitraj.datasets')", text)
        self.assertNotIn("import_module('unitraj.models')", text)


class RealDependency(Base):
    def test_missing_dependency_is_still_an_import_error(self):
        tree = self.tree()
        tree.write('unitraj/models/autobot/autobot.py', 'import natten\n\n\nclass AutoBotEgo:\n    pass\n')
        code, out, err = tree.run()
        self.assertEqual(code, 1, out)
        self.assertIsNone(out)
        self.assertIn("ModuleNotFoundError: No module named 'natten'", err)

    def test_missing_third_party_of_the_real_chain_is_an_import_error(self):
        tree = self.tree(real=True)
        shutil.rmtree(tree.path('wandb'))
        code, _out, err = tree.run()
        self.assertEqual(code, 1)
        self.assertIn("No module named 'wandb'", err)

    def test_no_dependency_stand_in_in_the_route(self):
        with open(os.path.join(ff.ROOT, 'train_entry.py'), encoding='utf-8') as handle:
            text = handle.read()
        self.assertNotIn('natten', text)
        self.assertNotIn('ModuleType', text)
        self.assertEqual(text.count('sys.modules[name] = module'), 1)


class PathsAndShas(Base):
    def refused(self, tree, needle, **spec):
        code, out, err = tree.run(**spec)
        self.assertEqual((code, out and out.get('status')), (0, 'refused'), (out, err))
        self.assertEqual(out['code'], train_entry.EXIT_CONFIG)
        self.assertIn(needle, out['refused'])
        return out

    def test_bypassed_init_changed(self):
        tree = self.tree()
        tree.write('unitraj/models/__init__.py', '# changed\n')
        out = self.refused(tree, 'bypassed unitraj/models/__init__.py')
        self.assertEqual(out['unitraj_modules'], [], 'nothing of UniTraj may have been loaded')

    def test_bypassed_init_missing(self):
        tree = self.tree()
        os.remove(tree.path('unitraj/datasets/__init__.py'))
        self.refused(tree, 'bypassed unitraj/datasets/__init__.py')

    def test_chain_file_changed_after_binding(self):
        tree = self.tree()
        bound = tree.bound()
        tree.write('unitraj/datasets/autobot_dataset.py', '# changed\n')
        out = self.refused(tree, 'bound source unitraj/datasets/autobot_dataset.py', bound=bound)
        self.assertEqual(out['unitraj_modules'], [])

    def test_chain_file_not_bound(self):
        for rel in train_entry.AUTOBOT_CHAIN_FILES:
            tree_base = os.path.join(self.base, rel.replace('/', '_'))
            os.makedirs(tree_base)
            tree = Tree(tree_base)
            bound = tree.bound()
            del bound[rel]
            self.refused(tree, 'bound source %s' % rel, bound=bound)

    def test_chain_file_missing(self):
        tree = self.tree()
        bound = tree.bound()
        os.remove(tree.path('unitraj/datasets/types.py'))
        self.refused(tree, 'bound source unitraj/datasets/types.py', bound=bound)

    def test_unlisted_module_in_the_chain_stops_after_import(self):
        tree = self.tree()
        tree.write('unitraj/models/extra.py', 'X = 1\n')
        with open(tree.path('unitraj/models/autobot/autobot.py'), encoding='utf-8') as handle:
            source = handle.read()
        tree.write('unitraj/models/autobot/autobot.py', 'from unitraj.models import extra  # noqa\n' + source)
        bound = tree.bound()
        del bound['unitraj/models/extra.py']
        self.refused(tree, 'bound source unitraj/models/extra.py', bound=bound)

    def test_unlisted_init_that_ran_is_held_to_the_binding(self):
        """models/autobot/__init__.py is not on the fixed list; it runs, so the post-import check must compare it."""
        tree = self.tree()
        bound = tree.bound()
        tree.write('unitraj/models/autobot/__init__.py', 'Y = 1\n')
        self.refused(tree, 'bound source unitraj/models/autobot/__init__.py', bound=bound)

    def test_root_init_appearing_stops(self):
        """Python runs it on `import unitraj`, before any check can look at the module; so the file is looked for first, and it must not run."""
        tree = self.tree()
        sentinel = os.path.join(self.base, 'root_init_ran.txt')
        tree.write('unitraj/__init__.py', 'open(%r, "w").close()\n' % sentinel)
        out = self.refused(tree, 'initialization file appeared')
        self.assertFalse(os.path.exists(sentinel))
        self.assertEqual(out['unitraj_modules'], [])

    def test_second_directory_on_the_path_stops(self):
        tree = self.tree()
        other = os.path.join(self.base, 'other')
        os.makedirs(os.path.join(other, 'unitraj'))
        self.refused(tree, 'several search paths', extra_sys_path=[other])

    def test_namespace_from_outside_stops(self):
        tree = self.tree()
        other = os.path.join(self.base, 'other', 'unitraj')
        os.makedirs(other)
        self.refused(tree, 'is not the bound', preload={'unitraj': {'__path__': [other]}})

    def test_empty_search_path_stops(self):
        self.refused(self.tree(), 'empty search path', preload={'unitraj': {'__path__': []}})

    def test_no_search_path_stops(self):
        self.refused(self.tree(), 'empty search path', preload={'unitraj': {}})

    def test_package_shell_from_outside_stops(self):
        tree = self.tree()
        other = os.path.join(self.base, 'other', 'datasets')
        os.makedirs(other)
        self.refused(tree, 'is not the bound', preload={'unitraj.datasets': {'__path__': [other]}})

    def test_link_in_the_root_leading_out_stops(self):
        tree = self.tree()
        other = os.path.join(self.base, 'linked')
        shutil.move(tree.path('unitraj'), other)
        try:
            os.symlink(other, tree.path('unitraj'), target_is_directory=True)
        except OSError:
            self.skipTest('this account cannot make links here')
        self.refused(tree, 'leads out of the root')


    def test_package_directory_link_stops(self):
        tree = self.tree()
        other = os.path.join(self.base, 'linked_datasets')
        shutil.move(tree.path('unitraj/datasets'), other)
        try:
            os.symlink(other, tree.path('unitraj/datasets'), target_is_directory=True)
        except OSError:
            self.skipTest('this account cannot make links here')
        self.refused(tree, 'leads out of the root')


class ImportReportNamespace(Base):
    def report(self, module, root):
        return env.import_report({'unitraj': module}, {}, None, root)

    def namespace(self, *paths):
        module = types.ModuleType('unitraj')
        module.__path__ = list(paths)
        return module

    def root(self):
        root = os.path.join(self.base, 'root')
        os.makedirs(os.path.join(root, 'unitraj'), exist_ok=True)
        return root

    def test_exact_namespace_is_no_issue_and_gets_no_file(self):
        root = self.root()
        module = self.namespace(os.path.join(root, 'unitraj'))
        report = self.report(module, root)
        self.assertEqual(report['issues'], [])
        self.assertEqual(report['modules']['unitraj'], {'state': 'loaded', 'file': None, 'search_path': [os.path.join(root, 'unitraj')]})
        self.assertFalse(hasattr(module, '__file__') and module.__file__, 'no __file__ may be made up')

    def bad(self, module, root, needle):
        report = self.report(module, root)
        self.assertEqual([i['kind'] for i in report['issues']], [env.OUTSIDE_UNITRAJ_ROOT])
        self.assertIn(needle, report['conflicts'][0])
        issue = report['issues'][0]
        table = [{'kind': env.OUTSIDE_UNITRAJ_ROOT, 'module': 'unitraj', 'real_path': issue['real_path'], 'sha256': issue['sha256']}]
        self.assertTrue(env.evaluate_environment(report['issues'], table)['unmatched'], 'no entry may pass it: there is no file evidence')

    def test_empty_multi_and_outside_are_issues(self):
        root = self.root()
        self.bad(self.namespace(), root, 'empty search path')
        self.bad(self.namespace(os.path.join(root, 'unitraj'), os.path.join(self.base, 'x')), root, 'several search paths')
        self.bad(self.namespace(os.path.join(self.base, 'x')), root, 'is not the bound')

    def test_root_init_is_an_issue_even_with_the_right_path(self):
        root = self.root()
        with open(os.path.join(root, 'unitraj', '__init__.py'), 'w') as handle:
            handle.write('')
        self.bad(self.namespace(os.path.join(root, 'unitraj')), root, 'initialization file appeared')


class RealChain(Base):
    def test_test_data_is_the_retrieved_bytes(self):
        for rel, want in REAL_SHAS.items():
            self.assertEqual(ff.sha_file(os.path.join(REAL_CHAIN, rel)), want, rel)

    def test_real_files_load_through_the_route(self):
        """The real AutoBotDataset and AutoBotEgo modules, through the real base_dataset and base_model.  Nothing of SMART, FMAE, MTR, EMP or Wayformer loads, and natten is never asked for."""
        tree = self.tree(real=True)
        code, out, err = tree.run()
        self.assertEqual((code, out and out['status']), (0, 'routed'), err)
        self.assertEqual(sorted(out['record']['bypassed_init']), sorted(train_entry.BYPASSED_INIT_SHA256))
        for rel in train_entry.AUTOBOT_CHAIN_FILES:
            self.assertEqual(out['record']['chain'][rel], ff.sha_file(tree.path(rel)), rel)
        files = sorted(row['file'] for row in out['record']['loaded'].values())
        self.assertEqual(files, sorted(train_entry.AUTOBOT_CHAIN_FILES + ('unitraj/models/autobot/__init__.py', 'unitraj/models/base_model/__init__.py', 'unitraj/utils/__init__.py')))
        self.assertIs(out['natten_loaded'], False)
        for name in out['unitraj_modules']:
            for other in ('smart', 'fmae', 'mtr', 'emp', 'wayformer', 'SMART', 'MTR', 'EMP'):
                self.assertNotIn(other, name)

    def test_real_constructor_takes_the_route_arguments(self):
        """A real AutoBotEgo object from the real yaml values, built with config=config.  Construction only: no forward and no training."""
        tree = self.tree(real=True)
        script = os.path.join(self.base, 'construct.py')
        with open(script, 'w', encoding='utf-8') as handle:
            handle.write(CONSTRUCT)
        done = subprocess.run([sys.executable, '-B', '-W', 'ignore', script, ff.ROOT, tree.root, json.dumps(tree.bound()), os.path.join(REAL_CHAIN, 'autobot.yaml')],
                              capture_output=True, encoding='utf-8', errors='replace', cwd=self.base, timeout=300)
        self.assertEqual(done.returncode, 0, done.stderr[-2000:])
        out = json.loads(done.stdout.splitlines()[-1])
        self.assertEqual(out['class'], 'AutoBotEgo')
        self.assertIn('BaseModel', out['bases'])
        self.assertGreater(out['params'], 0)


CONSTRUCT = r'''import json, re, sys
sys.path.insert(0, sys.argv[1])
sys.path.insert(1, sys.argv[2])
import train_entry
record, build_dataset, build_model = train_entry.load_autobot_route({'unitraj_root': sys.argv[2], 'bound_source_sha256': json.loads(sys.argv[3])})


class C(dict):
    __getattr__ = dict.__getitem__


cfg = C(method=C(model_name='autobot'), future_len=60, past_len=21)
with open(sys.argv[4], encoding='utf-8') as handle:
    for line in handle:
        m = re.match(r'^(\w+):\s*([^#\n]*)', line)
        if m and m.group(2).strip():
            v = m.group(2).strip()
            try:
                cfg[m.group(1)] = float(v) if '.' in v else int(v)
            except ValueError:
                cfg[m.group(1)] = v
model = build_model(cfg)
print(json.dumps({'class': type(model).__name__, 'params': sum(p.numel() for p in model.parameters()), 'bases': [b.__name__ for b in type(model).__mro__]}))
'''


class ThroughTheLauncher(Base):
    """A real launcher start on the real files, as T1 runs it, stand-ins only for third-party packages."""

    def launch(self, tree):
        import test_imports_only as ti
        case = ti.Base('doc')
        case.setUp()
        self.addCleanup(case.tearDown)
        doc = case.doc(unitraj_root=tree.root, bound_source_sha256=tree.bound())
        return case.launch(doc, '--stop-after', 'imports')

    def test_t1_reaches_the_import_report_on_the_real_chain(self):
        code, out = self.launch(self.tree(real=True))
        self.assertEqual(code, train_entry.EXIT_ENV_STOP, out)  # the stand-ins have no metadata, so the empty table stops here, after the report
        route = out['import_report']['autobot_route']
        self.assertEqual(route['bypassed_init']['unitraj/models/__init__.py']['note'], 'deliberately not executed')
        self.assertIn('unitraj.models.autobot.autobot', route['loaded'])
        self.assertIs(out['import_report']['modules']['unitraj']['file'], None)
        self.assertEqual(len(out['import_report']['modules']['unitraj']['search_path']), 1)
        self.assertEqual([i for i in out['environment']['raw_issues'] if i['kind'] == env.OUTSIDE_UNITRAJ_ROOT], [], 'the namespace package is no longer judged outside')

    def test_t1_missing_dependency_is_rc_one_with_the_real_message(self):
        tree = self.tree(real=True)
        shutil.rmtree(tree.path('wandb'))
        code, out = self.launch(tree)
        self.assertEqual(code, 1)
        self.assertIn("No module named 'wandb'", out if isinstance(out, str) else json.dumps(out))


if __name__ == '__main__':
    unittest.main()
