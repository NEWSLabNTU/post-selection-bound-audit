"""Dormant, in-memory companion for an authorized entry. No reader or launcher.
The holder supplies authenticated release and deployment pins *out of band*.
Raw bytes delivered by an installer cannot establish those pins. Never execute a source.
"""
import ast
import hashlib
import json
import re
from types import ModuleType

HOST = 'newslab-server-241'
GATE = '/home/thsxw/cl131/cl149_gate/cl149_gate.py'
BASE = '/home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/'
CORE = ('cl131', 'cl131.common', 'cl131.scoring')
CHILD = tuple('cl131.' + s for s in ('cache_build','native_rows','ledger','semantics','model_adapter'))
NAMES = CORE + CHILD + ('cl149_gate',)
SLOTS = ('load_ego_scorer','read_window_list','read_matched','split_vehicle_day',
         'identity','authority_from_scene','wid_of','run_gate')
SOURCES = {
    "cl131": "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126",
    "cl131.common": "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa",
    "cl131.scoring": "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231",
    "cl131.cache_build": "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2",
    "cl131.native_rows": "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa",
    "cl131.ledger": "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5",
    "cl131.semantics": "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289",
    "cl131.model_adapter": "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"
}
MANIFEST = 'ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd'
SOURCE = 'INDEPENDENT_CURRENT_RELEASE'
ROLE = 'SOFTWARE_ONLY_NO_DATA'


def require(test, why):
    if not test:
        raise ValueError(why)


def h(raw):
    require(type(raw) is bytes, 'bytes')
    return hashlib.sha256(raw).hexdigest()


def digest(s):
    require(type(s) is str and re.fullmatch(r'[0-9a-f]{64}', s) and s.strip('0'), 'version')
    return s


def canon(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, allow_nan=False,
                      separators=(',', ':')).encode('utf-8')


def unique(pairs):
    d = dict(pairs)
    require(len(d) == len(pairs), 'duplicate field')
    return d


def load(raw):
    return json.loads(raw.decode('utf-8-sig'), object_pairs_hook=unique)


def pinned(raw, trusted, tag):
    require(h(raw) == digest(trusted), tag)
    return load(raw)


def item(name, version):
    path = GATE if name == 'cl149_gate' else BASE + (
        '__init__.py' if name == 'cl131' else name.split('.')[1] + '.py')
    return dict(path=path, real=path, sha256=digest(version))


def top(raw):
    """Import inventory for evidence, not a safety judgment about gate source."""
    return [ast.dump(node, include_attributes=False) for node in ast.parse(raw).body
            if isinstance(node, (ast.Import, ast.ImportFrom))]


def release_parts(source, release_raw, release_pin, mapping_raw, mapping_pin, *,
                  attempt, seed, libraries):
    """Compare externally pinned, independent issuer and site projections.
    Internal parameter 'libraries' is supplied by bind() from the published manifest.
    """
    require(seed == 20261006 and type(seed) is int, 'seed')
    require(set(libraries) == set(CORE+CHILD), 'closure')
    require(release_pin=='f6edbd9fa873be47394eab83b43a1635a4dd1fd2c0e3798cfbfc642a16f784ec' and h(source)=='3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8', "reviewed S03 production edition")
    publication = pinned(release_raw, release_pin, 'issuer pin')
    site = pinned(mapping_raw, mapping_pin, 'site pin')
    require(release_pin != mapping_pin and publication['origin'] == SOURCE, 'issuer role')
    require(publication['module'] == 'cl149_gate' and publication['file'] == 'cl149_gate.py'
            and publication['scope'] == ROLE and publication['cl131_manifest'] == MANIFEST,
            'publisher')
    require(source.strip() and h(source) == digest(publication['sha256'])
            and type(publication['size']) is int and len(source) == publication['size'], 'release bytes')
    require(top(source) == publication['imports'], 'import inventory')
    files = {name:item(name, v) for name,v in libraries.items()}
    files['cl149_gate'] = item('cl149_gate', publication['sha256'])
    require(site['release'] == release_pin and site['host'] == HOST
            and type(site['seed']) is int and site['seed'] == seed
            and site['attempt'] == digest(attempt) and site['scope'] == ROLE, 'site')
    require(site['files'] == files, 'installed mapping')
    require(site['imports_reviewed_before_entry'] is True and
            site['other_dependencies_covered_by_original_runner'] is True, 'dependencies')
    return files


def bind(source, release_raw, release_pin, mapping_raw, mapping_pin, *, attempt, seed):
    files = release_parts(source, release_raw, release_pin, mapping_raw, mapping_pin,
                          attempt=attempt, seed=seed, libraries=SOURCES)
    return dict(gate_source=source, core={k:files[k] for k in CORE+('cl149_gate',)},
                companion={k:files[k] for k in CHILD}, site=mapping_pin, release=release_pin,
                seed=seed, attempt=attempt, history='UNVERIFIED', authorization=False)


