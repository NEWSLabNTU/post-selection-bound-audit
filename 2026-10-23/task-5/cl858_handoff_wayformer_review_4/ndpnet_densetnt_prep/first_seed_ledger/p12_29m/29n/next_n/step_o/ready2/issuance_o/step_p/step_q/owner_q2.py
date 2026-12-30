"""Private custodian functions. No CLI. Only after independent approval.
K=kit_o, P=owner_p, J=join2, A=assemble, M=control_q2. C=M.Bound.
Grant_bytes is the separately bound administrative view, never full control.
"""
def independent(P,K,C,A,*,bill,loader,original_sizes,trust):
    # Called separately by reviewer with authentic sources, not a candidate.
    names=K.slots(bill)
    expected=P.reviewer(K,C,A,bill=bill,loader=loader,source_sizes=original_sizes,
                        approved_trust=trust)
    return expected,expected[names['issuer_n.py']][0],{k:n for k,(h,n) in expected.items()}

def prepare(M,C,J,K,*,g,witness,terms,last_check_ns,bill,trust,grant_bytes,
            grant_cap,issuer_pin,pair):
    M.scope(J,g,witness,terms,g['epoch'],last_check_ns,grant_bytes)
    derived=K.compose(C,J,trust=trust,grant_bytes=grant_bytes,epoch=g['epoch'],
                      grant_cap=grant_cap,issuer_pin=issuer_pin)
    names=K.slots(bill)
    if set(pair)!=K.PAIR or set(derived)!=K.THREE:raise ValueError('five')
    proposed={names[n]:(K.digest(b),len(b)) for n,b in {**pair,**derived}.items()}
    return derived,proposed

def approve(P,K,bill,expected,proposed,caps):
    return P.approve_fields(K.slots(bill),expected,proposed,caps)

def reserve(P,K,*,bill,unit,approved_fields,grant_cap,control_extra,private_extra,
            control_reflected,private_reflected):
    # Includes original conservative projection storage allowance. Account
    # parent journal, full parent control, isolation and pipe costs separately.
    rows=P.bounds(K,bill,unit=unit,caps={k:v[2] for k,v in approved_fields.items()},
                  grant_cap=grant_cap,control_extra=control_extra,private_extra=private_extra,
                  control_reflected=control_reflected,private_reflected=private_reflected)
    extra=tuple(a+b for a,b in zip(control_extra,private_extra))
    return rows,extra

def verify(P,K,J,*,sealed,rows,approved_fields,trust,index,parent_map):
    return P.preissue(K,J,sealed=sealed,verified_rows=rows,
        approved_names=K.slots(sealed['bill']),approved_fields=approved_fields,
        approved_trust=trust,approved_epoch=trust[2],approved_index=index,
        approved_parent=parent_map)
