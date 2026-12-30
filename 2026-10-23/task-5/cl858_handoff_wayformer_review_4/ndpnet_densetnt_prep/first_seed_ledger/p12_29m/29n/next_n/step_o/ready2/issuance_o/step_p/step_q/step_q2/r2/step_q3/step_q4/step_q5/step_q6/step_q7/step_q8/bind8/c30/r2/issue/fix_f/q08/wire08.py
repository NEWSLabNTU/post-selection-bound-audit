from pathlib import Path
from hashlib import sha256
import sys,os,json,ast,types,subprocess
D=Path(__file__).resolve().parent
def h(b):return sha256(b).hexdigest()
def load(name,raw):
    m=types.ModuleType(name.stem)
    m.__file__=str(name)
    exec(compile(raw,str(name),'exec',dont_inherit=True),vars(m))
    return m
p=D/'startup08.py'
b=p.read_bytes()
assert h(b)=='a79cc4353a6fd5276cd4157cabfff70d3e5923bf97f21e8894e4ff9ffd5465f2'
q=load(p,b)
a,bill,read=q.inputs()
def save(p,b):
    with p.open('xb') as f:assert f.write(b)==len(b)
    assert p.read_bytes()==b
    return h(b)

I='447881f1dd767bb298a995515c642c9f3f3d4e50272307022b53295f9c8f9bdf'
ACK='3d2265c2149c08dd3f86b9cc654bb67de869b6a33d451941921986b8f804513e'
reg='eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7'
join='1d9235a25cd5eafbe03de8a7eb0509073981c3613321c4c13b481c7e500d8ed8'
P=q.W
H=D.parent
def edit(src,x,y):
    assert x in src,x
    return src.replace(x,y)
def generation(s):
    return s.replace('P12_ND_29Q07','P12_ND_29Q08').replace('29Q_AUDIT07','29Q_AUDIT08').replace('08_E30H','08_E30I')
def write(n,s):
    if n.endswith('.py'):compile(s,n,'exec')
    digest=save(D/n,s.encode())
    print(n,digest)
    return digest
