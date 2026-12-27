"""Identity-only service inside the approved origin. Never return original lines."""
import hashlib,json

def project(approved_file,root_id,expected):
    # File capability must be restricted to this root by the origin.
    h=hashlib.sha256()
    ids={}
    for line in approved_file:
        h.update(line)
        if not line.strip(): continue
        x=json.loads(line)
        scene,ego=x['scenario_id'],x['sdc_id']
        if not (type(scene) is str and type(ego) is str and scene and ego and scene not in ids):
            raise ValueError('invalid identity')
        ids[scene]=ego
    if h.hexdigest()!=expected or not root_id or not ids:
        raise ValueError('wrong identity source')
    return tuple(ids.items())
