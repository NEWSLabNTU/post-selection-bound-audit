"""Pure digest projection for the original issuer AFTER an authenticated decision.
No I/O, signature, operational file, owner impersonation or execution path.
"""
import json, hashlib
def sha(raw):return hashlib.sha256(raw).hexdigest()
def compact(obj):return (json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('ascii')
def expected_hashes(proposal,template,*,owner,signed_at,decision_path,decision_sha256):
    """Authenticated immutable inputs from issuer. Decision must name all three attempts.
    The caller separately verifies source authority, scope, and approval of these pins.
    """
    if not all(type(v) is str and v.strip() for v in (owner,signed_at,decision_path,decision_sha256)):
        raise ValueError('missing issuer metadata')
    if len(decision_sha256)!=64 or any(c not in '0123456789abcdef' for c in decision_sha256):
        raise ValueError('decision digest')
    if sha(template)!='c3876e570d9750710a8f93f45985597f8e93b241f7ec8b95bb0de0f8a492446f':
        raise ValueError('template')
    table=proposal['projected_table']
    pin=sha(compact(table))
    if pin!=proposal['sign_sha256']:raise ValueError('proposal')
    rows=['seed\tsign_sha256\towner_sha256']
    hashes={}
    for seed in (20261006,20261007,20261008):
        d=table['systems'][str(seed)]
        record=dict(owner=owner,signed_at=signed_at,scope='CL1206_DEV_BLIND_FIT_ONLY',
                    decision_path=decision_path,decision_sha256=decision_sha256,sign_sha256=pin,
                    seed=seed,attempt='wf%d_a01'%seed,binding=d['binding'],release=d['release'])
        hashes[seed]=sha(compact(record))
        rows.append('%d\t%s\t%s'%(seed,pin,hashes[seed]))
    args=sha(('\n'.join(rows)+'\n').encode('ascii'))
    outer=sha(template.replace(b'UNBOUND_REQUIRES_NEW_SIGNED_ARGUMENTS',args.encode('ascii')))
    return dict(owner_sha256=hashes,arguments_sha256=args,outer_sha256=outer)
