import hashlib
import numpy as np

def array_digest(a):
    a=np.asarray(a)
    return dict(shape=list(a.shape),dtype=a.dtype.str,sha256=hashlib.sha256(a.tobytes()).hexdigest())

def input_digest(item,capture):
    result={k:array_digest(item[k]) for k in ['matrix','goals_2D','labels','labels_is_valid']}
    result.update({k:array_digest(capture[k]) for k in ['states','valid','types','spans']})
    result['polyline_spans']=[[s.start,s.stop,s.step] for s in item['polyline_spans']]
    result['map_start_polyline_idx']=item['map_start_polyline_idx']
    result['normalizer']=vars(item['normalizer']).copy()
    result['speed']=item['speed']
    return result
