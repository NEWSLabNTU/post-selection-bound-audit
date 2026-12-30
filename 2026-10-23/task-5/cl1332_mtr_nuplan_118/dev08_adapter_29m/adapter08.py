"""MTR dev 08. Join existing excerpts to supplied PC witnesses without issuing anything.

The two public functions accept immutable local excerpt bytes. Missing parents
yield an explicit gap. The sole exercised parent transport is a marked memory
fixture. This module has no path reader, access function, signer or launcher.
"""
import ast
from collections import Counter
import hashlib
import json
from pathlib import PurePosixPath
import re
from types import SimpleNamespace


SEED = 20261008
GATE = 'minimum_usability_gate'
SCORE = 'scoring'
MARK = 'PC08_SIMULATION_ONLY'
ROOT = PurePosixPath('/__PC08_IN_MEMORY_ONLY__')
ORDER = '0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c'
PACKING = '6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db'
CODE = {
    'settled': '1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed',
    'access_gate': '9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45',
    'check_preconditions': 'f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60',
}
BASE = ('formal', 'RANK', 'B10', 'order_investigation', 'order_owner', 'order_ruling')
EXTRA = ('F3', 'certificate/INDEX.json', 'packing/DIFFERENCES.jsonl', 'packing/receipt',
         'packing_investigation', 'packing_owner', 'packing_ruling', 'disposition')


def need(ok, why):
    if not ok:
        raise ValueError(why)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def excerpt(data, kind):
    # The prior independent readback fixed every byte, including the three citations.
    is_order = kind == 'ORDER'
    expected = ORDER if is_order else PACKING
    need(type(data) is bytes and sha(data) == expected, kind + ' excerpt')
    obj = json.loads(data)
    need(obj['state'] == 'PC_ONLY_INCOMPLETE' and obj['seed'] == SEED and
         obj['split'] == 'dev' and obj['number'] == '08', 'excerpt scope')
    need(obj['authority'] == {GATE: None, SCORE: None}, 'nonempty authority')
    role = obj[kind + '_RULING']
    field = 'decision' if is_order else 'comparison'
    need(role[field] == obj[kind + '_OWNER'][field] == 'include', 'signed disposition')
    need((obj['sentence'], obj['line']) == (('句一', 37) if is_order else ('句二', 41)),
         'excerpt mapping')
    return expected, role['rationale'], field, role[field]


def _function(source, name, bindings):
    # Only the named definitions of the three pinned sources run. No module
    # initialization, imports from the study, access checks, disk or log entry.
    need(type(source) is bytes and sha(source) == CODE[name], 'validator bytes ' + name)
    tree = ast.parse(source)
    body = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            body.append(node)
        elif name == 'settled' and isinstance(node, ast.Assign) and len(node.targets) == 1:
            if isinstance(node.targets[0], ast.Name) and node.targets[0].id in ('HEX', 'RULES'):
                body.append(node)
    need(sum(isinstance(n, ast.FunctionDef) for n in body) == 1, 'validator selection')
    env = dict(bindings, re=re, Path=PurePosixPath, Counter=Counter)
    exec(compile(ast.Module(body=body, type_ignores=[]), '<pinned ' + name + '>', 'exec'), env)
    return env[name]


class _Memory:
    """No filesystem fallback. A detached caller-supplied table pins each object."""

    def __init__(self, trial, roles):
        need(type(trial) is dict and set(trial) == {'mark','seed','blobs','pins','purposes'},
             'parent shape')
        need(trial['mark'] == MARK and trial['seed'] == SEED, 'simulation domain')
        need(set(trial['pins']) == set(trial['blobs']) == set(roles), 'stage inputs')
        self.trace = []
        self.data = {}
        self.refs = {}
        for role in roles:
            p = str(ROOT / role)
            meta = trial['pins'][role]
            b = trial['blobs'][role]
            need(type(b) is bytes and meta == (MARK, SEED, role, sha(b)), 'pin ' + role)
            self.data[p] = b
            self.refs[role] = {'path': p, 'sha256': meta[-1]}

    def ref(self, role):
        return self.refs[role].copy()

    def verify(self, path, digest):
        p = str(path)
        need(p in self.data and sha(self.data[p]) == digest, 'reference')
        self.trace.append(p[len(str(ROOT))+1:])
        doc = json.loads(self.data[p])
        need(type(doc) is dict, 'record shape')
        return doc

    def pinned(self, ref):
        return self.verify(ref['path'], ref['sha256'])

    def read(self, role):
        return self.pinned(self.ref(role))

    def file_sha(self, path):
        p = str(path)
        need(p in self.data, 'virtual file')
        self.trace.append(p[len(str(ROOT))+1:])
        return sha(self.data[p])

    def inside(self, path, root):
        return root == ROOT and str(path) in self.data


def _purposes(stamps, score):
    # Purpose markers model distinct approval *slots*. Never accept a real
    # unlock dictionary or infer authority from a signed sentence / F3 result.
    expected = (GATE, SCORE) if score else (GATE,)
    need(type(stamps) is dict and set(stamps) == set(expected), 'purpose set')
    for purpose in expected:
        need(stamps[purpose] == (MARK, SEED, purpose), 'purpose ' + purpose)


