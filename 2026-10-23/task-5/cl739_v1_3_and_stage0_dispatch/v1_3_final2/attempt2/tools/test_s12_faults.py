import json
import os
import sys
from pathlib import Path

from tests import test_cl739_supp08_r2 as t8
from tests import test_cl739_supp09_r3_fix1 as t9

class FaultTests(t8.S8Base):
    def test_record_writer(self):
        for code in (os.environ['S12_BASE'], t8.CODE):
            for mode in ('error', 'stall'):
                out = self.out(mode)
                marker = out + '.marker'
                cmd = [sys.executable, '-B', str(Path(__file__).with_name('s12_fault.py')), mode, marker]
                cmd += self.ident_args(out, extra=['--test-inject', 's07:sigblock', '--s07-timeout-s', str(t9.SHORT_S)])
                took, ignored, rc = t9.ends_within(cmd, code, out + '.stderr', t9.LIMIT_S)
                expected = code == t8.CODE
                print(code, mode, 'elapsed', took, 'expected bounded', expected, 'rc', rc, flush=True)
                self.assertEqual(Path(marker).read_text(), mode)
                self.assertTrue(ignored)
                self.assertEqual(rc, -9)
                self.assertTrue(Path(out, 'DONE.json').is_file())
                self.assertFalse(Path(out, t8.NAME).exists())
                if expected:
                    self.assertIsInstance(took, float)
                    self.assertLessEqual(took, t9.LIMIT_S)
                else:
                    self.assertIsNone(took)

    def test_interrupted_publication(self):
        for code in (os.environ['S12_BASE'], t8.CODE):
            for name in ('DONE.json', 'MANIFEST.json'):
                out = self.out('publish')
                marker = out + '.marker'
                cmd = [sys.executable, '-B', str(Path(__file__).with_name('s12_fault.py')), name, marker]
                proc = t9.chain_like(cmd + self.ident_args(out), code, out + '.stderr')
                self.assertEqual(proc.wait(timeout=900), -9)
                self.assertEqual(Path(marker).read_text(), name)
                final = Path(out, name)
                broken = code != t8.CODE
                print(code, name, 'visible', final.exists(), 'expected', broken, flush=True)
                self.assertEqual(final.exists(), broken)
                if broken:
                    self.assertEqual(final.read_bytes(), b'{')
                    if name == 'DONE.json':
                        with self.assertRaises(json.JSONDecodeError):
                            t8.P28Injections.judge(self, out, '', -9)
                else:
                    self.assertFalse(Path(out, 'MANIFEST.json').exists())
                    self.assertEqual(Path(out, 'DONE.json').exists(), name == 'MANIFEST.json')
                    want = 'complete' if name == 'MANIFEST.json' else 'engineering_failure'
                    self.assertEqual(t8.P28Injections.judge(self, out, '', -9), (want, False, 1))
