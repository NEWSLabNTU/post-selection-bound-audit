"""W10, admitted formal B metadata only. No opening, scoring, delegation or release."""
from typing import NamedTuple
from hashlib import sha256
import json

MODEL = 'DenseTNT'
SEEDS = (20261006, 20261007, 20261008)
ARMS = (('N1','0'), ('N1b','0'), ('N2','0'), ('N2','1'))


class Stop(ValueError):
    """Report a category only."""


def need(value, category):
    if not value:
        raise Stop(category)


def digest(b):
    return sha256(b).hexdigest()


def wire(v):
    return json.dumps(v,ensure_ascii=True,allow_nan=False,sort_keys=True,
                      separators=(',',':')).encode('ascii')


def pin(x):
    return type(x) is str and len(x)==64 and all(c in '0123456789abcdef' for c in x)


def text(x):
    return type(x) is str and bool(x.strip()) and not x.startswith(('toy:','mock:','paper-'))


class Gate(NamedTuple):
    model:str
    seed:int
    source:tuple         # independent, ordered formal B identity for this branch
    receipt:str
    passed:bool


class Product(NamedTuple):
    model:str
    seed:int
    method:str
    index:str
    seal:str
    members:tuple
    source:tuple
    menu:str


class Main(NamedTuple):
    seed:int
    source:tuple
    complete:bool
    usable:bool
    receipt:str
    support:str          # original stable order, roster, actions, U32 and draw binding


class Permit(NamedTuple):
    seed:int
    release:str
    access:str
    gates:tuple
    products:tuple
    main:Main
    budget_ns:int
    provider_sha:str     # approved worker factory file, no path from a data stream


def admission(p):
    """Structure only. Original holder separately authenticates the exact permit."""
    need(type(p) is Permit and type(p.seed) is int and p.seed in SEEDS,'seed')
    need(text(p.release) and text(p.access) and pin(p.provider_sha)
         and type(p.budget_ns) is int and p.budget_ns>0,'authority')
    sources={}
    need(type(p.gates) is tuple and len(p.gates)==3,'gates')
    for g in p.gates:
        need(type(g) is Gate and type(g.seed) is int and g.seed in SEEDS
             and g.seed not in sources and g.model==MODEL and g.passed is True
             and pin(g.receipt) and type(g.source) is tuple and g.source
             and all(text(s) for s in g.source),'gate')
        sources[g.seed]=g.source
    need(len({g.receipt for g in p.gates})==3,'gate-receipts')
    need(type(p.products) is tuple and len(p.products)==12,'inventory')
    by={}
    for a in p.products:
        need(type(a) is Product and type(a.seed) is int and a.seed in sources
             and a.model==MODEL and a.source==sources[a.seed]
             and (a.method,a.index) in ARMS and text(a.menu) and pin(a.seal)
             and type(a.members) is tuple and a.members and all(text(t) for t in a.members)
             and len(set(a.members))==len(a.members),'product')
        key=a.seed,a.method,a.index
        need(key not in by,'duplicate')
        by[key]=a
    m=p.main
    need(type(m) is Main and type(m.seed) is int and m.seed==p.seed
         and m.source==sources[p.seed] and m.complete is True and m.usable is True
         and pin(m.receipt) and pin(m.support),'target-T1')
    return tuple(by[p.seed,k,j] for k,j in ARMS)


class Match(NamedTuple):
    original_window:int
    name:str
    n1:object
    n1b:object
    u32_position:int
    u32:object


class Head(NamedTuple):
    role:str
    positions:tuple


class Routed(NamedTuple):
    seed:int
    access:str
    main:object
    full:tuple
    heads:tuple


