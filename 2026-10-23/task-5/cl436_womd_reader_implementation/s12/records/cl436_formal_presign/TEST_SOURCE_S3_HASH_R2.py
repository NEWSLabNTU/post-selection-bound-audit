"""Exercise the pinned source hasher on fabricated files only."""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import tempfile
from unittest.mock import patch


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('script_sha256')
    args = parser.parse_args()
    script = Path(__file__).resolve().with_name('SOURCE_S3_HASH_R2.py')
    if sha(script.read_bytes()) != args.script_sha256:
        raise ValueError('test script pin differs')
    spec = importlib.util.spec_from_file_location('cl436_source_s3_fixture', script)
    s3 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(s3)
    cases = {}
    with tempfile.TemporaryDirectory(prefix='cl436_s3_fabricated_') as t:
        root = Path(t).resolve()
        d = root/'00000'
        d.mkdir()
        path = d/'fabricated.pkl'
        payload = bytes(range(256)) * (s3.CHUNK // 256) + b'\x80\xff not a serialized record'
        path.write_bytes(payload)
        expected = s3.snapshot(path.stat())
        raw_open, raw_read = os.open, os.read
        with patch.object(s3.os, 'open', wraps=raw_open) as op, patch.object(s3.os, 'read', wraps=raw_read) as rd:
            actual = s3.digest_source(path, expected)
            assert actual == sha(payload) and op.call_count == 1 and rd.call_count == 2
            cases['multi_chunk_binary'] = {'expected_sha256':sha(payload),'actual_sha256':actual,
                                           'source_opens':op.call_count,'chunks':rd.call_count}

        wrong = (*expected[:-1], expected[-1]-1)
        with patch.object(s3.os, 'open', wraps=raw_open) as op:
            try:
                s3.digest_source(path, wrong)
            except s3.Hold as exc:
                assert exc.evidence['phase'] == 'before_path' and op.call_count == 0
                cases['mismatch_before'] = {'phase':exc.evidence['phase'],'source_opens':op.call_count}
            else:
                raise AssertionError('changed baseline passed')

        def read_then_change(fd, size):
            result = raw_read(fd, size)
            os.utime(path, ns=(expected[-1], expected[-1]+2_000_000_000))
            return result

        with patch.object(s3.os, 'read', side_effect=read_then_change), patch.object(s3.os, 'open', wraps=raw_open) as op:
            try:
                s3.digest_source(path, expected)
            except s3.Hold as exc:
                assert exc.evidence['phase'] == 'after_descriptor' and op.call_count == 1
                cases['mutation_during_read'] = {'phase':exc.evidence['phase'],'source_opens':op.call_count}
            else:
                raise AssertionError('mid-read change passed')

        plan = {'root':str(root),'fields':list(s3.FIELDS),'s1_sha256':'0'*64,'s2_sha256':'1'*64,
                'files':{'fake':{'path':str(path),'stat':list(s3.snapshot(path.stat()))}}}
        assert len(s3.read_set(plan, root, 1)) == 1
        plan['files']['fake']['path'] = str(root.parent/'00000/fabricated.pkl')
        try:
            s3.read_set(plan, root, 1)
        except ValueError:
            cases['out_of_scope'] = {'refused':True}
        else:
            raise AssertionError('out-of-scope source accepted')
    print(json.dumps({'script_sha256':args.script_sha256,'cases':cases,'result':'pass'},sort_keys=True))


if __name__ == '__main__':
    main()
