"""Pure PC readback for an independently transmitted snapshot. Never issues a review."""
import hashlib
import json
import re

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def canonical(row):
    return (json.dumps(row, sort_keys=True, separators=(',',':'), allow_nan=False)+'\n').encode('ascii')

def receive(stdout, stderr, real_exit, *, expected_host, control_path,
            historical_ids, anchor, inner, outer_paths, prior_outer):
    """No I/O. Original wrapper, caller, slot and both streams must be authenticated upstream.
    historical_ids: independent control1,control2 from the creation receipt, or None.
    prior_outer: earlier observations for drift detection only. Not an issuer credential.
    """
    require(type(real_exit) is int and real_exit == 0 and stderr == b'', 'exit_or_stderr')
    obj = json.loads(stdout)
    require(type(obj) is dict and canonical(obj) == stdout, 'frame')
    require(set(obj) == {'kind','host','step','seed','control','control_ids','files'}, 'shape')
    require(obj['kind'] == 'DEPLOYMENT_OBSERVATION_ONLY' and obj['step'] == '01_s06_f3'
            and type(obj['seed']) is int and obj['seed'] == 20261006, 'scope')
    require(obj['host'] == expected_host and obj['control'] == control_path, 'origin')
    def ids(values):
        require(type(values) is list and len(values)==2, 'control_shape')
        for row in values:
            require(type(row) is list and len(row)==2 and all(type(x) is int and x>0 for x in row)
                    and row[0] == anchor[0] and tuple(row) != tuple(anchor), 'control_shape')
        require(values[0] != values[1], 'control_alias')
    ids(obj['control_ids'])
    if historical_ids is not None:
        ids(historical_ids)
        require(obj['control_ids'] == historical_ids, 'control_change')
    require(len(inner)==15 and len(outer_paths)==4 and set(inner).isdisjoint(outer_paths)
            and set(prior_outer)==set(outer_paths), 'reference')
    files = obj['files']
    require(type(files) is dict and set(files)==set(inner)|set(outer_paths), 'coverage')
    paths = set()
    for key, row in files.items():
        require(type(row) is dict and set(row)=={'path','real','size','sha256'}, 'item')
        path = inner[key]['path'] if key in inner else outer_paths[key]
        require(row['path']==row['real']==path and path not in paths, 'position')
        paths.add(path)
        require(type(row['size']) is int and row['size']>=0 and type(row['sha256']) is str
                and re.fullmatch('[a-f0-9]{64}',row['sha256']), 'version')
        if key in inner:
            require(row['sha256']==inner[key]['sha256'] and path==inner[key]['real'], 'inner')
        else:
            require([path,row['size'],row['sha256']]==prior_outer[key], 'outer_change')
    return {'kind':'STATIC_OBSERVATION_ONLY', 'stdout_sha256':hashlib.sha256(stdout).hexdigest(),
            'control':'MATCHED_CREATION' if historical_ids is not None else 'IDENTITY_PENDING',
            'inner':'LISTED_MATCH', 'outer':'CONTINUITY_ONLY'}
