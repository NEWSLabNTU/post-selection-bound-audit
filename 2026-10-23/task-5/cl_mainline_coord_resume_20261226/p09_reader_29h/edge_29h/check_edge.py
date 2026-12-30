"""Incremental local checks of the second reader registration only."""
from dataclasses import asdict, replace
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = ROOT / 'cl1331_wf_nuplan_142'
RECORDS = HERE / 'records'
sys.path[:0] = [str(HERE), str(BASE / 'primary_29a'), str(BASE / 'evidence_link_pc_1228')]

import file29
import reader_edge29h as edge
import service_link as service


def digest(raw):
    return sha256(raw).hexdigest()


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':')).encode('ascii')


class Registry:
    def __init__(self, first, second):
        self.directory = first.directory
        self.entries = iter((first, second))
        self.reads = 0

    def current(self):
        self.reads += 1
        return next(self.entries)

    def locate(self):
        return self.directory


def check(out, label, actual, expected):
    print(label, 'observed', actual, 'expected', expected, file=out, flush=True)
    if actual != expected:
        raise AssertionError(label)


def run(out):
    binding = service.Binding(
        'Wayformer/nuPlan/7b', 'toy-edge', 1, 'pkg', 'key-sequence', 'day',
        ((20261006, 'vA'), (20261007, 'vB'), (20261008, 'vC')),
        (('fixture', 'v1'),), tuple((name, 'v1') for name in service.EXTERNAL),
        'toy-host', 'toy-reader')
    directory = RECORDS / 'toy'
    directory.mkdir()
    info = directory.stat()
    first = edge.Permit(binding, 'primary', directory, info.st_dev, info.st_ino, True)
    valid = replace(first, binding=replace(binding))
    attempt = digest(encode(asdict(binding)))
    raw = b'\xffedge\x00'
    marker = encode([attempt, 'primary', digest(raw), len(raw)])
    for name, value in [('attempt', attempt.encode('ascii')), ('primary.body', raw),
                        ('primary.commit', marker)]:
        with (directory / name).open('xb') as stream:
            stream.write(value)

    def lookup(second):
        registry = Registry(first, second)
        reader = edge.Reader(service, registry, 'toy-reader')
        try:
            return reader.lookup(replace(binding), 'primary')
        except file29.Stop as exc:
            if registry.reads != 2:
                raise AssertionError('wrong refusal stage') from exc
            return str(exc)

    check(out, 'fresh equivalent permit', lookup(valid),
          (binding, 'primary', digest(marker), digest(raw), raw))
    boolean = replace(valid, binding=replace(binding, generation=True))
    check(out, 'equality control', boolean == first, True)
    check(out, 'generation True', lookup(boolean), 'registered scope')
    check(out, 'withdrawn', lookup(replace(valid, authorized=False)), 'authorization')
    check(out, 'integer authority', lookup(replace(valid, authorized=1)), 'authorization')
    check(out, 'missing permit', lookup(None), 'authorization')
    check(out, 'missing binding', lookup(replace(valid, binding=None)), 'binding type')
    # Equal numeric member under Python equality, different original JSON bytes.
    members = ((20261006.0, 'vA'),) + binding.systems[1:]
    changed = replace(valid, binding=replace(binding, systems=members))
    check(out, 'member equality control', changed == first, True)
    check(out, 'member encoding', lookup(changed), 'binding changed')
    check(out, 'directory id', lookup(replace(valid, inode=first.inode + 1)), 'directory changed')
    print('RESULT: PASS', file=out)


if __name__ == '__main__':
    with (RECORDS / 'first.txt').open('x', encoding='utf-8') as output:
        run(output)