def link_current(bound, reference, documents):
    """Check only the intersection with the 06 current_o.review input.
    Preserve its other independent proofs and the exact module-key set.
    """
    require(bound['seed']==20261006 and reference['scope'] ==
            dict(step='01_s06_f3',seed=20261006,purpose='minimum_usability_gate'), '06 only')
    rt = reference['runtime']
    require(rt['host'] == HOST and documents['gate_source'] == bound['gate_source']
            and reference['documents']['gate_source'] == h(bound['gate_source']), 'gate source')
    require(not set(CHILD).intersection(rt['modules']) and
            all(rt['modules'][k] == v for k,v in bound['core'].items()), 'fixed map')
    bundle = {k:reference[k] for k in ('scope','runtime','alias','native')}
    dep = h(canon(bundle)+b'\n')
    require(reference['deployment']==dep and reference['imports']==dict(
        binding=dep, reviewed_before_entry=True, scope=ROLE) and
        reference['imports']['reviewed_before_entry'] is True, 'current review')
    return dep


def snapshot(files, probe, phase):
    """The existing trusted process supplies a program-only callback."""
    result = {}
    for name in NAMES:
        path = files[name]['path']
        require(probe.real(path) == files[name]['real'] == path, phase+' path')
        raw = probe.source(path)
        require(h(raw) == files[name]['sha256'], phase+' bytes')
        result[name] = raw
    return result


class LoadWitness:
    """Call before imports, feed original exec events and finish before the business call.
    The authorized observer owns event delivery and verifies the calling process.
    No hook installation, evaluation, imports of the inspected code or session I/O.
    """
    def __init__(self, bound, probe, attempt):
        self.files = {k:dict(v) for k,v in {**bound['core'],**bound['companion']}.items()}
        self.seed, self.attempt = bound['seed'], digest(attempt)
        self.token = probe.identity()
        self.probe = probe
        self.table = probe.interpreter.modules
        require(self.token[2] == HOST and self.attempt == bound['attempt'], 'process')
        require(not set(NAMES).intersection(self.table), 'preloaded')
        self.before = snapshot(self.files, probe, 'before')
        self.seen, self.closed = {}, False

    def observe(self, code):
        require(not self.closed, 'closed')
        for name,info in self.files.items():
            if code.co_filename == info['path'] and code.co_name == '<module>':
                self.closed = True
                expected = compile(self.before[name], info['path'], 'exec', dont_inherit=True)
                require(name not in self.seen and code==expected, 'exec version')
                obj = self.table.get(name)
                require(type(obj) is ModuleType and obj.__name__==name, 'module')
                self.seen[name] = obj
                self.closed = False
                return

    def finish(self, attempt):
        require(not self.closed, 'closed')
        self.closed = True
        require(attempt == self.attempt and self.token == self.probe.identity()
                and self.table is self.probe.interpreter.modules, 'same process')
        require(set(self.seen)==set(self.files), 'exec coverage')
        for name,obj in self.seen.items():
            require(self.table.get(name) is obj and obj.__spec__.name == name
                    and obj.__file__ == obj.__spec__.origin == self.files[name]['path'], 'object')
        require(snapshot(self.files, self.probe, 'after') == self.before, 'post comparison')
        gate = self.seen['cl149_gate']
        entry = self.table['scoring_entries' if self.seed==20261008 else '__main__']
        f3, access = self.table['f3_inputs'], self.table['access_io']
        require(entry.gate is f3.gate is gate, 'gate alias')
        common = self.seen['cl131.common']
        require(f3.canonical_json is common.canonical_json and access.check_split is common.check_split
                and access.H5Truth is self.seen['cl131.scoring'].H5Truth, 'cl131 alias')
        require(gate.CB is self.seen['cl131.cache_build'] and gate.NR is self.seen['cl131.native_rows'] and gate.L is self.seen['cl131.ledger']
                and gate.canonical_json is common.canonical_json and gate.sha256_file is common.sha256_file
                and gate.PAST == common.PAST == 21 and gate.EVAL_FRAMES == 51,
                'gate dependencies')
        require(all(callable(getattr(gate,k,None)) for k in SLOTS)
                and callable(gate.CB.read_manifest) and callable(gate.NR.load_scene_bytes)
                and callable(gate.NR.unpickle_scene), 'gate API')
        return dict(attempt=attempt, seed=self.seed, before_after=h(canon(self.files)),
                    observed=list(NAMES), first_installation='UNVERIFIED', authorization=False)

# Independent eight-file release, 06 first step only. No argv, network, file or hook installation.
PACKAGE_PIN = '06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8'
THREE_PIN = '1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0'
ROOT = BASE[:-len('/cl131/')]
LEGACY = '/home/thsxw/cl131/formal_s20261007/code'

def anchor_4(package_raw, three_raw):
    package = pinned(package_raw, PACKAGE_PIN, 'A package')
    rows = {name:item(name, SOURCES[name]) for name in CORE+CHILD}
    core = {name:rows[name] for name in CORE}
    require(h(three_raw) == THREE_PIN == package['three_sha256'] and
            three_raw == b'INDEPENDENT_LOCAL_3 ' + canon(core) + b'\n', 'core projection')
    require(package['host']==HOST and package['scope']==ROLE and package['manifest_sha256']==MANIFEST
            and package['import_root']==ROOT and package['package']==BASE[:-1]
            and package['core']==core and package['companion']=={k: rows[k] for k in CHILD}
            and package['authorization'] is False and package['status']=='PROPOSED_LOCATION_ONLY',
            'package projection')
    return rows


