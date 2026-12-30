"""PC-only. Load only the three named, hash-checked ordinary source files."""
from hashlib import sha256
from pathlib import Path
import sys
from types import ModuleType

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[3]
sys.path.insert(0, str(HERE))
from locate_reader29i import locate

# Independent expectations from the coordinator's C807, C815, C841.
SOURCES = {
    'file29': (T5 / 'cl1331_wf_nuplan_142/primary_29a/file29.py',
               'a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205'),
    'service_link': (T5 / 'cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py',
                     '054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b'),
    'reader_edge29h': (HERE.parent / 'reader_edge29h.py',
                       'bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5'),
}


class Surface:
    def current(self):
        raise AssertionError('current called')

    def locate(self):
        raise AssertionError('locate called')


class WrongArgument(Surface):
    def current(self, batch):
        raise AssertionError('method called')


class Descriptor(Surface):
    @property
    def locate(self):
        raise AssertionError('descriptor touched')


def run(out):
    def check(label, observed, expected):
        print(label, 'observed', observed, 'expected', expected, file=out, flush=True)
        if observed != expected:
            raise AssertionError(label)

    empty = locate()
    check('registry omitted', empty['registry'], {'status': 'NOT_SUPPLIED'})
    check('no automatic import', empty['modules'], {k: {'status': 'NOT_LOADED'} for k in SOURCES})
    records = {}
    for name, (path, expected) in SOURCES.items():
        raw = path.read_bytes()
        check(name, sha256(raw).hexdigest(), expected)
        mod = ModuleType(name)
        mod.__file__ = str(path)
        sys.modules[name] = mod
        exec(compile(raw, str(path), 'exec'), mod.__dict__)
        records[name] = (mod, raw)

    actual = locate(registry_type=Surface, loader_records=records)
    check('runtime', (actual['python'], actual['version'], actual['platform']),
          (sys.executable, tuple(sys.version_info[:3]), sys.platform))
    for name, (path, expected) in SOURCES.items():
        check(name + ' version', actual['modules'][name],
              {'file': str(path), 'sha256': expected, 'status': 'MATCH'})
    check('shape', actual['registry'], {'current': 'SIGNATURE_ONLY', 'locate': 'SIGNATURE_ONLY'})
    check('no live inference', actual['service_availability'], 'UNVERIFIED')
    check('extra argument', locate(registry_type=WrongArgument)['registry']['current'], 'INCOMPATIBLE')
    check('descriptor', locate(registry_type=Descriptor)['registry']['locate'], 'UNVERIFIED')

    reader, raw = records['reader_edge29h']
    for record, expected in [(None, 'NO_LOADER_BYTES'), ((reader, raw + b' '), 'MISMATCH'),
                             ((ModuleType('reader_edge29h'), raw), 'UNBOUND_RECORD')]:
        changed = dict(records, reader_edge29h=record)
        check('loader', locate(loader_records=changed)['modules']['reader_edge29h']['status'], expected)
    print('RESULT: PASS', file=out)


if __name__ == '__main__':
    with (HERE / 'records/first.txt').open('x', encoding='utf8') as output:
        run(output)
