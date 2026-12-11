# -*- coding: utf-8 -*-
"""CL v0.98 T8 r2: the check of the final table must fail on each kind of difference.  Copies of the table are changed in a temporary directory; the real table and its check file are not touched.  Run: python -B tests/test_verify_final.py"""
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import verify_t8_roots_final as V  # noqa: E402

TABLE = json.loads((HERE / 'T8_ROOTS_FINAL.json').read_bytes().decode('utf-8'))


def run(doc):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 't.json'
        path.write_text(json.dumps(doc), encoding='utf-8')
        with redirect_stdout(io.StringIO()):
            code = V.main(str(path), str(Path(tmp) / 'v.json'))
        return code, json.loads((Path(tmp) / 'v.json').read_text(encoding='utf-8'))


class Verify(unittest.TestCase):
    def test_the_real_table_passes(self):
        code, out = run(TABLE)
        self.assertEqual((code, out['failed']), (0, 0))
        self.assertGreater(out['total'], 300)

    def fails(self, change, part):
        doc = json.loads(json.dumps(TABLE))
        change(doc)
        code, out = run(doc)
        self.assertEqual(code, 1)
        self.assertTrue([f for f in out['failures'] if part in f['check']], [f['check'] for f in out['failures']])

    def test_each_kind_of_difference(self):
        self.fails(lambda d: d['freeze_record'].update(sha256='0' * 64), 'freeze record named: SHA')
        self.fails(lambda d: d['freeze_record'].update(path='x'), 'freeze record named: path')
        self.fails(lambda d: d.update(status='PENDING'), 'table status')
        self.fails(lambda d: d.update(pending_per_batch={}), 'table status')
        self.fails(lambda d: d['roots'].pop(), '20 roots')
        self.fails(lambda d: d['roots'].reverse(), '20 roots')
        self.fails(lambda d: d['roots'][2].update(h5_dir=d['roots'][2]['h5_dir'][:-3]), '0003 root')
        self.fails(lambda d: d['roots'][4].update(token='x'), '0005 token')
        self.fails(lambda d: d['roots'][4].update(S=1), '0005 S')
        self.fails(lambda d: d['roots'][4].update(h_count=1), '0005 S')
        self.fails(lambda d: d['roots'][4].update(A=1), '0005 A')
        self.fails(lambda d: d['roots'][4].update(class_I=0), '0005 class I')
        self.fails(lambda d: d['roots'][9].update(artifact_sha256='0' * 64), '0010 0.h5 SHA = candidate')
        self.fails(lambda d: d['roots'][9].update(provenance_sha256='0' * 64), '0010 provenance.jsonl SHA = candidate')
        self.fails(lambda d: d['roots'][0].update(file_list_sha256='0' * 64), '0001 file_list.pkl SHA = candidate')
        self.fails(lambda d: d['roots'][0].update(artifact_sha256='0' * 64), '0001 0.h5 SHA = candidate')
        self.fails(lambda d: d['roots'][7]['basis'].update(sha256='0' * 64), '0008 basis = basis table')
        self.fails(lambda d: d['roots'][6].update(basis_kind='batch receipt, PASS + COMMITTED'), '0007 basis kind')
        self.fails(lambda d: d.update(n=1), 'N = 705,832')
        self.fails(lambda d: d.update(steps=5514), 'steps and tail')
        self.fails(lambda d: d['basis_table'].update(sha256='0' * 64), 'basis table named')
        self.fails(lambda d: d['csha']['results'].update(sha256='0' * 64), 'CSHA results named')


if __name__ == '__main__':
    unittest.main()
