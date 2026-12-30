"""Single NDPNet job, original process only. No CLI, no fallback, no identity export."""
import os,stat,re,sys,json,hashlib
import numpy as np
import numpy.random
import axis_nd
# Trigger the exact generator imports before the access guard, without drawing.
RANDOM_TYPES=(numpy.random.Generator,numpy.random.PCG64)
import ndp29l as nd
import request_nd29l as request
import entry29l as E
import old_draw as draw
from cell_k import need,fold_of,integer,scalar

ORDER='AUX29L-ND01'
SEEDS=('20261006','20261007','20261008')
N=5858
LENGTH=20000
INPUTS=tuple(s+k for s in SEEDS for k in ('nd-meta','nd-actions'))
META={'gate':{'pass':1},'bootstrap':{'sha':1}}
ITEM={k:1 for k in ('id','fold','index')}
ITEM.update(slots='length',outside='length',actions='layout')
ITEM['F0-29']={k:1 for k in ('C_eval','S','N6','W1','W4','W2','S_abstain','N6_abstain')}
ITEM['F0-29']['other_totals']={'CG|F0':1}
TOKEN=re.compile(rb'"|[\[\]{}]')
SEP=re.compile(rb'[^ \r\n\t]')
END=re.compile(rb'[,}\]]')
def nonspace(b,i):
    m=SEP.search(b,i)
    need(m is not None,'short')
    return m.start()
def string_end(b,i):
    while True:
        j=b.find(b'"',i+1)
        need(j!=-1,'string')
        p=j-1
        while b[p:p+1]==b'\\':p-=1
        if (j-p)%2:return j+1
        i=j
def skip(b,i):
    if b[i]==34:return string_end(b,i)
    if b[i] not in (91,123):
        m=END.search(b,i)
        need(m is not None,'scalar-end')
        return m.start()
    stack=[b[i]]
    i+=1
    while stack:
        m=TOKEN.search(b,i)
        need(m is not None,'nested')
        i=m.start()
        k=b[i]
        if k==34:
            i=string_end(b,i)
            continue
        if k in (91,123):stack.append(k)
        else:need(k==stack.pop()+2,'bracket')
        i+=1
    return i
def limits(b,i):
    need(b[i]==91,'array')
    i=nonspace(b,i+1)
    if b[i]==93:return
    while True:
        j=skip(b,i)
        yield i,j
        i=nonspace(b,j)
        if b[i]==93:return
        need(b[i]==44,'array-separator')
        i=nonspace(b,i+1)

def structure(b,i,mode):
    if mode=='length':
        return sum(1 for _ in limits(b,i))
    result=[]
    for left,_ in limits(b,i):
        cols=limits(b,left)
        head=next(cols,None)
        need(head is not None,'kind')
        name=json.loads(b[head[0]:head[1]])
        if name!='R':
            result.append([name])
            continue
        indexes=tuple(cols)
        need(len(indexes)==2,'R-width')
        pos=[json.loads(b[x:y]) for x,y in indexes]
        need(all(type(v) is int for v in pos),'positions')
        result.append([name]+pos)
    return result

def pick(b,schema):
    # For an already issued JSON object. Walk boundaries of unrequested fields,
    # never build unrequested objects or parse scores outside the projection.
    def obj(i,want):
        need(b[i]==123,'object')
        result={};seen=set()
        i=nonspace(b,i+1)
        if b[i]==125:return result,i+1
        while True:
            need(b[i]==34,'key')
            j=string_end(b,i)
            name=json.loads(b[i:j])
            need(name not in seen,'duplicate')
            seen.add(name)
            i=nonspace(b,j)
            need(b[i]==58,'colon')
            i=nonspace(b,i+1)
            if name not in want:i=skip(b,i)
            elif want[name] in ('length','layout'):
                result[name]=structure(b,i,want[name])
                i=skip(b,i)
            elif want[name]==1:
                j=skip(b,i)
                result[name]=json.loads(b[i:j])
                i=j
            else:result[name],i=obj(i,want[name])
            i=nonspace(b,i)
            if b[i]==125:return result,i+1
            need(b[i]==44,'separator')
            i=nonspace(b,i+1)
    data,end=obj(nonspace(b,0),schema)
    need(SEP.search(b,end) is None,'trailing')
    return data

def digest(b):return hashlib.sha256(b).hexdigest()
def encode(value):
    return json.dumps(value,sort_keys=True,allow_nan=False,separators=(',',':')).encode()+b'\n'
def marker(s):
    return [s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns]
