"""Local checks of the passive locator only. No P09 module execution."""
from pathlib import Path
from types import ModuleType
from hashlib import sha256
from importlib.util import spec_from_file_location, module_from_spec
import json
import struct
import sys
import traceback

D = Path(__file__).resolve().parent
ROOT = D.parents[4]
EXTRA = {"host29h":1015,"file29":1016,"connect29":1017,"service_link":1018,"writer29d_py39":1021,"budget29d_py39":1022,"resource29g":1023,"host":1028,"p7":1029}
PORTS = ('current', 'site.enter', 'lease.valid', 'lease.release', 'emit',
         'site.encode', 'site.ret.save', 'site.means.save', 'site.check_saved',
         'site.predictions.check', 'site.open_new', 'site.open_means')
SYMBOLS = {'host29h': 'Host241', 'host': 'Host', 'p7': 'P7', 'connect29': 'run',
           'file29': 'Writer', 'service_link': 'consume', 'parent': 'run',
           'writer29d_py39': 'LengthMeter', 'budget29d_py39': 'Shape', 'resource29g': 'estimate'}


def check(key, actual, wanted):
    print(key, 'observed', actual, 'expected', wanted, file=out, flush=True)
    if actual != wanted:
        raise AssertionError(key)


def main():
    # The PC paths are only in this test. Never load any pinned application.
    table = {}
    for line in (D/'inputs29i.tsv').read_text(encoding='utf-8').splitlines():
        claim, path, pin = line.split('\t')
        table[int(claim[1:])] = (ROOT/path, pin)
    check('pins', len(table), 32)
    for n, (path, pin) in table.items():
        check('C'+str(n), sha256(path.read_bytes()).hexdigest(), pin)
    for n in (1001, 1006, 1008, 1012):
        claim = table[n+1][0].read_text(encoding='utf-8-sig').splitlines()
        check('receipt '+str(n), (claim[-1], 'draft sha256 after fill: '+table[n][1] in claim),
              ('RESULT: PASS', True))
    for line in table[1010][0].read_text(encoding='utf-8-sig').splitlines()[:2]:
        role, expected = line.split()
        check(role, sha256((Path.home()/'.codex'/'skills'/role/'SKILL.md').read_bytes()).hexdigest(),
              expected)
    locator = table[1040][0]
    check('new module', locator, D/'locate29i.py')
    check('new module pin', table[1040][1], '2fef4263723fc6bce55a86315c1b8706f04a3af30eac8d0afcebbde739cd72b7')
    spec = spec_from_file_location('passive29i', locator)
    fn = module_from_spec(spec)
    spec.loader.exec_module(fn)
    raw = table[1019][0].read_bytes()
    versions = json.loads(raw)
    check('manifest role count', len(versions), 23)
    roles = {k:v['sha256'] for k,v in versions.items()}
    roles.update({k:table[n][1] for k,n in EXTRA.items()})
    check('role count', len(fn.SOFTWARE), 32)
    check('exact role keys', sorted(dict(fn.SOFTWARE)), sorted(roles))
    for k,v in fn.SOFTWARE:
        check('software pin '+k, v, roles[k])
    check('manifest bytes pin', fn.VERSIONS_SHA256, table[1019][1])
    check('exact port names', fn.PORTS, PORTS)
    check('exact symbol names', dict(fn.SYMBOLS), SYMBOLS)

    calls = []
    def trip(*args, **kwargs):
        calls.append(1)
        raise AssertionError('unexpected callback or dynamic lookup')

    # Only empty Python modules with synthetic unbound functions.
    loaded = {name:(ModuleType(name),pin) for name,pin in roles.items()}
    for key,name in SYMBOLS.items():
        vars(loaded[key][0])[name] = trip
        vars(loaded[key][0])['__getattr__'] = trip
    installed = {k:loaded.pop(k) for k in ('host','p7')}
    declared = {k:trip for k in PORTS}
    refs = dict(site_host=installed['host'][0], site_p7=installed['p7'][0])
    base = dict(versions=raw, software=loaded, installed=installed,
                declarations=declared, **refs)

    def once(**one):
        tx = dict(base)
        tx.update(one)
        result = fn.locate(**tx)
        check('unasserted', tuple(result[k] for k in
              ('registration_live','deployment','authority','reader')),
              ('NOT_PROBED','NOT_ATTESTED','NOT_CHECKED','OUT_OF_SCOPE'))
        return result

    report = once()
    check('runtime', report['runtime'], dict(
        implementation=sys.implementation.name, python=tuple(sys.version_info[:3]),
        platform=sys.platform, word_bits=struct.calcsize('P')*8, byteorder=sys.byteorder,
        isolated=1, no_bytecode=True))
    check('manifest', report['manifest'], 'MATCH')
    check('exact software', report['software'], dict.fromkeys(roles,'MATCH'))
    check('host and p7', report['same_module'], dict.fromkeys(installed,'SAME'))
    check('exports', report['symbols'], {k+'.'+v:'DECLARED' for k,v in SYMBOLS.items()})
    check('public ports', report['ports'], dict.fromkeys(PORTS,'DECLARED'))
    check('different manifest', once(versions=raw+b' ')['manifest'], 'DIFFERENT')
    check('one changed source', once(software=dict(loaded,
        host29h=(loaded['host29h'][0],'0'*64)))['software']['host29h'], 'DIFFERENT')
    check('one role omitted', once(software={k:v for k,v in loaded.items()
        if k!='wire'})['software']['wire'], 'MISSING')
    check('empty p7 pair', once(installed=dict(installed,p7=()))['software']['p7'], 'UNVERIFIED')
    check('other object', once(site_host=ModuleType('host'))['same_module']['host'], 'DIFFERENT')
    check('unseen p7', once(site_p7=None)['same_module']['p7'], 'UNKNOWN')
    check('missing callback', once(declarations={k:v for k,v in declared.items()
        if k!='current'})['ports']['current'], 'UNKNOWN')
    check('bad callback', once(declarations={**declared,'site.enter':None})
          ['ports']['site.enter'], 'NOT_CALLABLE')
    lazy = ModuleType('host')
    lazy.__getattr__ = trip
    check('lazy export', once(installed=dict(installed,host=(lazy,roles['host'])))
          ['symbols']['host.Host'], 'NOT_VISIBLE')
    try:
        once(declarations=dict(declared,extra=trip))
    except ValueError as err:
        check('extra key', str(err), 'expected a projection onto the named ordinary roles')
    else:
        check('extra key refused', False, True)
    check('callbacks and lazy loads', calls, [])
    check('locator after',sha256(locator.read_bytes()).hexdigest(),table[1040][1])
    print('RESULT: PASS', file=out)


if __name__ == '__main__':
    with (D/'records'/'cases29i.txt').open('x', encoding='utf-8') as out:
        try:
            main()
        except BaseException:
            traceback.print_exc(file=out)
            raise