def approved_4(package_raw, three_raw, publication, mapping, documents, reference, checked, *,
               attempt, seed):
    """Consumes already authenticated evidence from the release holder and original environment reviewer.
    publication and mapping are (raw bytes, independently approved digest) pairs, never live output.
    checked is the trusted result of the environment owner's separate full review.
    """
    rows = anchor_4(package_raw,three_raw)
    bound = bind(documents['gate_source'],*publication,*mapping,attempt=attempt,seed=seed)
    require(all(bound['core'][k]==rows[k] for k in CORE) and
            bound['companion']=={k:rows[k] for k in CHILD},'roles')
    identity = link_current(bound,reference,documents)
    require(checked['reference']==h(canon(reference)+b'\n') and checked['authorization'] is False
            and checked['history']==reference['history']=='UNVERIFIED'
            and checked['environment']=={k:reference[k] for k in ('scope','origin','runtime')}
            and checked['env_pin']==h(canon(checked['environment'])+b'\n')
            and checked['alias']==reference['alias'] and checked['native']==reference['native'],
            'approved environment')
    require(h(documents['imports'])==reference['documents']['imports']
            and h(documents['deployment'])==reference['documents']['deployment'],'review documents')
    return dict(bound=bound,reference=checked['reference'],deployment=identity,
                env_pin=checked['env_pin'],package=PACKAGE_PIN,three=THREE_PIN,
                attempt=attempt,authorization=False)


def _context_snapshot(keys):
    """Seal the single binary field separately. Keep strict JSON for every other field."""
    approved, checked, issued = keys
    bound = approved['bound']
    source = bound['gate_source']
    require(type(source) is bytes, 'gate source type')
    digest_now = h(source)
    require(digest_now == bound['core']['cl149_gate']['sha256'], 'gate source digest')
    tag = {'type': 'bytes', 'length': len(source), 'sha256': digest_now}
    projection = dict(approved, bound=dict(bound, gate_source=tag))
    return source, canon((projection, checked, issued))


class Entry4:
    """Create before any inspected import. The original runner delivers exec events.
    Wrap its evidence writer so nine-file verification precedes release of any arguments.
    No CLI or credential consumer lives here.
    """
    def __init__(self, approved, checked, issued, probe, *, attempt):
        require(approved['authorization'] is False and approved['package']==PACKAGE_PIN
                and approved['three']==THREE_PIN and approved['bound']['seed']==20261006
                and approved['reference']==checked['reference']==issued['reference']
                and approved['env_pin']==checked['env_pin'] and approved['attempt']==attempt
                and issued['scope']==checked['environment']['scope'], 'attempt link')
        self.api = probe.interpreter
        self.paths = tuple(self.api.path)
        self.root = ROOT
        normalized = [p.rstrip('/') for p in self.paths]
        require(normalized.count(ROOT)==1 and LEGACY not in normalized and '/home/thsxw/cl829_mtr_scoring/p06_cl149_29q7_01' not in normalized and normalized.count('/home/thsxw/cl131/cl149_gate')==1
                and probe.real(ROOT)==ROOT, 'isolated path')
        self.record = None
        self.keys = (approved,checked,issued)
        self.fixed = _context_snapshot(self.keys)
        self.witness = LoadWitness(approved['bound'],probe,attempt)
        self.done = False

    def on_event(self,event,args):
        if event=='exec' and not self.done:
            self.witness.observe(args[0])

    def before_write(self, raw, keep_companion, write_original):
        """The original trusted writer gets its own record unchanged.
        keep_companion retains a separate software-only record in the original custody.
        """
        require(not self.done,'already finished')
        self.done = True
        approved,checked,issued=self.keys
        require(_context_snapshot(self.keys)==self.fixed and tuple(self.api.path)==self.paths
                and self.witness.probe.real(self.root)==self.root, 'entry changed')
        evidence=load(raw)
        require(evidence['kind']=='ENTRY_BEFORE_CLI_29O' and evidence['attempt']==issued
                and evidence['env_pin']==approved['env_pin'] and evidence['authorization'] is False
                and evidence['host']==HOST and (evidence['pid'],evidence['parent'])==self.witness.token[:2],
                'entry record')
        result=self.witness.finish(approved['attempt'])
        self.record=canon(dict(kind='CL131_A_29Q4_COMPANION',reference=approved['reference'],
                    deployment=approved['deployment'],package=PACKAGE_PIN,three=THREE_PIN,
                    site=approved['bound']['site'],release=approved['bound']['release'],
                    entry=h(raw),result=result,authorization=False))+b'\n'
        require(keep_companion(self.record)==self.record,'companion readback')
        require(write_original(raw)==raw,'entry readback')
        return raw
