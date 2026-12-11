"""Rehearse the new relay paths locally and create a hash-bound deployment candidate."""

import hashlib
import io
import json
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import relay_pc_08_candidate as pc
import relay_receipt_142_candidate as receiver


HERE = Path(__file__).resolve().parent


def sha(data):
    return hashlib.sha256(data).hexdigest()


def refused(action, text):
    try:
        action()
    except (ValueError, EOFError) as error:
        assert text in str(error), str(error)
    else:
        raise AssertionError('Unexpectedly accepted bad case: ' + text)


def rehearse():
    base = {'config_sha256': receiver.CONFIG_SHA, 'card': 'gpu1', 'pid': receiver.PID}
    active = {**base, 'state': 'running'}
    final = {**base, 'state': 'finished', 'ended': 'recorded', 'result': {'status': 'finished', 'exit_code': 0}}
    assert receiver.guard_mode(active, True) == 'active'
    assert receiver.guard_mode(final, False) == 'normal_completion'
    refused(lambda: receiver.guard_mode({**final, 'result': {'status': 'finished', 'exit_code': 1}}, False), 'lacks an active')
    refused(lambda: receiver.guard_mode(active, False), 'lacks an active')
    assert pc.CAP == receiver.CAP == 12 * 2**20
    with patch.object(pc, 'control', return_value={'guard_mode': 'active', 'change': .11, 'during': {'steps': 8}}):
        assert pc.updated_cap(io.StringIO(), 'test', 1, pc.CAP, {}, {}) == 9 * 2**20
        refused(lambda: pc.updated_cap(io.StringIO(), 'test', 1, pc.FLOOR, {}, {}), 'minimum transfer rate')

    expected = {'0.h5': b'abcdefgh', 'file_list.pkl': b'ijk', 'record_digests.jsonl': b'lm'}
    plan = {'files': {name: {'bytes': len(content), 'sha256': sha(content)} for name, content in expected.items()},
            'prefix': [{'name': '0.h5', 'offset': 0, 'bytes': 4, 'sha256': sha(b'abcd')}], 'free_floor': 0}
    sample = {'offset': 0, 'steps': 96, 'median_s': .4, 'mode': 'active'}
    during = {'guard_mode': 'active', 'change': .01, 'during': {'steps': 8, 'median_s': .404}, 'baseline': sample}
    with tempfile.TemporaryDirectory(prefix='cl722-relay-synthetic-') as tmp:
        root = Path(tmp).resolve()
        old = root / 'train-s02-batch-0009'
        old.mkdir()
        (old / '0.h5').write_bytes(b'abcdXXXX')
        new = root / 'continuation'
        with patch.multiple(receiver, OLD=root, ROOT=new, CHUNK=4, BLOCK=2, guard=lambda: 'active',
                            mark=lambda: sample, compare=lambda a,b: during):
            folder = new / 'train-s02-batch-0009-a1'
            assert receiver.open_batch(folder, plan)['received'] == []

            def send(name, start, payload, length):
                with patch.object(sys, 'stdin', SimpleNamespace(buffer=io.BytesIO(payload))):
                    return receiver.receive(folder, {'name': name, 'offset': start, 'bytes': length, 'cap': receiver.CAP})

            refused(lambda: send('0.h5', 4, b'ef', 4), 'ended early')
            assert not receiver.receipt(folder, '0.h5', 4).exists()
            assert send('0.h5', 4, b'efgh', 4)['sha256'] == sha(b'efgh')
            assert len(list((folder/'streams').glob('0.h5.4.*.bin'))) == 2
            for name in ('file_list.pkl', 'record_digests.jsonl'):
                send(name, 0, expected[name], len(expected[name]))
            outcome = receiver.verify(folder, receiver.CAP, sample)
            assert outcome['files'] == plan['files']
            assert (old / '0.h5').read_bytes() == b'abcdXXXX'
            assert Path(outcome['paths']['0.h5']).read_bytes() == b'abcdefgh'
            assert receiver.verify(folder, receiver.CAP, sample) == outcome
    return {'tests': ['active and normal completion guard', 'lost/interrupted guard refuses', '12 MiB/s cap',
                      '10% exceed reduces and floor stops', 'short stream retains file and retries with a new name',
                      'old prefix untouched and final three files digest-checked'], 'result': 'PASS'}


def save(name, content):
    with (HERE / name).open('xb') as stream:
        stream.write(content)
    print(name, sha(content))


def main():
    result = rehearse()
    save('relay_candidate_selftest.json', (json.dumps(result, indent=2) + '\n').encode())
    source = (HERE / 'relay_receipt_142_candidate.py').read_bytes()
    assert source.endswith(b'\n') and b'\r' not in source
    stage = b"""nvidia-smi -L
set -euo pipefail
date -Ins
test "$(id -u)" = 1000090
cd /tmp3/thsxw_cl722_supp06_20261129
test ! -e relay_receipt_142_candidate.py
umask 077
set -C
cat > relay_receipt_142_candidate.py <<'SUPP08_RECEIVER_SOURCE'
"""
    stage += source + f"SUPP08_RECEIVER_SOURCE\nprintf '%s  %s\\n' {sha(source)} relay_receipt_142_candidate.py | sha256sum -c -\ndate -Ins\n".encode()
    save('stage_relay_receiver_142_candidate.sh', stage)
    for script in ('relay_receipt_142_candidate.py', 'relay_pc_08_candidate.py'):
        print(script, sha((HERE / script).read_bytes()))


if __name__ == '__main__':
    main()
