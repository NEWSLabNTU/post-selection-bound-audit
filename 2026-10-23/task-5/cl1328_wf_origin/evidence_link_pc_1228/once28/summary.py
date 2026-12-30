"""New purpose. Historical CORE/SUPPLEMENT aggregate projections only, no old recipient call."""
MODE='SUMMARY'
ABSENT=object()
SLOTS=tuple(CANDIDATE)
POS={key:i for i,key in enumerate(SLOTS)}
NUM=re.compile(rb'-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[Ee][+-]?[0-9]+)?')
def unpack(span):
    b,l,h=span
    return b[l:h]
def blank(span):
    b,l,h=span
    return h-l==4 and b[l:h]==b'null'

def array(span,limit=1024):
    # receipt.wire uses only compact arrays, quoted keys, scalar leaves and null.
    # Slice offsets only. No unpacking of unrequested siblings or base.T3.
    b,l,h=span
    need(h-l>=2 and b[l]==91 and b[h-1]==93)
    if h-l==2:return []
    out=[]
    quote=slash=False
    depth=0
    start=l+1
    for i in range(start,h-1):
        c=b[i]
        if quote:
            if slash:slash=False
            elif c==92:slash=True
            elif c==34:quote=False
        elif c==34:quote=True
        elif c==91:depth+=1
        elif c==93:depth-=1
        elif c==44 and depth==0:
            need(start<i and len(out)<limit)
            out.append((b,start,i))
            start=i+1
        need(0<=depth<=64)
    need(not quote and depth==0 and start<h-1 and len(out)<limit)
    out.append((b,start,h-1))
    return out

def key_of(span):
    need(span[2]-span[1]<=240)
    v=json.loads(unpack(span),parse_constant=reject)
    if type(v) is list:
        need(len(v)==2 and all(type(s) is int and s in SEEDS for s in v))
        return tuple(v)
    need(type(v) is str or (type(v) is int and v in SEEDS))
    return v

def mapping(span):
    m={}
    for entry in array(span):
        row=array(entry,2)
        need(len(row)==2)
        k=key_of(row[0])
        need(k not in m)
        m[k]=row[1]
    return m

def scalar(path,v):
    need(type(v) in (int,float) and math.isfinite(v))
    counts=('n','n2','excluded','exact','defined','split','L1','common','near','raw_difference','L2','same','both','inclusive',SAME)
    if (path[-1] in counts or path[-2] in ('constant','above_middle_below') or
        (len(path)==9 and path[4]=='T1' and path[5] in ('r_in','r_out','d') and path[6]==2 and path[8]==0)):
        need(type(v) is int and v>=0)
    return v

def branches():
    t={}
    for path in SLOTS:
        v=t
        for k in path:v=v.setdefault(k,{})
    return t

def visit(block,path,node,answer):
    if block is ABSENT:return
    if blank(block):
        def nulls(p,v):
            if not v:answer[POS[p]]=['NULL']
            else:
                for k,x in v.items():nulls(p+(k,),x)
        nulls(path,node)
        return
    if not node:
        need(block[2]-block[1]<=64)
        raw=unpack(block)
        need(NUM.fullmatch(raw))
        answer[POS[path]]=['VALUE',scalar(path,json.loads(raw))]
        return
    # Integer seed keys are only used at CORE[2] (handled by project).
    if all(type(k) is int for k in node):
        items=array(block,len(node))
        need(len(items)==len(node) and set(node)==set(range(len(node))))
        fields=dict(enumerate(items))
    else:
        fields=mapping(block)
        if path[0]=='SIDE':
            ignored={'T3','m_mm','n','replaceable'} if len(path)==4 and path[3]==0 else set()
            need(set(fields)<=set(node)|ignored)
        elif len(path)==4:
            need(set(fields)<=set(node)|{'median','q25','q75','median_ci95'})
        if 'n' in node and any(k in fields for k in ('five','main95','nominal9875','ci95','median_ci95')):
            if 'n' not in fields:return
            nb=unpack(fields['n'])
            need(len(nb)<=16 and nb.isdigit())
            if int(nb)<=4:
                for k in ('five','main95','nominal9875','ci95','median_ci95'):
                    if k in fields:need(blank(fields[k]))
    for k,v in node.items():visit(fields.get(k,ABSENT),path+(k,),v,answer)

def project(core,side):
    cols=[['MISSING'] for _ in SLOTS]
    t=branches()
    c=array((core,0,len(core)),3)
    need(len(c)==3)
    gates=mapping(c[1])
    need(set(gates)==set(SEEDS))
    passed=[]
    for s in SEEDS:
        flag=unpack(mapping(gates[s])['pass'])
        need(flag in (b'true',b'false'))
        if flag==b'true':passed.append(s)
    passed=tuple(passed)
    for i,key in enumerate(SLOTS):
        v=classify(key,passed=passed)
        need(v in ('REVIEW_ONLY','INELIGIBLE'))
        if v=='INELIGIBLE':cols[i]=['INELIGIBLE']
    stats=mapping(c[2])
    need(set(stats)<=set(passed))
    for s in passed:
        visit(stats.get(s,ABSENT),('CORE',2,s),t['CORE'][2][s],cols)
    if side is not None:
        top=mapping((side,0,len(side)))
        need(set(top)<=set('core pairs ratios direction arms conditional archive gain20_mm gain21_tables'.split()))
        need(unpack(top['core'])==b'"'+sha(core).encode('ascii')+b'"')
        pp=mapping(top['pairs']) if 'pairs' in top and not blank(top['pairs']) else {}
        need(set(pp)<=set(PAIRS))
        for k in PAIRS:
            span=pp.get(k,ABSENT)
            if not all(s in passed for s in k):
                need(span is ABSENT or blank(span))
                continue
            visit(span,('SIDE','pairs',k),t['SIDE']['pairs'][k],cols)
    return cols

def collect(reader):
    reg=installation(reader)
    sc=scope_record(reader,reg)
    owner_record(reader)
    chain=prior(reader,reg,sc)
    done=all_steps(reader,chain,False)
    need(len(done)==5 and all(set(MEMBERS)<=set(done[i]['files']) for i in (1,2,3)))
    def take(name):
        try:b=reader.read(R+'pool/private/'+name)
        except Missing:return None
        need(sha(b)==done[4]['files'][name])
        return b
    core=take('CORE_PRIVATE.json')
    if core is None:return [['MISSING'] for _ in SLOTS]
    side=take('SUPPLEMENT_PRIVATE.json')
    return project(core,side)

def validate(rows):
    need(type(rows) is list and len(rows)==len(SLOTS))
    for p,r in zip(SLOTS,rows):
        need(type(r) is list and 1<=len(r)<=2)
        if len(r)==2:
            need(r[0]=='VALUE')
            scalar(p,r[1])
        else:need(r[0] in ('NULL','MISSING','INELIGIBLE'))
    return True
