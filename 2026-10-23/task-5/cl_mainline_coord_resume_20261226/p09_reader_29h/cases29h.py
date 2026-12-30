"""Local incremental acceptance only. No writer, scoring, or parent invocation."""
from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path
import sys
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1] / 'cl1331_wf_nuplan_142'
RECORDS = HERE / 'records'
sys.path[:0] = [str(HERE), str(BASE / 'primary_29a'), str(BASE / 'evidence_link_pc_1228')]

import file29
import service_link
from reader29h import Permit, Reader


def equal(label, observed, expected):
    print(label, 'observed', observed, 'expected', expected, flush=True)
    if observed != expected:
        raise AssertionError(label)


def digest(raw):
    return sha256(raw).hexdigest()


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':')).encode('ascii')


def new(path, raw):
    with path.open('xb') as stream:
        stream.write(raw)


def fixture(directory, fields, payload):
    directory.mkdir()
    attempt = digest(encode(fields))
    new(directory / 'attempt', attempt.encode('ascii'))
    results = {}
    for kind in ('primary', 'prior', 'forced', 'bilateral'):
        raw = payload + kind.encode('ascii')
        marker = encode([attempt, kind, digest(raw), len(raw)])
        new(directory / (kind + '.body'), raw)
        new(directory / (kind + '.commit'), marker)
        results[kind] = (kind, digest(marker), digest(raw), raw)
    return results


def main():
    fields = dict(domain='Wayformer/nuPlan/7b', batch='toy-issue', generation=1,
                  package='pkg-A', keys='ordered-A-B', day='day-A',
                  systems=((20261006, 'a'), (20261007, 'b'), (20261008, 'c')),
                  software=(('toy', 'v1'),), writer_id='toy-host', reader_id='toy-reader',
                  external=tuple((name, 'v1') for name in (
                      'host', 'p7', 'codec', 'predictions', 'retention', 'means',
                      'writer', 'reader', 'lease', 'prior_receipts')))
    expected = service_link.Binding(**fields)
    request = service_link.Binding(**fields)
    home = RECORDS / 'original'
    other = RECORDS / 'other'
    outputs = fixture(home, fields, b'\x00A\xff')
    alternate = fixture(other, fields, b'\x00B\xff')
    info = home.stat()
    grant = Permit(expected, 'primary', home, info.st_dev, info.st_ino, True)
    source = SimpleNamespace(current=lambda: grant, locate=lambda: home)
    reader = Reader(service_link, source, 'toy-reader')
    equal('principal', reader.identity, 'toy-reader')
    for kind, fields_out in outputs.items():
        grant = replace(grant, purpose=kind)
        result = reader.lookup(request, kind)
        equal(kind + ' independent binding', result[0] is expected, True)
        equal(kind + ' tuple tail', result[1:], fields_out)

    grant = replace(grant, purpose='primary')
    def reject(label, reason, query=request, kind='primary'):
        try:
            reader.lookup(query, kind)
        except file29.Stop as exc:
            equal(label, str(exc), reason)
        else:
            raise AssertionError(label + ' unexpectedly returned')

    reject('generation', 'request binding', replace(request, generation=2))
    reject('version', 'request binding', replace(request, software=(('toy', 'v2'),)))
    reject('ordered keys', 'request binding', replace(request, keys='ordered-B-A'))
    reject('purpose', 'purpose', kind='forced')
    grant = replace(grant, authorized=False)
    reject('withdrawn', 'authorization')
    grant = replace(grant, authorized=True)
    # Control: even the alternate body's marker and full attempt are consistent.
    equal('alternate internally consistent',
          file29.observe(other, expected, 'primary', 'toy-reader')[1:], alternate['primary'])
    source.locate = lambda: other
    reject('alternate lookup only', 'unregistered address')
    source.locate = lambda: home
    grant = replace(grant, inode=info.st_ino + 1)
    reject('replaced directory', 'directory identity')
    grant = replace(grant, inode=info.st_ino)
    states = iter((grant, replace(grant, authorized=False)))
    source.current = lambda: next(states)
    reject('withdrawn before return', 'authorization changed')
    print('RESULT: PASS')


if __name__ == '__main__':
    with (RECORDS / 'first.txt').open('x', encoding='utf-8') as output:
        sys.stdout = output
        main()
