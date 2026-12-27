"""Unsigned PC candidate for the trusted 142 forward envelope only.
No filesystem or channel operations. All arguments are existing authenticated
objects, including the already checked local projection and independent pins.
Call only after the original forward checks. Do not extend result or done.
"""
import hashlib
import json
import split
import receive

_ROOT = '/tmp3/thsxw_wf/wf1206/'
# Original forward142.LOCKS checkpoint pins, checked against the independent model.
_CK = {
    's20261006':'aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f',
    's20261007':'1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f',
    's20261008':'112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5',
}


def _need(ok):
    if not ok:
        raise ValueError('manifest identity')


def _json_pin(obj):
    # wfledger.storage.json_new, including the trailing line feed.
    b = json.dumps(obj, ensure_ascii=False, allow_nan=False, sort_keys=True,
                   separators=(',', ':')).encode('utf-8')
    return hashlib.sha256(b + b'\n').hexdigest()


def manifest_sha256(*, stage, cache, project, index, header, complete,
                    result, expected_model, mig_uuid, project_pin):
    """Return only the expected canonical member-map digest, never the map.
    Precondition: verifier already authenticated all original bytes and model,
    controls, action identities, support, and shard readback for this stage.
    Header/index/complete are decoded from the original verified buffers.
    """
    _need(stage in _CK and type(result['seed']) is int and stage == 's'+str(result['seed']))
    _need(set(result) == set('seed gpu model cache_sha256 common windows actions index header completion controls'.split()))
    _need(result['gpu'] == mig_uuid == 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8')
    _need(header['model'] == result['model'] == expected_model and
          expected_model['checkpoint_sha256'] == _CK[stage])
    _need(cache['schema']=='cl787-history-v1' and cache['K']==31 and cache['slots']==32)
    _need(header['schema']=='cl787-ledger-v1' and header['K']==31 and header['slots']==32)
    _need(_json_pin(cache) == project['cache_sha256'])
    _need(split.project_pin(project, cache) == project_pin)
    _need(result['common'] == project['common'] and result['cache_sha256'] == project['cache_sha256'])
    for field in ('windows','actions'):
        _need(type(project[field]) is type(result[field]) is type(complete[field]) is int
              and result[field] == project[field] == complete[field] > 0)
    pins = {}
    for field,stem,buf in [('header','HEADER',header),('index','INDEX',index),
                           ('completion','COMPLETE',complete)]:
        pins[stem] = _json_pin(buf)
        _need(result[field] == dict(path=_ROOT+stage+'/'+stem+'.json',sha256=pins[stem]))
    pins['controls'] = hashlib.sha256(header['control_record_utf8'].encode('utf-8')).hexdigest()
    _need(result['controls'] == dict(path=_ROOT+stage+'.controls.json',sha256=pins['controls'],
                                    input_preflight=project['preflight']))
    # r6 writes each sidecar from the very same meta appended to INDEX.windows.
    # The original sender still verifies the actual stored files later.
    sides = {split.sha(row['window_id']):row for row in index['windows']}
    _need(len(sides) == len(index['windows']) == result['windows'])
    pins['sidecars'] = {wid:_json_pin(row) for wid,row in sides.items()}
    members = split.ledger_members(result['seed'],cache,project['cache_sha256'],
                                   header,index,complete,pins,sides)
    receive.layout(stage,members)
    _need(len(members)==4+2*result['windows'])
    return split.canonical_hash(members)