s=generation(q.get(P/'join07h.py',join).decode())
s=edit(s,'D=Path(__file__).resolve().parent.parent',"HERE=Path(__file__).resolve().parent\nD=HERE.parents[5]")
s=edit(s,'def inventory():','def prior_inventory():')
s=edit(s,'def source(inv,k):',"""def inventory():
    d=HERE/'release'
    local=json.loads(read(d/'local08.json','ff0a8e7572bd81ee52cb29323b949d8fc9baf4ccef48a7544453168cfad54b3c'))
    main=json.loads(read(d/'ordinary08.json','c9933ff1a64020e01eba885f70e3b1c056fab8950def34539db189d9bd3582d8'))
    need(set(local).isdisjoint(main))
    inv={**local,**main}
    old=prior_inventory()
    need(set(inv)==set(old))
    for k in inv:source(inv,k)
    return inv

def prior_receipts(side,support):
    prev=prior_inventory()
    need(side==module(prev,'side').PINS and support==module(prev,'phase').expect(module(prev,'Z')))
    need(len(support)==9 and len(side)==3)

def proposed08(inv):
    # Only the local release. A later authorized installation must separately verify every readback.
    Y,F,Z=[module(inv,k) for k in ('side','phase','Z')]
    folder=HERE/'release'
    side=Y.verify(folder/'side')
    support=F.verify(Z,folder/'support')
    need(Z.verify_bytes(Z.package(T))=={k: support['parent/'+k] for k in Z.BUNDLE})
    need(Y.SIDE.parent==F.TARGET.parent==PurePosixPath(VIEW).parent or
         Y.SIDE.parent.as_posix()==F.TARGET.parent.as_posix()==str(PurePosixPath(VIEW).parent))
    return {n:h(b) for n,b in side.items()},{n:h(b) for n,b in support.items()}

def source(inv,k):""")
s=edit(s,"need(side==module(inv,'side').PINS and support==module(inv,'phase').expect(module(inv,'Z')))","prior_receipts(side,support)")
s=edit(s,"    client=source(inv,'client_q.py')","    side,support=proposed08(inv)\n    client=source(inv,'client_q.py')")
s=edit(s,"support_receipt=support,side_receipt=side,parent_map=parent","support_candidate=support,side_candidate=side,parent_map=parent,\n             support_receipt=mapped['support_receipt'],side_receipt=mapped['side_receipt']")
s=edit(s,'    need(side_receipt==Y.PINS','    prior_receipts(side_receipt,support_receipt)\n    side_receipt,support_receipt=proposed08(inv)\n    need(side_receipt==Y.PINS')
s=edit(s,'def bind07(', 'def bind08(')
s=edit(s,"    data=read(p,pin)","    need(p.name=='P12_ND_29Q08_30I_register.json' and pin=='"+reg+"')\n    data=read(p,pin)\n    need(json.loads(data)['admitted_ns']==1798605573803999200)")
s=edit(s,'4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7','07732017979769b74177bd7ced2ede22868245ad19d411e08666acfa17d8e3f1')
jp=write('join08.py',s)
s=generation(q.get(P/'pack07h.py','f0dfc0b6eac12da7b24c1780ef3435e27c438cf51f31532c5201599bfc0d1474').decode())
s=s[:s.index("def original()")]+s[s.index("def decode("):s.index("def compose(")]+s[s.index("def bridge("):s.index("def render(")]+s[s.index("def pair("):s.index("PUBLIC_REFS=")]
s=edit(s,'D=HERE.parent','D=HERE.parents[5]')
s=edit(s,join,jp).replace('join07h.py','join08.py')
s='\n'.join(line for line in s.splitlines() if not line.startswith(('MAIN=','MAP=')))+'\n'
bp=write('prepare08.py',s)
s=generation(q.get(H/'custody07.py','5318757245fa614073ce815facba154a1f19d6ad1997e675a53d1d6894f6acb5').decode())
s=edit(s,'W=D.parents[3]','W=D.parents[4]')
s=edit(s,"HORDER='9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce'","HORDER='"+I+"'")
s=edit(s,"    p=types.ModuleType('bound07')","    p.pair(get(a/'ND_AUTHORITY_30I.md',HORDER),get(a/'CLAIMS_ND_AUTHORITY_30I.txt','"+ACK+"'))\n    p=types.ModuleType('bound08')")
s=edit(s,"file=W/'pack07.py'","file=D/'prepare08.py'")
s=edit(s,'08b70caa77fc50601d82e8a50f257fe9732dc0a55bf82f95ee5c26a8d333f2da',bp)
s=edit(s,'j.inventory()==inv','j.prior_inventory()==inv')
s=edit(s,"j.bind07(a/'records/P12_ND_29Q08_30H_register.json','3b453a63b62bbda9f775022e67d6987249c17e01dea7246b9ae9b71196ab3344',12873)","inv=j.inventory()\n    j.bind08(a/'records/P12_ND_29Q08_30I_register.json','"+reg+"',12873)")
s=edit(s,'1798603935413724500','1798605573803999200')
s=edit(s,'30h.stage','30i.stage')
s=edit(s,'    bundle=dict(Z.package(T))',"""    j.prior_receipts(side,support)
    side,support=j.proposed08(inv)
    bundle=dict(Z.package(T))""")
s=edit(s,"'installed')","'candidate')")
s=edit(s,"parent_present=frozenset(bundle)","parent_present=frozenset()")
s=edit(s,"side_present=frozenset(aux)","side_present=frozenset()")
s=edit(s,'(2+12+57+112)*UNIT+475136,5+112','(2+12+57+112+3+15)*UNIT+475136+unit(len(j.read(D/"release/support/outer.py",Q.PINS["outer"]))),5+112+4')
s=edit(s,"    if op=='mock':","""    if op=='software':
        S,M,A,U,P,K,Z,Q,J=[j.module(inv,k) for k in ('S','M','A','U','P','K','Z','issue','J')]
        Q.check(S=S,M=M,A=A,U=U,P=P,K=K,Z=Z,J=J)
        side,support=j.proposed08(inv)
        need(len(side)==3 and len(support)==9,'new')
        need(j.source(inv,'W')==j.source(j.prior_inventory(),'W'),'guard')
        for call in (lambda:K.slots(j.source(j.prior_inventory(),'bill')),
                     lambda:K.originals(j.source(j.prior_inventory(),'loader')),
                     lambda:Q.code(j.source(j.prior_inventory(),'S'),'S')):
            try:call()
            except ValueError:pass
            else:raise ValueError('drift')
        print('08 authentication programs, registration, planned local packages, unchanged guard and three drift refusals PASS')
        return
    if op=='mock':""")
sp=write('custody08.py',s)
s=generation(q.get(H/'hold07.ps1','ac4a01b23180e81ba3bdd09f2eff1f1ebf5de71d69dd6b8c23603a09a09eba4c').decode())
s=edit(s,'5318757245fa614073ce815facba154a1f19d6ad1997e675a53d1d6894f6acb5',sp)
s=edit(s,'custody07.py','custody08.py').replace('30h.stage','30i.stage')
write('hold08.ps1',s)
