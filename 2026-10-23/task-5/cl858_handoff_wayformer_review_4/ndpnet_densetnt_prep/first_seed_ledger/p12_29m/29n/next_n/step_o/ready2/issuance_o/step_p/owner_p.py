"""29P original custodian. No CLI, network, deployment or ticket generation.
The coordinator checks this exact source and its trusted software dependencies
before import. The observation owner is separate. All outputs stay in custody.
"""
from hashlib import sha256

PAIR=('reference_n.py','landing_pin.py')
BUILT=('issuer_n.py','keeper_n.py','entry_n.py')

def need(v,k):
    if not v:raise ValueError(k)
def number(x,low=0):return type(x) is int and x>=low
def digest(b):
    need(type(b) is bytes and len(b)>0,'bytes')
    return sha256(b).hexdigest()
def ispin(x):
    return type(x) is str and len(x)==64 and all(c in '0123456789abcdef' for c in x)

def reviewer(K,C,assembler,*,loader,bill,source_sizes,approved_trust):
    """For a later authorized, separate reproducible build only. Inputs come
    from the authenticated release and independently bound originals. No
    candidate parameter or access to any of the five pending files.
    source_sizes comes from the two original releases in the protected domain.
    assembler.build uses the original registered admin citations, so this
    function must not be run under the preparation-only dispatch.
    """
    names=K.slots(bill)
    origins=K.originals(loader)
    need(set(source_sizes)==set(PAIR) and all(number(x,1) for x in source_sizes.values()),'sources')
    expected={names[n]:(origins[n],source_sizes[n]) for n in PAIR}
    issuer=C.render(*approved_trust)
    source_pin=digest(issuer)
    built=assembler.build(issuer,source_pin)
    need(set(built)==set(BUILT) and built['issuer_n.py']==issuer,'build')
    for n,b in built.items():
        expected[names[n]]=(digest(b),len(b))
    return expected

def approve_fields(names,expected,proposed,caps):
    """Unsigned field selection. Independent reviewer authenticates expected.
    proposed contains digest and byte length only, never the actual bytes.
    """
    keys=set(names.values())
    need(set(names)==set(PAIR+BUILT) and len(keys)==5 and
         keys==set(expected)==set(proposed)==set(caps),'inventory')
    out={}
    for name in PAIR+BUILT:
        key=names[name]
        h,n=expected[key]
        a,b=proposed[key]
        need(ispin(h) and a==h and number(n,1) and number(b,1) and b==n,'version')
        need(number(caps[key],n),'cap')
        out[key]=(h,n,caps[key])
    return out

def row(unit,sizes,additional,reflected):
    """One accounting volume. Additional counts include metadata and any
    overlapping temporary/failed states beyond the explicit files."""
    need(number(unit,1) and all(number(n,1) for n in sizes),'unit')
    for r in (additional,reflected):
        need(type(r) is tuple and len(r)==2 and all(number(v) for v in r),'evidence')
    upper=sum(((n+unit-1)//unit)*unit for n in sizes)+additional[0]
    nodes=len(sizes)+additional[1]
    need(reflected[0]<=upper and reflected[1]<=nodes,'credit')
    return upper,reflected[0],nodes,reflected[1]

def bounds(K,bill,*,unit,caps,grant_cap,control_extra,private_extra,
           control_reflected,private_reflected):
    """Inside the same allocation lock. Unknowns cannot default to zero.
    One serialized atomic publisher, one reader and no retained version backlog.
    Two pairs of disjoint additional physical caps and attested reflected usage.
    Excludes original markers, charged commitments and the installed software.
    """
    names=K.slots(bill)
    need(set(caps)==set(names.values()),'caps')
    control=row(unit,(grant_cap,65536,65536,65536),control_extra,control_reflected)
    private=row(unit,tuple(caps.values()),private_extra,private_reflected)
    return dict(other_control=control,other_private=private)

def quoted_growth(rows):
    """Gross fields for K.verify's comparison, not an extra disk debit.
    Issuance must separately match every component to its covered commitment.
    """
    c,p=rows['other_control'],rows['other_private']
    return c[0]+p[0],c[2]+p[2]

def preissue(K,J,*,sealed,verified_rows,approved_names,approved_fields,
             approved_trust,approved_epoch,approved_index,approved_parent):
    """Only after independent scope/identity, observation readiness and
    same-generation checks. Caller compares the entire sealed request with
    the authenticated order, under the original one-use lock. No real write.
    """
    need(sealed['trust']==approved_trust and sealed['epoch']==approved_epoch
         and J.key(sealed['index'])==J.key(approved_index),'release')
    need(K.slots(sealed['bill'])==approved_names and sealed['approval']==approved_fields
         and sealed['parent_map']==approved_parent,'receipt')
    locks,entry,growth=K.verify(J,**sealed)
    need(growth==quoted_growth(verified_rows),'gross')
    return entry,growth
