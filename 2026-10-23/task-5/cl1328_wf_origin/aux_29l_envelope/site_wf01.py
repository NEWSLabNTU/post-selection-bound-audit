"""AUX29L-WF01. In-domain worker only, no CLI and no exports of rows or keys."""
import hashlib, json, os, re, stat, sys
import numpy as np
import numpy.random
import entry29l as E
import request_wf29l as request
import adapter29l as adapter
import old_draw as draw
import axis_nd
from cell_k import need
from wf_site_l import Cursor, require, N, ACTIONS, FULL, NATIVE

RANDOM_TYPES = (np.random.Generator, np.random.PCG64)
ORDER = 'AUX29L-WF01'
SEEDS = ('20261006', '20261007', '20261008')
WF = tuple(s+'wf' for s in SEEDS)
LENGTH = 20000
READS = frozenset(WF) | {'prior', 'axis'}
AXIS_KEYS = ('ordered_sha','scheme','rank')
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

def digest(b):return hashlib.sha256(b).hexdigest()
def encode(value):
    return json.dumps(value,sort_keys=True,allow_nan=False,separators=(',',':')).encode()+b'\n'
def marker(s):
    return [s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns]


def selected(b, schema):
    """Only literal names on the specified original writer's wire.

    Compare requested name tokens without deserializing any other key. Walk
    delimiters only for all unrelated values. An axis has an exact schema.
    """
    def obj(i, fields, exact=False):
        need(b[i] == 123, 'object')
        names = {b'"'+k.encode('ascii')+b'"':k for k in fields}
        row = {}
        i = nonspace(b, i+1)
        while True:
            need(b[i] == 34, 'key')
            end = string_end(b,i)
            tag = names.get(b[i:end])
            i = nonspace(b,end)
            need(b[i] == 58, 'colon')
            i = nonspace(b,i+1)
            if tag is None:
                need(not exact,'axis-extra')
                i = skip(b,i)
            else:
                need(tag not in row,'duplicate')
                sub = fields[tag]
                if sub is None:
                    need(b[i] != 123,'leaf')
                    j = skip(b,i)
                    raw = b[i:j]
                    need(b'{' not in raw, 'nested-leaf')
                    row[tag] = json.loads(raw)
                    i = j
                else:
                    row[tag],i = obj(i, sub, tag=='axis')
            i = nonspace(b,i)
            if b[i] == 125:
                break
            need(b[i] == 44, 'separator')
            i = nonspace(b,i+1)
        need(set(row) == set(fields),'incomplete')
        return row, i+1
    out, end = obj(nonspace(b,0),schema)
    need(SEP.search(b,end) is None,'trailing')
    return out


def original(b):
    pins = selected(b, {'inputs':dict.fromkeys(WF)})['inputs']
    for x in pins.values():
        need(type(x) is list and len(x)==3, 'pin-width')
        size,sha,m = x
        need(type(size) is int and size>0 and type(sha) is str and
             re.fullmatch('[a-f0-9]{64}',sha) and type(m) is list and len(m)==5 and
             all(type(k) is int for k in m) and m[2]==size,'pin')
    return pins


def control(b):
    axis = selected(b, {'axis':dict.fromkeys(AXIS_KEYS)})['axis']
    need(type(axis['ordered_sha']) is str and re.fullmatch('[a-f0-9]{64}',axis['ordered_sha'])
         and axis['scheme']=='nd-key-rank-v1' and type(axis['rank']) is list and
         len(axis['rank'])==N, 'axis-shape')
    return axis


def wf_path(root, seed):
    return os.path.join(root, 'WF-MAIN-CL1313-%s-a01' % seed[-2:], 'private', 'REDUCED.bin')


class Local:
    """The path arguments are fixed by the pinned worker, never by a receipt."""
    def __init__(self,root,prior,nd,out):
        self.paths={'prior':prior+'/receipt.json','axis':nd+'/receipt.json'}
        for s in SEEDS:
            self.paths[s+'wf']=wf_path(root,s)
        need(set(self.paths)==READS and len(set(self.paths.values()))==5,'whitelist')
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
    def get(self,key,pin=None):
        need(key in self.paths and key not in self.used,'one')
        self.used.add(key)
        p=self.paths[key]
        with os.fdopen(self.access(p),'rb') as f:
            a=os.fstat(f.fileno())
            need(stat.S_ISREG(a.st_mode) and stat.S_IMODE(a.st_mode)==0o600
                 and a.st_nlink==1 and a.st_uid==os.getuid(),'private')
            if key in WF:
                need(pin is not None and marker(a)==pin[2],'input-marker')
            else:
                need(pin is None,'control')
            b=f.read()
            need(len(b)==a.st_size and marker(a)==marker(os.fstat(f.fileno()))==
                 marker(os.stat(p,follow_symlinks=False)),'stable')
        return b
    def save(self,key,b):
        need(key in ('summary','receipt') and key not in self.written,'save-once')
        self.written.add(key)
        p=self.out+'/'+key+'.json'
        with os.fdopen(self.access(p,True),'wb') as f:
            need(f.write(b)==len(b),'short-write')
            f.flush()
            os.fsync(f.fileno())
            before=marker(os.fstat(f.fileno()))
        with os.fdopen(self.access(p),'rb') as f:
            a=os.fstat(f.fileno())
            need(stat.S_ISREG(a.st_mode) and a.st_nlink==1 and a.st_uid==os.getuid()
                 and stat.S_IMODE(a.st_mode)==0o600 and f.read()==b,'readback')
            need(before==marker(a)==marker(os.fstat(f.fileno()))==
                 marker(os.stat(p,follow_symlinks=False)),'same-output')


