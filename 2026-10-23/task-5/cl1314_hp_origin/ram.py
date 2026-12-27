"""Arithmetic for the original HP holder. No I/O, credential or execution path.
M must be a verified maximum over the complete same-version set. Functions
also accept analytical bounds as arguments for labelled stress calculations.
They cannot authenticate receipts. Nothing here issues a budget or permit.
"""
N,W,A=3139908,4817,4081
BASE=74832956439
DISK=23148481840
ROW=7233
SIDE=2*(64+2+1)
PER=ROW+SIDE
ARRAYS=(6*W+A)*60*8+A*36*8
EXCESS=DISK-N*PER

def require(v):
    if not v: raise ValueError("missing or inconsistent bound")

def positive(v):
    require(type(v) is int and v>0)
    return v

def grid(n):
    return 15+14*((n-15)//14)

# Inactive windows use 1..15 rows. Active windows use 15+14L for L>=1.
MIN_ACTIVE_MAX=grid((N-15*(W-A)+A-1)//A+13)
SINGLE=grid(N-(A-1)*29-(W-A))
TWO=30+14*((N-(A-2)*29-(W-A)-30)//14)
RAW=DISK-(N-SINGLE)*PER

def profile(max_bytes):
    m=positive(max_bytes)
    require(MIN_ACTIVE_MAX*ROW<=m<=DISK)
    # Follow the owner's numeric-only M rule for a verified maximum.
    # The historical disk bound uses JSON overhead separately.
    n=min(SINGLE,grid(m//ROW))
    require(n>=MIN_ACTIVE_MAX)
    prev=min(n,TWO-n)
    require(prev>=29 and grid(prev)==prev)
    # Solve max 728*x+480*y with x,y on the active grid and x+y<=TWO.
    # n >= prev, and decreasing x by one step frees at most one step of y.
    child=ARRAYS+728*n+480*prev
    raw=min(m,PER*n+EXCESS)
    temp=7200*n
    require(raw+temp<=2*m)
    return dict(owner_rows=m//ROW,active_rows=n,previous_rows=prev,
                selected_one=child,selected_three=3*child,
                raw_cap=raw,temporary=temp,two_buffers=raw+temp,
                owner_two_buffers=2*m,
                selected_plus_two=3*child+raw+temp,
                max_side_json=min(m,SIDE*n+EXCESS),
                action_list_length=n,block_rows=min(n,128))

def remaining(net_bytes,max_bytes):
    # Maximum additional bytes under the strict inequality. This is a
    # ceiling on all missing terms together, never an estimate of them.
    return positive(net_bytes)-1-BASE-profile(max_bytes)['selected_plus_two']

def ceiling(net_bytes):
    """Largest M compatible with just the two buffers and chosen CPU arrays.
    A strict necessary screen for this accounting choice, never sufficient.
    """
    lo,hi=MIN_ACTIVE_MAX*ROW,RAW
    if remaining(net_bytes,lo)<0:return None
    while lo<hi:
        mid=(lo+hi+1)//2
        if remaining(net_bytes,mid)>=0:lo=mid
        else:hi=mid-1
    return lo

def from_existing_evidence(max_bytes,counts,bindings,expected):
    """Use only after the original holder substantiates coverage, unchanged
    custody, writer format and authenticity. Historical digest pairs by seed.
    A result is just numeric planning information.
    """
    seeds={20261006,20261007,20261008}
    require(set(counts)==set(expected)==set(bindings)==seeds)
    for s in seeds:
        require(positive(counts[s])==W and bindings[s]==expected[s])
        require(type(bindings[s]) is tuple and len(bindings[s])==2)
        for d in bindings[s]:
            require(type(d) is str and len(d)==64 and set(d)<=set('0123456789abcdef') and int(d,16))
    require(MIN_ACTIVE_MAX*PER<=positive(max_bytes)<=RAW)
    return profile(max_bytes)