def old_inputs(b):
    d=pick(b,{'inputs':{k:1 for k in INPUTS}})['inputs']
    need(set(d)==set(INPUTS),'six')
    for size,sha,m in d.values():
        need(type(size) is int and size>0 and type(sha) is str and
             re.fullmatch('[a-f0-9]{64}',sha) and type(m) is list and len(m)==5 and
             all(type(x) is int for x in m) and m[2]==size,'pin')
    return d

class Local:
    """An allowlisted byte source. No logging of the receipt or rows."""
    def __init__(self,root,prior,out):
        self.paths={'prior':prior+'/receipt.json'}
        for seed in SEEDS:
            for suffix,leaf in (('nd-meta','seed.json'),('nd-actions','actions.jsonl')):
                self.paths[seed+suffix]=root+'/restricted/'+seed+'/'+leaf
        self.out=out
        self.used=set()
        self.written=set()
        self.active=None
        self.lib=tuple(os.path.abspath(d)+'/lib/python%d.%d/'%sys.version_info[:2]
                       for d in (sys.prefix,sys.base_prefix))
    def guard(self,event,args):
        if event in ('subprocess.Popen','os.system','os.rename','os.remove','os.rmdir',
                     'os.link','os.symlink','socket.connect','os.listdir','os.scandir'):
            raise PermissionError('operation')
        if event!='open' or isinstance(args[0],int):return
        p=os.path.abspath(os.fsdecode(args[0]))
        w=bool(args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND))
        if self.active==(p,w) or (not w and p.startswith(self.lib)):return
        raise PermissionError('file')
    def access(self,p,write=False):
        need(os.path.realpath(p)==p,'path')
        self.active=(p,write)
        try:
            flags=os.O_WRONLY|os.O_CREAT|os.O_EXCL if write else os.O_RDONLY|os.O_NONBLOCK
            return os.open(p,flags|os.O_NOFOLLOW|os.O_CLOEXEC,0o600)
        finally:self.active=None
    def stream(self,k,pin=None):
        need(k in self.paths and k not in self.used,'one')
        self.used.add(k)
        p=self.paths[k]
        with os.fdopen(self.access(p),'rb') as stream:
            a=os.fstat(stream.fileno())
            need(stat.S_ISREG(a.st_mode),'regular')
            if k=='prior':
                need(pin is None and a.st_uid==os.getuid() and stat.S_IMODE(a.st_mode)==0o600
                     and a.st_nlink==1,'receipt-protection')
            else:need(pin[2]==marker(a),'input-marker')
            h=hashlib.sha256()
            size=0
            for line in stream:
                h.update(line);size+=len(line)
                yield line
            need(size==a.st_size and marker(a)==marker(os.fstat(stream.fileno()))==
                 marker(os.stat(p,follow_symlinks=False)),'stable')
            if pin is not None:need([size,h.hexdigest(),marker(a)]==pin,'input-bytes')
    def save(self,key,b):
        need(key in ('summary','receipt') and key not in self.written,'save-once')
        self.written.add(key)
        p=self.out+'/'+key+'.json'
        with os.fdopen(self.access(p,True),'wb') as f:
            need(f.write(b)==len(b),'short-write')
            f.flush();os.fsync(f.fileno())
        with os.fdopen(self.access(p),'rb') as f:
            a=os.fstat(f.fileno())
            need(a.st_nlink==1 and stat.S_ISREG(a.st_mode) and a.st_uid==os.getuid()
                 and stat.S_IMODE(a.st_mode)==0o600 and f.read()==b,'readback')