def packet(raw, seed, full_pin, prefix_pin):
    """The existing Cursor, with draw positions 2/3 in the same header walk.
    Restore the shared axis later, only after the first real WF key set.
    """
    c = Cursor(raw)
    menus, rows, unique, counts = [], [], set(), {}
    for j in c.sequence(b't',12):
        if j == 0:
            s = c.scalar()
            require(type(s) is int and str(s)==seed,'seed')
        elif j == 1:
            for i in c.sequence(size=4):
                if i < 2:
                    c.skip()
                else:
                    require(c.scalar()==(full_pin if i==2 else prefix_pin),'draw-pair')
        elif j == 3:
            # Cursor.meta requires a literal true. Original failed seeds
            # have no b7, arms or menu and cannot be supplied as packets.
            metadata = c.meta(N,True)
        elif j == 9:
            menus = [c.menu() for _ in c.sequence(b'l',N)]
        elif j == 10:
            arms_at = c.layout(N,18)
        elif j == 11:
            for i in c.sequence(b't',N):
                row = c.b7row(True)
                key,length = row[:2]
                require(key not in unique,'duplicate-key')
                unique.add(key)
                rows.append(row)
                _,outside,actual = menus[i]
                require(outside==length,'outside')
                require(actual==31*length,'R-cross-check')
                counts[key] = actual
        else:
            c.skip()
    require(c.pos==c.end and c.block==len(raw),'boundary')
    require(sum(m[0] for m in menus)==ACTIONS,'action-total')
    baseline = c.column(metadata,0,N)
    arms = np.full((N,18),np.nan,dtype=np.float64)
    for col in (1,2,12):
        arms[:,col] = c.column(arms_at,col,N)
    arms.setflags(write=False)
    baseline.setflags(write=False)
    return str(s), True, (tuple(rows), arms, baseline), counts


def matrix_pair(M):
    need(type(M) is np.ndarray and M.shape==(LENGTH,N) and M.dtype==np.dtype('<i8')
         and M.flags.c_contiguous and not M.flags.writeable, 'draw-shape')
    return (digest(memoryview(M).cast('B')),digest(memoryview(M[:draw.PREFIX_ROWS]).cast('B')))


def work(reader,members):
    pins = original(reader.get('prior'))
    axis = control(reader.get('axis'))
    M = draw.build_matrix(N)
    M.flags.writeable = False
    full,prefix = matrix_pair(M)
    version = digest(encode(pins))
    rows,observed = [],{}
    reference = None
    for s,k in zip(SEEDS,WF):
        proof = pins[k]
        b = reader.get(k,proof)
        observed[k] = [len(b),digest(b),proof[2]]
        # Local.get checked physical markers before, during and after this read.
        need(observed[k]==proof,'input-bytes')
        p = packet(b,s,full,prefix)
        del b
        keyed = {r[0]:r[1] for r in p[2][0]}
        need(len(keyed)==N,'coverage')
        if reference is None:
            reference = keyed
            keys = axis_nd.restore(tuple(keyed),axis)
            need(axis_nd.ordered_sha(keys)==axis['ordered_sha'],'axis-before')
        else:
            need(reference==keyed,'seed-layout')
        rows.append(p)
    need(reader.used==READS,'read-closure')
    order = axis['ordered_sha']
    ids = tuple(range(LENGTH))
    expected = E.Header(ORDER,'Wayformer',version,order,full,SEEDS,(True,)*3,ids,M,keys)
    source = E.Header(ORDER,request.MODEL,digest(encode(observed)),axis_nd.ordered_sha(keys),
                      full,tuple(p[0] for p in rows),tuple(p[1] for p in rows),ids,M,keys)
    existing = adapter.Existing(E._bound(source,keys),NATIVE,'mm',
                                adapter.DEFINITION,'held-in-same-decoded-buffer')
    calls,received = [],[]
    def confirm(a,b,items,allowed,held):
        return (a is expected and b is source and items==('A25','A27') and
                allowed==held==request.FIELDS==FULL|{NATIVE} and not calls and
                set(members)==set(request.required(True)) and reader.used==READS and
                a.version==b.version==version and a.order_ref==b.order_ref==order and
                a.draw_ref==b.draw_ref==full and a.draws is b.draws is M)
    def take(fields):
        need(not calls and fields==FULL,'projection')
        calls.append(1)
        return tuple(rows)
    request.dispatch(expected,source,request.FIELDS,request.FIELDS,take,confirm,
                     received.append,members=members,existing=existing)
    need(len(received)==len(calls)==1 and reader.used==READS,'one-cell')
    result, = received
    need(set(result)=={'A25','A27',E.TAG} and all('missing' not in v for v in result.values()),
         'aggregate')
    need(axis_nd.ordered_sha(keys)==order and matrix_pair(M)==(full,prefix),'axis-after')
    summary = encode(result)
    reader.save('summary',summary)
    receipt = dict(order=ORDER,inputs=len(WF),controls=2,axis_checked=True,draw_checked=True,
                   gates_checked=True,projection=1,output=[len(summary),digest(summary)],
                   code={k:digest(v) for k,v in members.items()},readback=True)
    reader.save('receipt',encode(receipt))
    need(reader.written=={'summary','receipt'},'closure')
    return 'STORED'


def execute(root,prior,nd,out,members):
    need(os.getcwd()==out and os.path.realpath(out)==out and os.stat(out).st_uid==os.getuid()
         and stat.S_IMODE(os.stat(out).st_mode)==0o700,'destination')
    folder=os.open(out,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    reader=Local(root,prior,nd,out)
    sys.addaudithook(reader.guard)
    try:
        state=work(reader,members)
        os.fsync(folder)
        return state
    finally:os.close(folder)
