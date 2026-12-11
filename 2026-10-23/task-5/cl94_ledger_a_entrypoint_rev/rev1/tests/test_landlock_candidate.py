"""Pure logic of the CANDIDATE Landlock shell: whitelist rules only.  Real denial tests are in wsl_landlock_sentinel.py."""
import ast
import os
import unittest

import fixture_factory as ff
import landlock_shell_candidate as ll

FORBIDDEN = ['/srv/project/data/h5/sentinel-root']
PROJECT = '/srv/project'


def check(read, write=()):
    return ll.validate_whitelist(list(read), list(write), FORBIDDEN, PROJECT)


class WhitelistTests(unittest.TestCase):
    def test_exact_roots_accepted(self):
        self.assertEqual(check(['/srv/project/data/h5/train-root-1', '/usr'], ['/srv/project/runtime/out']), [])

    def test_whitelist_parent_of_forbidden_rejected(self):
        self.assertTrue(any('contains forbidden root' in p for p in check(['/srv/project/data/h5'])))
        self.assertTrue(any('contains forbidden root' in p for p in check(['/srv/project/data'])))
        self.assertTrue(any('inside forbidden root' in p for p in check(['/srv/project/data/h5/sentinel-root/x'])))
        self.assertTrue(check(['/srv/project/data/h5/sentinel-root']))
        self.assertEqual(check(['/srv/project/data/h5/sentinel-root-2']), [], 'a sibling with a shared prefix is not its parent')

    def test_whitelist_root_rejected(self):
        self.assertTrue(any('filesystem root' in p for p in check(['/'])))
        self.assertTrue(any('project root' in p for p in check([PROJECT])))
        self.assertTrue(any('project root' in p for p in check(['/srv'])))
        self.assertTrue(check([], ['/srv/project']), 'a write path is held to the same rule')

    def test_whitelist_not_normalized_rejected(self):
        for bad in ('relative/path', '/srv/project/data/../data/h5', '/srv/project/x/', '/srv//project/x'):
            self.assertTrue(any('normalized' in p for p in check([bad])), bad)

    def test_forbidden_roots_must_be_listed(self):
        self.assertTrue(any('forbidden_roots must be listed' in p for p in ll.validate_whitelist(['/usr'], [], [], PROJECT)))

    def test_candidate_marked_and_standalone(self):
        path = os.path.join(ff.ROOT, 'landlock_shell_candidate.py')
        with open(path, encoding='utf-8') as handle:
            text = handle.read()
        self.assertTrue(ast.get_docstring(ast.parse(text)).startswith('CANDIDATE, NOT DEPLOYED'))
        self.assertIn('不是全程访问审计', text)
        self.assertIn('服务器重启', ''.join(open(os.path.join(ff.DELIVERY, 'RUN_CONFIG_TEMPLATE_v2.json'), encoding='utf-8')))
        for node in ast.walk(ast.parse(text)):
            if isinstance(node, ast.Import):
                self.assertFalse({a.name for a in node.names} & {'supervisor', 'train_entry', 'entry_config'})
            if isinstance(node, ast.ImportFrom):
                self.fail('stdlib imports only, found from %s' % node.module)

    def test_read_rights_are_restricted_at_every_abi(self):
        for abi in (1, 2, 3, 4):
            rights = ll.rights_for(abi)
            self.assertEqual(rights & ll.READ_RIGHTS, ll.READ_RIGHTS)


if __name__ == '__main__':
    unittest.main()
