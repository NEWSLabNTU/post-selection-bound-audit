"""Development 08 only. Inputs are holder-verified, in-memory version projections.
This software cannot attest a holder or issue permission. No paths, readers or I/O.
"""
from copy import deepcopy
import dev08_entry as obs
from joint08 import compare, schema, COMMON, VER
from mtr_binding import PLAN_SHA

BASIS = dict(expected=obs.TARGET, C2=dict(static_versions={
    'cl807_forward.py': obs.ORIGINAL_CODE['ordinal_code'],
    'storage.py': obs.ORIGINAL_CODE['canonical_code'],
    'ledger.py': obs.ORIGINAL_CODE['formal_reader'],
    'index_mtr_ledger.py': obs.ORIGINAL_CODE['index_builder']}))
LANES = ('C1', 'C2', 'C5')


def insist(test, reason):
    if not test:
        raise ValueError(reason)


def file_check(lane, source, measured):
    """Stage A, callable independently per lane. Does not certify assembly."""
    insist(lane in LANES, 'lane')
    insist(type(source) is dict and set(source) == set(schema(lane)['source']), lane+' source')
    insist(type(measured) is dict and set(measured) == set(VER[lane]), lane+' measurements')
    for key in COMMON:
        expected = obs.TARGET[key]
        insist(type(source[key]) is type(expected) and source[key] == expected, lane+' '+key)
    for key in VER[lane]:
        insist(obs.version(measured[key]) == obs.version(source[key]), lane+' file '+key)
    if lane == 'C1':
        insist(measured['registration'] == PLAN_SHA, 'registration text')
    else:
        n = source['formal_count']
        insist(type(n) is int and n == obs.TARGET['formal_count'], lane+' support')
        if lane == 'C2':
            insist(measured['cache_index'] == obs.TARGET['cache_index'], 'cache binding')
            for key, expected in obs.ORIGINAL_CODE.items():
                insist(measured[key] == expected, 'code '+key)
        else:
            m = source['registered_count']
            insist(type(m) is int and 0 < m <= n, 'registration count')
    return 'files-only'


def file_stage(source, measured):
    insist(type(source) is dict and type(measured) is dict and
           set(source) == set(measured) == set(LANES), 'three file maps')
    return {k:file_check(k, source[k], measured[k]) for k in LANES}


class BeforeRead:
    """Stage B. A new per-call instance validates the observed side at each original join.
    The ordinal reference stays in the same process. A file-only result cannot enter.
    """
    def __init__(self, mode, req, prior):
        insist(mode == 'f3' and req['split'] == 'dev' and not req.get('fault')
               and req.get('rehearsal_list', False) is False, 'dev08 f3')
        insist(type(prior) is dict and set(prior) == {'source','measured','ordinal_reference'}, 'prior fields')
        self.source = deepcopy(prior['source'])
        live = deepcopy(prior['measured'])
        file_stage(self.source, live)
        insist(req['formal']['sha256'] == obs.TARGET['formal_index'], 'request formal')
        for name in ('a1','f3_inputs','groups'):
            insist(req[name]['sha256'] == live['C5'][name], 'request '+name)
        self.probe = obs.Observer08(package=live['C1']['package'],registration=live['C1']['registration'],
            reference=obs.version(prior['ordinal_reference']),
            measured={k:live['C2'][k] for k in obs.ORIGINAL_CODE},
            registered_count=self.source['C5']['registered_count'])
        self.position = 0

    def _compare(self, lane):
        insist(self.position < 3 and LANES[self.position] == lane, 'order '+lane)
        status = compare(BASIS, lane, self.source[lane], self.probe.checks[lane])
        insist(status == 'administrative-match-only', lane+' '+status)
        self.position += 1

    def entry(self, formal, module):
        self.probe.entry(formal, module)
        self._compare('C1')

    def mapping(self, formal, cached):
        self.probe.mapping(formal, cached)
        self._compare('C2')

    def match(self, formal, req, inputs, asm, wid_map, a1, groups):
        self.probe.match(formal, req, inputs, asm, wid_map, a1, groups)
        self._compare('C5')

    def before_open(self, mapping, wid_map, groups):
        insist(self.position == 3, 'incomplete or consumed')
        n = self.source['C5']['registered_count']
        insist(len(mapping) == len(wid_map) == len(set(mapping.values())) == n
               and set(mapping.values()) == set(wid_map.values())
               and set(mapping.values()).issubset(groups), 'reader map')
        for wid in mapping.values():
            key = groups[wid]
            insist(isinstance(key,str) and key and '/' not in key and not key.startswith('.'), 'reader group')
        self.position += 1
