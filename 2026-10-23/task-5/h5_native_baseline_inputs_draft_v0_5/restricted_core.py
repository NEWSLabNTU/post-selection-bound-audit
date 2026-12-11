"""Fixed-SHA index metadata reader; exact four globals, no SDK/scenes/network."""
import argparse,collections,ctypes,hashlib,io,json,math,os,pickle,pickletools,re,struct,sys,time
from pathlib import Path
OUT=Path(__file__).resolve().parent;OLD=OUT.parent/'readonly_h5_four_indices_20261027'
PER_FILE=128*1024**2;TOTAL_FILES=256*1024**2;MEMORY=1024**3;CPU_SECONDS=120;WALL_SECONDS=180
MAX_ARRAY=16*1024**2;MAX_ARRAY_TOTAL=64*1024**2;MAX_ELEMENTS=2*1024**2;MAX_OPS=12000000;MAX_MEMO=2000000
BASE=set(('PROTO FRAME STOP MARK POP POP_MARK DUP NONE NEWTRUE NEWFALSE INT BININT BININT1 BININT2 LONG LONG1 LONG4 FLOAT BINFLOAT STRING BINSTRING SHORT_BINSTRING UNICODE BINUNICODE SHORT_BINUNICODE BINUNICODE8 BINBYTES SHORT_BINBYTES BINBYTES8 BYTEARRAY8 EMPTY_LIST LIST APPEND APPENDS EMPTY_TUPLE TUPLE TUPLE1 TUPLE2 TUPLE3 EMPTY_DICT DICT SETITEM SETITEMS EMPTY_SET ADDITEMS FROZENSET PUT BINPUT LONG_BINPUT MEMOIZE GET BINGET LONG_BINGET GLOBAL STACK_GLOBAL REDUCE BUILD').split())
JOB=None;NP=None
def sha(raw):return hashlib.sha256(raw).hexdigest()
def put(name,value):
    with (OUT/name).open('x',encoding='ascii') as f:json.dump(value,f,ensure_ascii=True,indent=2,allow_nan=False);f.write('\n')
def memory_guard():
    """Hard memory/CPU limits on this exact local parser process, not other tasks."""
    global JOB
    if sys.platform!='win32':raise RuntimeError('this local guard is Windows-bound; no fallback')
    from ctypes import wintypes as W
    class Basic(ctypes.Structure):
        _fields_=[('ProcessTime',ctypes.c_longlong),('JobTime',ctypes.c_longlong),('Flags',W.DWORD),('MinWS',ctypes.c_size_t),('MaxWS',ctypes.c_size_t),('Processes',W.DWORD),('Affinity',ctypes.c_size_t),('Priority',W.DWORD),('Scheduling',W.DWORD)]
    class IO(ctypes.Structure):_fields_=[(n,ctypes.c_ulonglong) for n in ('ReadOps','WriteOps','OtherOps','ReadBytes','WriteBytes','OtherBytes')]
    class Extended(ctypes.Structure):_fields_=[('Basic',Basic),('IO',IO),('ProcessMemory',ctypes.c_size_t),('JobMemory',ctypes.c_size_t),('PeakProcessMemory',ctypes.c_size_t),('PeakJobMemory',ctypes.c_size_t)]
    k=ctypes.WinDLL('kernel32',use_last_error=True)
    k.CreateJobObjectW.argtypes=[ctypes.c_void_p,W.LPCWSTR];k.CreateJobObjectW.restype=W.HANDLE
    k.SetInformationJobObject.argtypes=[W.HANDLE,ctypes.c_int,ctypes.c_void_p,W.DWORD];k.SetInformationJobObject.restype=W.BOOL
    k.AssignProcessToJobObject.argtypes=[W.HANDLE,W.HANDLE];k.AssignProcessToJobObject.restype=W.BOOL
    k.GetCurrentProcess.restype=W.HANDLE
    JOB=k.CreateJobObjectW(None,None)
    if not JOB:raise ctypes.WinError(ctypes.get_last_error())
    limits=Extended();limits.Basic.Flags=0x100|0x2;limits.ProcessMemory=MEMORY;limits.Basic.ProcessTime=CPU_SECONDS*10000000
    if not k.SetInformationJobObject(JOB,9,ctypes.byref(limits),ctypes.sizeof(limits)) or not k.AssignProcessToJobObject(JOB,k.GetCurrentProcess()):raise ctypes.WinError(ctypes.get_last_error())
    return {'process_memory_limit_bytes':MEMORY,'process_cpu_seconds':CPU_SECONDS,'parent_wall_seconds':WALL_SECONDS,'pid':os.getpid()}

