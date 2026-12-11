"""Exercise the generated send function with interrupted source and receiver fixtures."""

import ast
import hashlib
import json
import shlex
import subprocess
import tempfile
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent.parent / 'supp12_spooled_r5_20261202'


def main():
    tree = ast.parse((HERE / 'relay_pc_r5.py').read_text(encoding='utf8'))
    definitions = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))]
    space = dict(globals(), REMOTE='/tmp3/thsxw_cl722_supp06_20261129/relay_receipt_142_r4.py', FLOOR=2**20,
                 time=SimpleNamespace(monotonic=lambda: 1000, sleep=lambda seconds: None),
                 ssh=lambda host, command: [host, command])
    import os
    space['os'] = os
    exec(compile(ast.Module(body=definitions, type_ignores=[]), 'r5_fixture', 'exec'), space)
    source = b'the exact source bytes for a range'
    offset = 6308233216
    partial_calls = []
    pieces = [(source[:5], 255, b'interruption'), (source[5:], 0, b'')]
    def fetch(path, start, amount):
        partial_calls.append((start, amount))
        return pieces.pop(0)
    uploads = []
    fail_upload = True
    def upload(command, stdin, **kwargs):
        nonlocal fail_upload
        data = stdin.read()
        uploads.append(data)
        if fail_upload:
            fail_upload = False
            return SimpleNamespace(returncode=255, stdout=b'', stderr=b'interrupted receiver')
        fact = {'name':'0.h5','offset':offset,'bytes':len(source),'cap':32*2**20,
                'sha256':hashlib.sha256(data).hexdigest(),'physical':'new range'}
        return SimpleNamespace(returncode=0, stdout=b'SUPP08_RELAY_142 ' + json.dumps(fact).encode(), stderr=b'')
    with tempfile.TemporaryDirectory(prefix='cl722-spooled-') as temp:
        space.update(HERE=Path(temp), fetch_piece=fetch, subprocess=SimpleNamespace(run=upload, TimeoutExpired=subprocess.TimeoutExpired))
        send = space['send']
        try:
            send('train-s02-batch-0017',1,'source','0.h5',offset,len(source),32*2**20)
        except space['RouteError']:
            pass
        else:
            raise AssertionError('Failed destination was accepted')
        assert partial_calls == [(offset, len(source)), (offset + 5, len(source) - 5)]
        assert (Path(temp)/'source_cache'/f'train-s02-batch-0017-0.h5-{offset}.bin').read_bytes() == source
        receipt = send('train-s02-batch-0017',1,'source','0.h5',offset,len(source),32*2**20)
        assert len(partial_calls) == 2 and uploads == [source, source]
        assert receipt['sha256'] == hashlib.sha256(source).hexdigest()
        assert list((Path(temp)/'source_cache').iterdir()) == []
        command = space['request']('chunk','train-s02-batch-0017',1,{})
        assert '--kill-after=5s 420s' in command[-1]
    result={'result':'PASS','cases':['partial source resumes its exact byte offset',
        'complete range cached before destination launch','destination failure retains source cache',
        'destination retry does not read source again','source cache digest equals receiver receipt',
        'cache released after certified acceptance','remote receiver owns its 420 second deadline']}
    with (HERE/'local_send_check.json').open('x',encoding='utf8') as stream:
        json.dump(result,stream,indent=2)
    print(json.dumps(result))


if __name__ == '__main__':
    main()
