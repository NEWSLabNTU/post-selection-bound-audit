# Pure comparison of approved projections only. No file, payload or access method.
import re

def require(ok):
    if not ok: raise ValueError('administrative mismatch')

def compare(plan,seed,purpose,binding,records):
    require(seed in (20261006,20261007,20261008) and purpose in (2,3))
    require(set(binding)=={'seed','checkpoint_sha256','formal_sha256','cache_sha256',
                          'code_sha256','input_window_set_sha256'} and binding['seed']==seed)
    for k,v in binding.items():
        if k!='seed': require(type(v) is str and re.fullmatch('[0-9a-f]{64}',v))
    expected=[x for x in plan if x['seed']==seed and x['read']==purpose]
    require(len(expected)==len(records)==(4 if purpose==2 else 6))
    for x,r in zip(expected,records):
        require(set(r)=={'positive','zero','reference','actions','segment','set','windows','binding'})
        require(all(x[k]==r[k] for k in ('positive','zero','reference','actions')))
        require(r['binding']==binding and r['windows']==5858 and r['segment']=='positive')
        require(type(r['set']['amplitude_index']) is int and r['set']==dict(method=x['method'],
            amplitude_index=x['amplitude_index'],amplitude_m=x['amplitude_m'],version='R'))
    return 'METADATA_ONLY'