class Denied(pickle.UnpicklingError):pass
class DType:
    __slots__=('value','built')
    def __init__(self,value):self.value=value;self.built=False

class Restricted(pickle._Unpickler):
    dispatch=pickle._Unpickler.dispatch.copy()
    def __init__(self,raw):
        self.started=time.monotonic();self.audit={'globals':[],'arrays':0,'array_bytes':0,'dtype_builds':0}
        self.scan(raw);super().__init__(io.BytesIO(raw),fix_imports=False,encoding='ASCII',errors='strict')
        self.functions={('numpy.core.numeric','_frombuffer'):self.buffer,('numpy','dtype'):self.dtype,
                        ('collections','defaultdict'):self.defaultdict,('builtins','int'):self.integer}
    def deadline(self):
        if time.monotonic()-self.started>CPU_SECONDS:raise Denied('parser elapsed deadline')
    def scan(self,raw):
        if len(raw)>PER_FILE:raise Denied('file cap')
        count=0;memo=0;last=None
        for op,arg,pos in pickletools.genops(raw):
            count+=1;last=(op.name,pos)
            if count%10000==0:self.deadline()
            if count>MAX_OPS or op.name not in BASE:raise Denied('opcode forbidden/limit: '+op.name+' at '+str(pos))
            if op.name=='MEMOIZE':memo+=1
            if op.name in ('PUT','BINPUT','LONG_BINPUT','GET','BINGET','LONG_BINGET') and int(arg)>MAX_MEMO:raise Denied('memo index cap')
            if memo>MAX_MEMO:raise Denied('memo count cap')
            if op.name in ('INT','LONG','LONG1','LONG4') and type(arg) is int and arg.bit_length()>256:raise Denied('integer cap')
        if last is None or last[0]!='STOP' or last[1]+1!=len(raw):raise Denied('incomplete/trailing pickle')
        self.audit['opcode_count']=count
    def find_class(self,module,name):
        self.deadline();key=(module,name)
        if key not in self.functions:raise Denied('unknown global: '+module+'.'+name)
        self.audit['globals'].append(module+'.'+name);return self.functions[key]
    def persistent_load(self,pid):raise Denied('persistent IDs forbidden')
    def dtype(self,*args):
        if len(args)!=3 or type(args[0]) is not str or args[1:]!=(False,True):raise Denied('dtype arguments')
        if not re.fullmatch(r'(?:[<>=|])?(?:[iu][1248]|f[248]|c(?:8|16)|b1|\?)',args[0]):raise Denied('dtype primitive numeric code required')
        d=NP.dtype(args[0]);self.check_dtype(d);return DType(d)
    @staticmethod
    def check_dtype(d):
        if d.hasobject or d.fields is not None or d.subdtype is not None or d.metadata is not None or d.kind not in 'biufc' or not 0<d.itemsize<=16:raise Denied('object/reference/structured dtype forbidden')
    def build_dtype(self,obj,state):
        if type(obj) is not DType or obj.built:raise Denied('BUILD only once on own dtype wrapper')
        if type(state) is not tuple or len(state)!=8:raise Denied('dtype BUILD state shape')
        version,endian,subarray,names,fields,itemsize,alignment,flags=state
        if type(version) is not int or version!=3 or type(endian) is not str or endian not in ('<','>','=','|') or any(x is not None for x in (subarray,names,fields)):
            raise Denied('dtype BUILD version/byteorder/structure')
        if any(type(x) is not int for x in (itemsize,alignment,flags)) or (itemsize,alignment,flags)!=(-1,-1,0):raise Denied('dtype BUILD size/alignment/flags')
        obj.value=obj.value.newbyteorder(endian);self.check_dtype(obj.value);obj.built=True;self.audit['dtype_builds']+=1
    def buffer(self,*args):
        self.deadline()
        if len(args)!=4:raise Denied('frombuffer argument count')
        buf,dtype,shape,order=args
        if type(buf) not in (bytes,bytearray) or type(dtype) is not DType or type(shape) is not tuple or not 1<=len(shape)<=4 or order not in ('C','F') or type(order) is not str:raise Denied('frombuffer types/shape/order')
        self.check_dtype(dtype.value);n=1
        for dim in shape:
            if type(dim) is not int or dim<0 or dim>MAX_ELEMENTS:raise Denied('shape dimension')
            n*=dim
            if n>MAX_ELEMENTS:raise Denied('array element cap')
        size=n*dtype.value.itemsize
        if size!=len(buf) or size>MAX_ARRAY or self.audit['array_bytes']+size>MAX_ARRAY_TOTAL:raise Denied('array byte-length/cap mismatch')
        self.audit['arrays']+=1;self.audit['array_bytes']+=size
        a=NP.frombuffer(buf,dtype=dtype.value,count=n).reshape(shape,order=order);a.flags.writeable=False;return a
    def integer(self,*args):
        if args:raise Denied('int only permitted as zero-argument defaultdict factory')
        return 0
    def defaultdict(self,*args):
        if len(args)!=1 or (args[0] is not None and args[0]!=self.integer):raise Denied('defaultdict factory only int/None')
        return collections.defaultdict(int if args[0] is not None else None)
    def reduce(self):
        args=self.stack.pop();fn=self.stack[-1]
        if type(args) is not tuple or fn not in self.functions.values():raise Denied('REDUCE only exact approved wrappers')
        self.stack[-1]=fn(*args)
    def build(self):
        state=self.stack.pop();self.build_dtype(self.stack[-1],state)
    dispatch[pickle.REDUCE[0]]=reduce
    dispatch[pickle.BUILD[0]]=build

