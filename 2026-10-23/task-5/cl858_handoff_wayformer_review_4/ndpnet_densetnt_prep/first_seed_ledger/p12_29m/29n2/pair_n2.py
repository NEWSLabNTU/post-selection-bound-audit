"""Pure administration, only the two fixed administrative receipts. No identity table."""
import hashlib,json,re
KEYS=('20261006','20261007','20261008')
def need(ok,reason):
    if not ok:raise ValueError(reason)
def digest(raw):return hashlib.sha256(raw).hexdigest()
def unique(pairs):
    obj=dict(pairs)
    need(len(obj)==len(pairs),'duplicate-field')
    return obj

def pair(ref_blob,landing_blob,landing_pin,reference):
    need(digest(ref_blob)==reference['REF_SHA'],'reference-pin')
    need(digest(landing_blob)==landing_pin,'landing-pin')
    refs=json.loads(ref_blob,object_pairs_hook=unique)
    receipt=json.loads(landing_blob,object_pairs_hook=unique)
    need(set(refs)==set(KEYS) and receipt['verified'] is True and receipt['model']=='ndpnet','model')
    items=receipt['files']
    need(tuple(t['seed'] for t in items)==tuple(map(int,KEYS)),'seed-order')
    names=[]
    for i,(key,t) in enumerate(zip(KEYS,items)):
        b=refs[key]
        need(b['manifest']==t['manifest']=='ndpnet_'+key+'.manifest.json','manifest-name')
        need(b['manifest_sha']==t['manifest_sha256'],'manifest-binding')
        need(b['payload']==t['sha256'],'payload-binding')
        need(b['checkpoint']==reference['CP'][i],'checkpoint')
        need(all(re.fullmatch('[a-f0-9]{64}',b[k]) for k in
                 ('payload','manifest_sha','checkpoint','S0_F0_sha')),'field')
        need(t['bytes']==reference['rows']*2933 and type(t['manifest_bytes']) is int
             and t['manifest_bytes']>0,'size')
        need(re.fullmatch(r'[a-zA-Z0-9_.-]+',t['file']) and t['file'] not in ('.','..'),'basename')
        names.extend((t['manifest'],t['file']))
    need(len(set(names))==6,'alias')
    return refs,items
