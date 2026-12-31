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
    pins={'parent30h_l.py':'9f7ef2f266922fbf747468a231a24527cc9c1356cbe716e44c2023932a01fa7f',
          'host30h_l.py':'47b8bb5e1674feea26ad07ba928ea4b8f878374f3f3ca504414b72bd14d2301b',
          'cl812_limits30h.py':'a37742ce7c49bc3b28331c319d74fe5b9a498039697c2681beddb341017e26ca'}
    need((main,role) in (('__main__','parent'),('__mp_main__','child'),
                         ('__main__','source'),('__main__','holder')))
    route_sha='2a05c944306145ad58e15f182d137ea635dec6174b9d4f0606a5d5982e81c70f'
    need(digest(receipt)==approved_receipt_sha and digest(route_bytes)==route_sha)
    obj=json.loads(receipt)
    need(type(software) is dict and set(software)==set(pins)==set(obj['files']))
    need({k:digest(v) for k,v in software.items()}==pins)
    ids=[check_id(x) for x in (obj['identity'],*obj['files'].values())]
    # The authenticated limits receipt binds all three directory identities.
    root,code,oversight=roots=[check_id(obj[k]) for k in ('root','code','oversight')]
    need(digest(live['installation'])=='86470b8bc607e1ba74c756ab6f56c550a17f45bb165cab5881ddb0d64d7ba82b' and
         digest(live['peer_receipt'])=='780303bdf619cdd8c17d4d7a77f8e63acc613d1103a07357eba2c3638d1631da')
    need(tuple(roots)==((2065, 36449651), (2065, 36449652), (2065, 36449674)) and len(set(ids+roots))==7 and
         live['identities']==tuple((*pair,1000090) for pair in roots))
    want=dict(kind='CL812_LIMITS_ONLY',root=root,code=code,
              oversight=oversight,uid=1000090,identity=obj['identity'],files=obj['files'],
              path='/home/thsxw/wf_cg_dev_29o_a02/limits06_30i',
              loader='1b9091d5b566286c8095bddbb2f37497e5614b4d4fee53e0f17682b42294bc44',pins={k:[len(v),pins[k]] for k,v in software.items()})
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