def rows(stream,reference,first):
    seen=set();prev=None;inventory=None;frames=[]
    for line in stream:
        if not line.strip():continue
        row=pick(line,ITEM)
        key=row['id'];ix=integer(row['index'])
        need(type(key) is str and key and key not in seen and len(seen)<N,'keys')
        need(integer(row['fold'])==fold_of(key),'fold')
        need(prev is None or ix>prev,'index')
        prev=ix;seen.add(key)
        slots,other=row['slots'],row['outside']
        need(slots>=1,'layout')
        menu=slots,other,other>0
        if first:reference[key]=menu
        else:need(reference.get(key)==menu,'menu-lengths')
        n,l=slots-1,other
        a=row['actions']
        need(type(a) is list and len(a)==1+2*n+n*l and a[0][0]=='S0' and
             all(x[0]=='D' for x in a[1:1+n]) and all(x[0]=='O' for x in a[1+n+n*l:]),'actions')
        rb=a[1+n:1+n+n*l]
        need(all(x==['R',1+j//l,j%l] for j,x in enumerate(rb)),'legal-R')
        need(bool(rb)==bool(l),'eligible')
        f=row['F0-29']
        cols=nd.BASE|nd.COUNTS|frozenset(k for k in nd.BITS if k.split('.')[1] in f)
        if 'CG|F0' in f.get('other_totals',{}):
            cols=cols|{nd.CG}
            scalar(f['other_totals']['CG|F0'])
        if inventory is None:inventory=cols
        need(inventory==cols,'ragged')
        for bit in ('S_abstain','N6_abstain'):
            if bit in f:need(type(f[bit]) is bool,'abstain')
        if not rb:need(f.get('S_abstain',True),'S-eligibility')
        for v in ('C_eval','S','N6','W1','W4','W2'):scalar(f[v])
        frames.append(nd.Frame({'id':key,'fold':row['fold'],'F0-29':f},(len(rb),l)))
    need(len(seen)==N and seen==set(reference),'coverage')
    return frames,inventory

def process(io,members,M,axis_sink=None):
    pins=old_inputs(b''.join(io.stream('prior')))
    need(type(M) is np.ndarray and M.shape==(LENGTH,N) and M.dtype==np.dtype('<i8'),'original-shape')
    M.flags.writeable=False
    pin=draw.matrix_digest(M)
    gates=[]
    for s in SEEDS:
        k=s+'nd-meta'
        d=pick(b''.join(io.stream(k,pins[k])),META)
        need(type(d['gate']['pass']) is bool,'gate')
        need(d['bootstrap']['sha']==pin,'bootstrap')
        gates.append(d['gate']['pass'])
    need(any(gates),'no-pass')
    streams=[];reference={};held=nd.FIELDS
    for s in SEEDS:
        k=s+'nd-actions'
        frames,cols=rows(io.stream(k,pins[k]),reference,s==SEEDS[0])
        held=held&cols
        if s==SEEDS[0]:primary=tuple(f.row['id'] for f in frames)
        streams.append((s,gates[len(streams)],iter(frames)))
    need(io.used==set(INPUTS)|{'prior'},'read-closure')
    keys=tuple(reference)
    reference.clear()
    need(held==request.FIELDS.intersection(held) and nd.FIELDS==request.FIELDS,'inventory')
    # Identity is certified by the prior receipt and fresh markers+digests.
    # The two headers share the original in-memory draw matrix, not a new draw.
    identity=digest(encode(pins))
    ref=digest(encode(keys))
    ids=tuple(range(LENGTH))
    expected=E.Header(ORDER,'NDPNet',identity,ref,pin,SEEDS,tuple(gates),ids,M,keys)
    source=E.Header(ORDER,request.MODEL,digest(encode(pins)),digest(encode(primary)),pin,
        tuple(p[0] for p in streams),tuple(p[1] for p in streams),ids,M,primary)
    received=[];orders=[];calls=[]
    def confirm(a,b,items,permitted,inventory):
        return (a is expected and b is source and items==('A25','A27') and permitted==nd.FIELDS
            and inventory==held and io.used==set(INPUTS)|{'prior'} and len(keys)==N
            and a.version==identity and b.order_ref==ref and a.draw_ref==pin and
            set(members)==set(request.CORE) and not calls)
    def decode(fields):
        need(not calls and nd.BASE<=fields<=held,'decode')
        calls.append(1)
        return tuple(streams)
    wire=nd.source(E._bound(source,keys),held,decode)
    def accept_axis(order):
        need(order.keys==keys and order.draws is M and order.draw_ref==pin,'axis')
        orders.append(order)
    request.dispatch(expected,source,nd.FIELDS,wire.held,wire.take,confirm,received.append,
                     members=members,publish_order=accept_axis)
    need(len(calls)==len(received)==len(orders)==1,'delivery')
    result=received[0]
    need(set(result)=={'A25','A27',E.TAG} and result[E.TAG]=={'missing':'H_native_mm'},'output')
    if axis_sink is not None:axis_sink(orders[0])
    return result
def work(reader,members):
    axis=[]
    result=process(reader,members,draw.build_matrix(N),lambda order:axis.append(axis_nd.issue(order)))
    need(len(axis)==1,'axis-commit')
    b=encode(result)
    reader.save('summary',b)
    reader.save('receipt',encode(dict(order=ORDER,inputs=6,axis=axis[0],output=[len(b),digest(b)],
        code={k:digest(v) for k,v in members.items()},readback=True)))
    need(reader.written=={'summary','receipt'},'closure')
    return 'STORED'
def execute(root,prior,out,members):
    need(os.getcwd()==out and os.path.realpath(out)==out and os.stat(out).st_uid==os.getuid()
         and stat.S_IMODE(os.stat(out).st_mode)==0o700,'destination')
    folder=os.open(out,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    reader=Local(root,prior,out)
    sys.addaudithook(reader.guard)
    try:
        state=work(reader,members)
        os.fsync(folder)
        return state
    finally:os.close(folder)