def primitive(value):
    if value is None:return b'N'
    if type(value) is bool:return b'\x88' if value else b'\x89'
    if type(value) is int:return b'J'+struct.pack('<i',value)
    if type(value) is str:
        s=value.encode('utf-8');return b'X'+struct.pack('<I',len(s))+s
    if type(value) is bytes:return b'B'+struct.pack('<I',len(value))+value
    if type(value) is tuple:return b'('+b''.join(primitive(v) for v in value)+b't'
    raise TypeError(type(value))
def dtype_payload(code='f8',state=(3,'<',None,None,None,-1,-1,0)):
    return b'cnumpy\ndtype\n'+primitive((code,False,True))+b'R'+primitive(state)+b'b'
def array_payload(code='f8',shape=(2,),buf=struct.pack('<dd',1.5,-2.0),state=(3,'<',None,None,None,-1,-1,0)):
    return b'\x80\x04cnumpy.core.numeric\n_frombuffer\n('+primitive(buf)+dtype_payload(code,state)+primitive(shape)+primitive('C')+b'tR.'
def fixtures():
    tests=[]
    allowed=[('numeric_array',array_payload(),[1.5,-2.0]),('int_factory',b'\x80\x04ccollections\ndefaultdict\n(cbuiltins\nint\ntR.',{}),('none_factory',b'\x80\x04ccollections\ndefaultdict\n(NtR.',{})]
    for name,raw,want in allowed:
        reader=Restricted(raw);obj=reader.load();got=obj.tolist() if isinstance(obj,NP.ndarray) else dict(obj)
        assert got==want;tests.append({'name':name,'expected':want,'actual':got,'status':'ACCEPTED','audit':reader.audit})
    denied=[('unknown_global',b'\x80\x04cos\nsystem\n.'),('object_dtype',array_payload(code='O')),
       ('dtype_BUILD_fields',b'\x80\x04'+dtype_payload(state=(3,'<',None,None,'bad',-1,-1,0))+b'.'),
       ('shape_byte_mismatch',array_payload(shape=(3,))),('array_cap',array_payload(shape=(MAX_ELEMENTS+1,))),
       ('external_buffer',b'\x80\x05\x97.'),('extension',b'\x80\x02\x82\x01.'),('persistent_id',b'\x80\x02Pforeign\n.'),
       ('bad_factory',b'\x80\x04ccollections\ndefaultdict\n'+primitive(('not-int',))+b'R.'),('arbitrary_BUILD',b'\x80\x04}Nb.')]
    for name,raw in denied:
        try:Restricted(raw).load()
        except Denied as exc:tests.append({'name':name,'expected':'REJECT','actual':str(exc),'status':'REJECTED'})
        else:raise AssertionError('fixture unexpectedly accepted '+name)
    return tests

