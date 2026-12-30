"""Dev 08 F3 administrative observer. Input objects must already be verified by their holders.
No I/O, no invocation of the original entry, no authority, no persistent identities.
The builder appends pinned pure code, the metadata fragment and static versions below.
"""
import hashlib
import json
import re

ROLES = ('scorer', 'eligibility', 'windows', 'matched', 'scene_manifest')


def version(value):
    if type(value) is not str or not re.fullmatch('[a-f0-9]{64}', value):
        raise ValueError('version')
    return value


def require(condition, error):
    if not condition:
        raise ValueError(error)


def scope(formal):
    h = formal.header
    model = h['model']
    require(h['packing'] == 'formal', 'role')
    require(type(model['seed']) is int and model['seed'] == TARGET['seed'], 'seed')
    require(formal.sha256 == TARGET['formal_index'], 'formal')
    require(model['checkpoint_sha256'] == TARGET['checkpoint'], 'checkpoint')
    return dict(seed=model['seed'], split='dev', purpose='minimum_usability_gate',
                formal_index=formal.sha256, checkpoint=model['checkpoint_sha256'])


def observed_binding(formal, module, package, registration):
    """After loading the independently inventoried bundle. Never use this overlay's hash as package."""
    common = scope(formal)
    exports = dict(SEED=module.SEED, FORMAL=module.FORMAL, CHECKPOINT=module.CHECKPOINT,
                   PLAN_SHA=version(module.PLAN_SHA))
    return dict(common, package=version(package), registration=version(registration), **exports)


def observed_mapping(formal, cached, reference, measured):
    """cached is the map returned after the original cache key/duplicate checks.
    reference is the independent normalized ordinal digest in the original domain.
    measured describes the original code there, not this extracted copy.
    """
    common = scope(formal)
    require(set(measured) == set(ORIGINAL_CODE), 'code fields')
    require(measured == ORIGINAL_CODE, 'different implementation')
    require(formal.header['cache_sha256'] == TARGET['cache_index'], 'cache')
    ids = [r['window_id'] for r in formal.windows]
    duplicate = len(ids) - len(set(ids))
    # Preserve the original duplicate rejection before encoding.
    ordered = list(window_ordinals(formal.windows))
    actual = digest(canonical(ordered))
    return dict(common, **measured, cache_index=formal.header['cache_sha256'],
                formal_count=len(ids), ordinal_count=len(ordered), duplicate_windows=duplicate,
                missing_cache_windows=len(set(ordered).difference(cached)),
                normalized_digest_mismatches=int(actual != version(reference)))


def group_check(formal, groups):
    wanted = {r['window_id'] for r in formal.windows}
    return dict(group_keys=len(groups), distinct_groups=len(set(groups.values())),
                missing_group_keys=len(wanted.difference(groups)),
                extra_group_keys=len(set(groups).difference(wanted)))


def prerequisites(formal, req, inputs, a1, groups, registered_count):
    """Use independently attested original versions. Never infer registered_count from assembly."""
    common = scope(formal)
    require(req['split'] == 'dev' and req.get('rehearsal_list', False) is False, 'dev only')
    require(type(registered_count) is int and 0 < registered_count <= len(formal.windows), 'registered')
    files = inputs['files']
    require(set(files) == set(ROLES), 'five inputs')
    versions = {k: version(files[k][1]) for k in ROLES}
    versions.update({k: version(req[k]['sha256']) for k in ('f3_inputs', 'a1', 'groups')})
    refs = tuple(version(x) for x in (inputs['a1'], a1['identities_sha256'], req['identities_sha256']))
    return dict(common, **versions, formal_count=len(formal.windows),
                registered_count=registered_count, **group_check(formal, groups)), refs


def pre_match(formal, req, inputs, a1, groups, registered_count, windows, matched, gate, canonical_json):
    """Early counts, independent of trajectories, scenes and H5. Not an assembly certificate.
    Original gate and canonical_json are dependencies supplied by the original holder.
    """
    info, refs = prerequisites(formal, req, inputs, a1, groups, registered_count)
    size, unique, computed = metadata_only(formal, windows, matched, gate, canonical_json)
    return dict(info, metadata_count=size, unique_metadata=unique,
                metadata_identity_differences=sum(int(x != computed) for x in refs))


def observed_match(formal, req, inputs, asm, wid_map, a1, groups, registered_count):
    """Only after non-rehearsal assemble and group checks. Nothing is taken from a preview."""
    info, refs = prerequisites(formal, req, inputs, a1, groups, registered_count)
    computed = version(asm['identities_sha256'])
    return dict(info, assembled_count=len(asm['eval_list']), unique_matched=len(wid_map),
                rehearsal=int(req.get('rehearsal_list', False)),
                a1_mismatches=int(computed != refs[0]),
                identity_mismatches=sum(int(computed != x) for x in refs[1:]))


class Observer08:
    """Optional in-process integration point. Does not furnish source-side evidence."""
    def __init__(self, *, package, registration, reference, measured, registered_count):
        self.package, self.registration = package, registration
        self.reference, self.measured = reference, dict(measured)
        self.registered_count = registered_count
        self.checks = {}

    def entry(self, formal, module):
        self.checks['C1'] = observed_binding(formal, module, self.package, self.registration)

    def mapping(self, formal, cached):
        self.checks['C2'] = observed_mapping(formal, cached, self.reference, self.measured)

    def match(self, formal, req, inputs, asm, wid_map, a1, groups):
        self.checks['C5'] = observed_match(formal, req, inputs, asm, wid_map, a1, groups, self.registered_count)
