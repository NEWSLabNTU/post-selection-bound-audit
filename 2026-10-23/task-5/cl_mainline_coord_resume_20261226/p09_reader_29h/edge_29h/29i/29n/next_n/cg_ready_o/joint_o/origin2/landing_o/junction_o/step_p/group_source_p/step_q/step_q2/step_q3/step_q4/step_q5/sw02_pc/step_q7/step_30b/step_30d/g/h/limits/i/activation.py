"""Embed in the original authenticated main file. No standalone dispatch or input discovery."""
import hashlib
import json
import sys
import types


def _p09i(main,*,role,approved_receipt_sha,receipt,software,route_bytes,image,live,
          protected,reads,spools,own):
    def need(ok):
        if not ok:
            raise ValueError('30I admission')
    def digest(data):
        need(type(data) is bytes)
        return hashlib.sha256(data).hexdigest()
    def check_id(pair):
        need(type(pair) is list and len(pair)==2 and pair[0]==2065 and
             all(type(v) is int and v>0 for v in pair))
        return tuple(pair)
    pins={'parent30h_l.py':'7698bfdb5cddfc3e5250dd3994c5b8d5da27c4f6e6305254e49a1e23ebc2d1b4',
          'host30h_l.py':'f4c221b80bc5eddd017c673183dcfea226b0bffd60ef27caa5cee843e93f2e28',
          'cl812_limits30h.py':'cdb9efccbbfa5bee809f76470e4b25767daafc88ce53d0581b7e4d2edeaef5df'}
    need((main,role) in (('__main__','parent'),('__mp_main__','child'),
                         ('__main__','source'),('__main__','holder')))
    need(digest(receipt)==approved_receipt_sha and digest(route_bytes)=='3903c4fbb5defb954898a18ae193d4129b8867dcb197c9498ce01f687506cff1')
    obj=json.loads(receipt)
    need(type(software) is dict and set(software)==set(pins)==set(obj['files']))
    need({k:digest(v) for k,v in software.items()}==pins)
    ids=[check_id(x) for x in (obj['identity'],*obj['files'].values())]
    need(len(set(ids+[(2065,36447877),(2065,36447878),(2065,36447904)]))==7)
    want=dict(kind='CL812_LIMITS_ONLY',root=[2065,36447877],code=[2065,36447878],
              oversight=[2065,36447904],uid=1000090,identity=obj['identity'],files=obj['files'],
              path='/home/thsxw/wf_cg_dev_29o_a01/limits06_30i',
              loader='490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7',pins={k:[len(v),pins[k]] for k,v in software.items()})
    need(receipt==(json.dumps(want,sort_keys=True,separators=(',',':'))+'\n').encode('ascii'))
    args=dict(own)
    keys={'parent':{'supply'},'child':{'supply'},'source':{'batch','custody','witness','lease'},
          'holder':{'control','lease'}}
    need(set(args)==keys[role])
    if role in ('parent','child'):
        args.update(host_bytes=software['host30h_l.py'],parent_bytes=software['parent30h_l.py'])
    key='cl812_limits30h'
    need(key not in sys.modules)
    limits=types.ModuleType(key)
    sys.modules[key]=limits
    exec(compile(software['cl812_limits30h.py'], 'cl812_limits30h.py','exec',dont_inherit=True),
         vars(limits))
    result=limits.run06(main,role=role,protected=protected,reads=reads,spools=spools,
                        route_bytes=route_bytes,image=image,live=live,**args)
    if role=='parent':
        need(result==dict(seed=20261006,status='ACCOUNTED'))
    if role=='child':
        need(result is None)
    return result


try:
    p09i_result=_p09i(__name__,**p09i_context)
except BaseException:
    raise SystemExit(1) from None
