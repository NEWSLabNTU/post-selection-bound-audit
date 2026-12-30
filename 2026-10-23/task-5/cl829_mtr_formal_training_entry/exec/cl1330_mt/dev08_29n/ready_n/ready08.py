"""C6011. PC-only. Fixed requests, detached administrative versions, no discovery.
No arguments, stdin, remote access, identity rows, field documents, or output files.
Only a subsequently reviewed binding can name a supplemental administrative receipt.
"""
import hashlib, json, sys
from pathlib import Path

ROWS=('C1','C2','C5')
APPROVED=(None,None,None)  # corresponding approved (administrative name, byte version)
ORIGINAL=(
 ('C125_REQUEST.tsv','af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba'),
 ('C125_ADMIN.json','48dd8312b5c5d094d338300d82ff929837bdcec9ab76f02251a359aa31ce03e3'),
 ('joint08.py','030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850'))

def digest(b):
    return hashlib.sha256(b).hexdigest()

def demand(ok,tag):
    if not ok: raise ValueError(tag)

def unique(pairs):
    result=dict(pairs)
    demand(len(result)==len(pairs),'duplicate-field')
    return result

def load_fixed():
    directory=Path(__file__).resolve().parent.parent/'joint_n'
    data=[]
    for name,version in ORIGINAL:
        b=(directory/name).read_bytes()
        demand(digest(b)==version,'original-version')
        data.append(b)
    request,basis,code=data
    ns={'__name__':'joint08_fixed'}
    exec(compile(code,'joint08.py','exec'),ns)
    rows=[tuple(s.split('\t')) for s in request.decode('utf-8').splitlines()]
    demand(rows[0]==('key','original_holder','administrative_request') and
           rows[1:]==ns['ASK'] and tuple(r[0] for r in rows[1:])==ROWS,'request-set')
    basis=json.loads(basis,object_pairs_hook=unique)
    demand(tuple(basis['linked_rows'])==ROWS and basis['executable'] is False and
           basis['field_authority'] is None and basis['expected']['purpose']=='minimum_usability_gate' and
           basis['comparison']==ns['describe'](basis),'basis')
    return basis,ns['compare']

def _batch(basis,compare,approved,packets):
    # A packet is a projection provided in memory, never a path or a self-reported digest.
    demand(type(packets) is dict and len(approved)==len(ROWS),'shape')
    names=[x[0] for x in approved if x is not None]
    demand(len(names)==len(set(names)) and set(packets)<=set(names),'outside-fixed-set')
    report={}
    for key,pin in zip(ROWS,approved):
        if pin is None or pin[0] not in packets:
            report[key]='unverified'
            continue
        data=packets[pin[0]]
        demand(type(data) is bytes and digest(data)==pin[1],'receipt-version')
        row=json.loads(data,object_pairs_hook=unique)
        demand(type(row) is dict and set(row)=={'key','source','check'} and row['key']==key,'receipt-role')
        result=compare(basis,key,row['source'],row['check'])
        demand(result in ('unverified','administrative-match-only'),'comparison-mismatch')
        report[key]=result
    n=sum(v=='administrative-match-only' for v in report.values())
    return {'versions':report,'matched':n,'unverified':len(ROWS)-n,'total':len(ROWS)}

def compare_approved(packets=None):
    return _batch(*load_fixed(),APPROVED,{} if packets is None else packets)

if __name__=='__main__':
    demand(len(sys.argv)==1,'no-arguments')
    print(json.dumps(compare_approved(),sort_keys=True,separators=(',',':')))