class Tokens:
    """Same sequence as shared_j.symbol. Do not expand 12M symbols in a parent."""
    def __init__(self, w, product):
        self.w,self.p=w,product
        self.moved=w.slots+w.outside if product.method=='N2' else w.slots

    def __len__(self):
        return len(self.w.common) if self.p.method=='N2' else len(self.w.slots)*self.w.L

    def __getitem__(self,i):
        if type(i) is not int or i<0 or i>=len(self):
            raise IndexError(i)
        w,p=self.w,self.p
        moved=self.moved
        if p.method=='N1':
            s,j=divmod(i,w.L)
            key=('N1',w.slots[s],j)
            moved=(w.slots[s],)
        elif p.method=='N1b':
            key=('N1b',i)
        else:
            key=w.common[i]
        # This inherited field is the group token, not the per-window shard owner.
        # members_k.ordered checks each actual window against its assigned member.
        return (p.members[0],w.name,key,moved)


def _common(w):
    yield ('S0',)
    for s in w.slots:
        yield ('D',s)
    for s in w.slots:
        for o in w.outside:
            yield ('R',s,o)


def _row(i,w,named,ref,original,pos):
    need(type(w.common) is tuple and len(w.common)==1+len(w.slots)*(1+w.L)
         and all(type(a) is tuple and a==b and tuple(map(type,a))==tuple(map(type,b))
                 for a,b in zip(w.common,_common(w))),'physical')
    need(ref.scenario==w.name and ref.roster==(w.slots,w.outside)
         and ref.actions==w.common,'stable')
    cols=tuple((a,Tokens(w,a)) for a in named)
    head=None
    if w.L>=32:
        need(original is not None and original.locator==w.original
             and original.locator.window==w.name and ref.u32==original.row
             and original.interval==ref.interval and original.row is not None
             and original.interval is not None,'U32')
        byslot=tuple(s*w.L+d for s in range(31) for d in range(32))
        pooled=tuple(range(992))
        match=Match(i,w.name,Head('N1',byslot),Head('N1b',pooled),pos,w.original)
        head=(match,original,tuple(cols[0][1][j] for j in byslot),
              tuple(cols[1][1][j] for j in pooled))
    else:
        need(original is None and w.original is None,'U32-scope')
    return (i,w.name,cols),head


def route(p,windows,main,originals):
    """The independent final main rows use roster=(slots,outside), actions=S0/D/R."""
    named=admission(p)
    need(type(main.seed) is int and main.seed==p.seed and main.source==p.main.source
         and main.complete is True and main.usable is True and main.receipt==p.main.receipt
         and main.support==p.main.support,'main')
    need(type(windows) is tuple and len(windows)==5858 and type(main.rows) is tuple
         and main.rows and type(originals) is tuple,'scope')
    full=[]; heads=[]; seen=set()
    eligible=draws=physical=0
    for i,w in enumerate(windows):
        need(text(w.name) and w.name not in seen and type(w.final) is bool
             and type(w.L) is int and type(w.slots) is type(w.outside) is tuple
             and len(w.outside)==w.L and len(w.slots)<=31
             and (not w.L or len(w.slots)==31),'window')
        ids=w.slots+w.outside
        need(all(type(v) is int or text(v) for v in ids)
             and len(set(map(str,ids)))==len(ids),'roster')
        seen.add(w.name)
        eligible+=bool(w.L)
        draws+=len(w.slots)*w.L
        physical+=1+len(w.slots)*(1+w.L)
        if not w.final:
            need(w.original is None,'excluded-U32')
            continue
        need(len(full)<len(main.rows),'final')
        o=None
        if w.L>=32:
            need(len(heads)<len(originals),'U32-missing')
            o=originals[len(heads)]
        row,h=_row(i,w,named,main.rows[len(full)],o,len(heads))
        full.append(row)
        if h is not None:
            heads.append(h)
    need((eligible,draws,physical)==(3247,2996460,3150786),'registered')
    need(len(full)==len(main.rows) and len(heads)==len(originals),'final-coverage')
    return Routed(p.seed,p.access,main,tuple(full),tuple(heads))
