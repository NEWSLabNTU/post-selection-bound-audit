"""Body for the reviewed three-member controller image. No command-line action.
_MEMBERS and _BILL are supplied only in the sealed build. The original trusted
holder must authenticate that entire image before loading. Never take business
input, software paths, role grants or pins from environment or argv.
"""
from base64 import b64decode
import builtins
from hashlib import sha256
from importlib import util
from inspect import signature
from pathlib import Path, PurePosixPath
import sys
from types import MappingProxyType, SimpleNamespace
import re

def _need(ok,name):
    if not ok:
        raise ValueError(name)

def _decode(encoded):
    _need(type(encoded) is tuple and len(encoded)==len(_BILL)==3,'members')
    blobs={}
    for (rel,size,digest),text in zip(_BILL,encoded):
        b=b64decode(text,validate=True)
        _need(len(b)==size and sha256(b).hexdigest()==digest,'source-pin')
        blobs[PurePosixPath(rel)]=b
    _need(len(blobs)==3,'duplicate')
    return MappingProxyType(blobs)

def _load():
    """Load the exact original sources from a closed, verified read-only tree.
    No path emulation is active for owner, worker, budget records or run files.
    """
    blobs=_decode(_MEMBERS)
    keys=tuple(blobs)
    deps={keys[0]:('_p12_foreground',keys[1]),keys[1]:('_p12_existing_joint_budget',keys[2])}
    loaded=[]

    class Source(PurePosixPath):
        def read_bytes(self):
            return blobs[PurePosixPath(self)]
        def resolve(self):
            _need(self in blobs,'source-name')
            return self

    class Loader:
        def __init__(self,key):
            self.key=key
        def create_module(self,spec):
            return None
        def exec_module(self,m):
            key=self.key
            _need(len(loaded)<3 and key==keys[len(loaded)],'order')
            loaded.append(key)
            origin=Source(key)
            def module_path(value,*parts):
                if value is origin and initializing:
                    _need(not parts,'source-args')
                    return origin
                return Path(value,*parts)
            def spec_at(name,location):
                _need(initializing and type(location) is Source and
                      deps.get(key)==(name,PurePosixPath(location)),'nonmember')
                return util.spec_from_loader(name,Loader(PurePosixPath(location)))
            def source_import(name,globals=None,locals=None,fromlist=(),level=0):
                if initializing and not level and key in deps:
                    if name=='pathlib' and fromlist==('Path',):
                        return SimpleNamespace(Path=module_path)
                    if name=='importlib.util' and not fromlist:
                        return SimpleNamespace(util=SimpleNamespace(
                            spec_from_file_location=spec_at,module_from_spec=util.module_from_spec))
                return builtins.__import__(name,globals,locals,fromlist,level)
            initializing=True
            m.__file__=origin
            m.__dict__['__builtins__']=dict(vars(builtins),__import__=source_import)
            try:
                code=compile(blobs[key],'<controller/'+str(key)+'>','exec',dont_inherit=True)
                exec(code,m.__dict__)
            finally:
                initializing=False

    spec=util.spec_from_loader('_p12_controller_29o',Loader(keys[0]))
    module=util.module_from_spec(spec)
    spec.loader.exec_module(module)
    _need(tuple(loaded)==keys and module.f.budget is module.b,'load-chain')
    return module

def _pin(d):
    return type(d) is str and d!='0'*64 and re.fullmatch('[0-9a-f]{64}',d) is not None

def _bind(U,runtime_binding,entry_pair,attempt,terms,now_ns):
    _need(type(runtime_binding) is tuple and len(runtime_binding)==3 and
          _pin(runtime_binding[2]) and callable(getattr(runtime_binding[0],'supervise',None)),
          'runtime-binding')
    _need(type(entry_pair) is tuple and len(entry_pair)==2 and _pin(entry_pair[1])
          and type(entry_pair[0]) is str and PurePosixPath(entry_pair[0]).is_absolute()
          and PurePosixPath(entry_pair[0]).suffix=='.py','entry-pair')
    _need(type(terms) is dict and set(terms)=={'sample','scope','chosen','confirmed_row'}
          and type(terms['chosen']) is tuple,'terms')
    sample=terms['sample']
    scope=U.b.Envelope(**terms['scope'])
    chosen=tuple(U.b.Need(**v) for v in terms['chosen'])
    row=terms['confirmed_row']
    U._valid(U.ND,row)
    _need(U.f.row_for(U.ND,sample,scope,chosen,now_ns)==row,'confirmed')
    args=(U.ND,runtime_binding,entry_pair,attempt,sample,scope,chosen,row)
    signature(U.parent).bind(*args)
    return args

def enter(runtime_binding,entry_pair,attempt,terms):
    """Only in the original authenticated fresh parent after independent issuance."""
    import time
    _need(sys.flags.isolated and sys.dont_write_bytecode and __debug__,'boot')
    U=_load()
    args=_bind(U,runtime_binding,entry_pair,attempt,terms,time.time_ns())
    return U.parent(*args)