def metadata(value,path='',depth=0):
    if depth>24:raise Denied('metadata nesting cap')
    if isinstance(value,NP.ndarray):return {'_type':'numpy.ndarray','dtype':str(value.dtype),'shape':list(value.shape),'values_omitted':True}
    if type(value) in (str,int,bool,type(None)):return value
    if type(value) is float:
        return value if math.isfinite(value) else {'_type':'float','nonfinite':str(value)}
    if type(value) in (dict,collections.defaultdict):
        if any(type(k) is not str for k in value):raise Denied('metadata non-string key at '+path)
        return {k:metadata(v,path+'/'+k,depth+1) for k,v in value.items()}
    if type(value) in (list,tuple):return [metadata(v,path+'/'+str(i),depth+1) for i,v in enumerate(value)]
    raise Denied('unsupported extracted value '+type(value).__name__+' at '+path)

def run(index):
    global NP
    start=time.time_ns();guard=memory_guard()
    # -S entry: add only the already inspected installation, never execute .pth.
    sys.path.insert(0,str(Path(sys.executable).parent/'Lib/site-packages'))
    import numpy
    NP=numpy
    env={'numpy_version':NP.__version__,'numpy_file':NP.__file__,'python':sys.version,'guard':guard}
    if index=='fixtures':
        tests=fixtures();put('FIXTURES.json',{'environment':env,'tests':tests});print(json.dumps({'fixtures':len(tests),'all_expected':True}));return 0
    i=int(index);read=json.loads((OLD/'READBACK.json').read_text(encoding='utf-8'));r=read['records'][i]
    before=(OLD/r['local_path']).stat();raw=(OLD/r['local_path']).read_bytes();after=(OLD/r['local_path']).stat()
    if len(raw)>PER_FILE or sum(x['bytes'] for x in read['records'])>TOTAL_FILES or sha(raw)!=r['sha256'] or (before.st_size,before.st_mtime_ns)!=(after.st_size,after.st_mtime_ns):raise Denied('input byte/stat binding')
    result={'file_index':i,'source':r['path'],'local_source':r['local_path'],'sha256':sha(raw),'bytes':len(raw),'environment':env,'started_ns':start}
    try:
        reader=Restricted(raw);obj=reader.load()
        if type(obj) is not dict:raise Denied('index top-level must be dictionary')
        extracted=metadata(obj)
        put('index_%d_metadata.json'%i,extracted)
        result.update(status='PARSED_RESTRICTED',records=len(obj),audit=reader.audit,first_record_keys=list(next(iter(obj.values())).keys()) if obj and isinstance(next(iter(obj.values())),dict) else None)
    except Exception as exc:result.update(status='STOPPED',error={'type':type(exc).__name__,'message':str(exc)})
    result['finished_ns']=time.time_ns();put('index_%d_result.json'%i,result);print(json.dumps(result,ensure_ascii=True));return 0 if result['status']=='PARSED_RESTRICTED' else 2
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--index',choices=['fixtures','0','1','2','3'],required=True);a=ap.parse_args();raise SystemExit(run(a.index))
