#!/bin/bash
set -eu
python3 -I -B - <<'PY'
import os,stat,json,re
pins={"20261006":["1b6c94b946bd3d4dca8c6778cc99cea77307d8d0d6e9c1e84874176d0b2c5885","920f77ad28edb5c85a598e0428cd0692d620c055d0967037bbadf750b998d84c","50c1c4626c17d049fc319bde11be3bade2726555b082ab8d7e850de382d940f7"],"20261007":["564eb44ef6a63c6dd992a5153e1111f436d0ca3c37000b0afc1407b530e42e96","920f77ad28edb5c85a598e0428cd0692d620c055d0967037bbadf750b998d84c","3c38b9719b624eb58e9dc036b2e1cb299dcc94426c1b59025dd6abba3f8713b5"],"20261008":["ab8a2aae36134db0ca52f9457b4a469e4202cf62f8620b7abdd8b9faa86e9338","920f77ad28edb5c85a598e0428cd0692d620c055d0967037bbadf750b998d84c","b8aad4d3c9133945c7e5fee6f876dcff54af9a5b25ee1b98488b4456ca433896"]}
sign='9b8ff88de7a6e3137958acd912ef82b2022faa927069c7cff06a9001d43cb5a9'
base='/home/thsxw/cl788/wf1206/'
def take(suffix):
    path=base+suffix
    try:
        if os.path.realpath(path)!=path: return {},'UNVERIFIED_PATH'
        fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
        with os.fdopen(fd,'rb') as f:
            a=os.fstat(f.fileno())
            if not stat.S_ISREG(a.st_mode) or a.st_size>65536 or a.st_nlink!=1: return {},'UNVERIFIED_TYPE'
            raw=f.read(65537)
            if not raw.lstrip().startswith(b'{'): return {},'UNVERIFIED_FORMAT'
            d=json.loads(raw)
            if type(d)!=dict: return {},'UNVERIFIED_FORMAT'
            return d,'PRESENT'
    except FileNotFoundError:return {},'NO_RECORD_AT_PATH'
    except Exception:return {},'NOT_VERIFIABLE'
for s,(bid,man,release) in pins.items():
    a='wf'+s+'_a01'
    o,oc=take('authority/'+s+'.owner.json')
    if oc=='PRESENT':
        oc='OWNER_FIELDS_MATCH_NEEDS_SIGNATURE' if o.get('attempt')==a and o.get('seed')==int(s) and o.get('sign_sha256')==sign and o.get('binding')==bid and o.get('release')==release and o.get('scope')=='CL1206_DEV_BLIND_FIT_ONLY' else 'UNVERIFIED_ORDER'
    r,rc=take('runs/'+s+'/public/'+a+'/RECEIPT.json')
    if rc=='PRESENT':
        ok=r.get('system')==int(s) and r.get('launch_id')==a and r.get('binding_sha256')==bid and r.get('code_manifest_sha256')==man
        if ok and r.get('status')=='SUCCESS' and r.get('exit_status')==0 and re.fullmatch('[0-9a-f]{64}',str(r.get('handoff_sha256',''))):rc='SUCCESS_FIELDS_MATCH_NEEDS_AUTHENTICATION'
        elif ok and r.get('status')=='REFUSED' and r.get('exit_status')==2:rc='REFUSAL_NEEDS_INDEPENDENT_SIGNED_PROOF'
        else:rc='NOT_CONCLUSIVE'
    print(a,oc,rc)
PY