def _join(mem, role, citation, origin):
    # Consume independent parents, never fill an owner or reviewer from an excerpt.
    digest, sentence, field, value = citation
    receipt = mem.ref(origin)['sha256']
    ruling = mem.read(role + '_ruling')
    owner = mem.read(role + '_owner')
    evidence = mem.ref(role + '_investigation')
    need(ruling['rationale'] == sentence, role + ' quotation')
    need(owner['pc_excerpt'] == ruling['pc_excerpt'] == digest, role + ' citation')
    need(ruling[field] == owner[field] == value, role + ' disposition')
    need(ruling['owner'] == owner['owner'] == MARK + '/owner' and
         ruling['reviewer'] == MARK + '/reviewer', role + ' simulation roles')
    need(ruling['owner_disposition'] == mem.ref(role + '_owner') and
         ruling['investigation'] == evidence, role + ' parents')
    key = 'b10_sha256' if role == 'order' else 'packing_sha256'
    need(owner[key] == ruling[key] == receipt, role + ' receipt')
    return mem.ref(role + '_ruling')


def _review(order, packing, trial, source, score):
    first = excerpt(order, 'ORDER')
    second = excerpt(packing, 'PACKING') if score else None
    roles = BASE + (EXTRA if score else ())
    purposes = (GATE, SCORE) if score else (GATE,)
    # Neither the missing-input path nor the simulated path returns a request,
    # a handle, a launchable status, a real approval or a signed document.
    result = dict(stage='score' if score else 'f3', seed=SEED, authorized=False,
                  executable=False, real_parents=None, approvals={p: None for p in purposes},
                  required=roles, state='MISSING_REAL_PARENTS', calls=(), lookups=())
    if trial is None:
        return result
    mem = _Memory(trial, roles)
    _purposes(trial['purposes'], score)
    model = mem.read('formal')
    need(model['seed'] == SEED and model['constructed'] is True, 'formal seed')
    formal = SimpleNamespace(sha256=mem.ref('formal')['sha256'], header=model['header'],
                             windows=model['windows'])
    need(formal.header['packing'] == 'formal' and bool(formal.windows), 'formal role')
    rank, b10 = mem.read('RANK'), mem.read('B10')
    need(rank['constructed'] is True and b10['constructed'] is True and
         b10['status'] == 'over_line', 'order route')
    need(rank['binding']['code_sha256'] == model['pc_producer'], 'producer anchor')
    req = dict(split='synthetic', receipts={'RANK':mem.ref('RANK'), 'B10':mem.ref('B10')},
               order_decision=_join(mem, 'order', first, 'B10'))
    calls = []

    def traced(name, func):
        def call(*args, **kwargs):
            calls.append(name)
            return func(*args, **kwargs)
        return call

    env = dict(SEED=SEED, require=need, json_verified=mem.verify, pinned=mem.pinned,
               file_sha=mem.file_sha, inside=mem.inside,
               window_set_sha256=lambda _: model['pc_windows'])
    env['settled'] = traced('settled', _function(source['settled'], 'settled', env))
    if score:
        cert = mem.read('certificate/INDEX.json')
        need(cert['constructed'] is True and cert['seed'] == SEED and
             cert['packing'] == 'certificate' and cert['pc_windows'] == model['pc_windows']
             and cert['checkpoint'] == formal.header['model']['checkpoint_sha256']
             and cert['cache'] == formal.header['cache_sha256'], 'certificate binding')
        f3 = mem.read('F3')
        need(f3['constructed'] is True and f3['rehearsal_list'] is False and
             type(f3['read_windows']) is int and f3['read_windows'] == model['pc_matched_count'] > 0,
             'F3 membership')
        pack = mem.read('packing/receipt')
        need(pack['status'] == 'hold', 'packing route')
        need(mem.read('packing_investigation')['cause_resolved'] is True, 'packing cause')
        req.update(certificate={'path':str(ROOT/'certificate'),
                                'sha256':mem.ref('certificate/INDEX.json')['sha256']},
                   identities_sha256=model['pc_identities'], packing=mem.ref('packing/receipt'),
                   decision=_join(mem, 'packing', second, 'packing/receipt'))
        req['receipts'].update(F3=mem.ref('F3'), disposition=mem.ref('disposition'))

        def fixed_status(mm):
            # Fixture only. The production coordinate policy is not a permitted dependency.
            need(mm == 2.0, 'fixture coordinate')
            return 'hold'

        env['coordinate_status'] = fixed_status
        env['access_gate'] = traced('access_gate', _function(source['access_gate'], 'access_gate', env))
    checker = _function(source['check_preconditions'], 'check_preconditions', env)
    traced('check_preconditions', checker)(req, formal, ROOT, score)
    result.update(state='SIMULATED_VALIDATION_ONLY', calls=tuple(calls), lookups=tuple(mem.trace))
    return result


def check_f3(order_bytes, *, trial=None, source=None):
    """Only the order excerpt and the common parents. There is no score parameter."""
    return _review(order_bytes, None, trial, source, False)


def check_score(order_bytes, packing_bytes, *, trial=None, source=None):
    """An independent prior F3, second purpose and saved disposition are mandatory."""
    return _review(order_bytes, packing_bytes, trial, source, True)
