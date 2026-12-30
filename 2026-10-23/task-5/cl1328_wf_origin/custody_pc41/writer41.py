"""Prefix of the proposed dedicated wrapper. Contains no network or filesystem paths.
Requires a single supervised anonymous input pipe and an explicit inherited handle list.
The future issuer binds this exact prefix and patched wrapper together. No CLI fallback."""
import ctypes as _c, sys as _sys, os as _os, json as _j, hashlib as _h
_U=_c.c_uint32
_H=_c.c_void_p
_K=_c.WinDLL('kernel32',use_last_error=True)
class _File(_c.Structure):
    _fields_=[('attr',_U),('times',_U*6),('volume',_U),('hi',_U),('lo',_U),('links',_U),('a',_U),('b',_U)]
_info=_K.GetFileInformationByHandle
_info.argtypes=[_H,_c.POINTER(_File)]
_set=_K.SetHandleInformation
_set.argtypes=[_H,_U,_U]
_write=_K.WriteFile
_write.argtypes=[_H,_H,_U,_c.POINTER(_U),_H]
_gl=None
def _d(x):return _h.sha256(x).hexdigest()
def _guard(v):
    if not v:raise SystemExit(42)
def _facts(h):
    f=_File()
    _guard(_info(h,_c.byref(f)) and not (f.attr & 0x410) and f.links==1 and f.hi==0)
    return [f.volume,f.a,f.b],f.lo
def preload41():
    global _gl
    _guard(_gl is None)
    h=_sys.stdin.buffer.readline(16385)
    _guard(0<len(h)<=16384 and h.endswith(b'\n'))
    cfg=_j.loads(h)
    data=_sys.stdin.buffer.read(1048577)
    _guard(0<len(data)<=1048576 and _d(data)==cfg['request'] and cfg['pid']==_os.getpid())
    _guard(type(cfg['n']) is int and cfg['n']==1 and cfg['instance'] and cfg['once'])
    _guard(_sys.argv[1:]==[cfg['host'],'--script',cfg['script'],'--timeout','120'])
    _guard(_sys.flags.isolated and _sys.dont_write_bytecode)
    pairs=cfg['writers']
    _guard(len(pairs)==4 and len({a for a,b in pairs})==4 and len({tuple(b) for a,b in pairs})==4)
    for handle,ident in pairs:
        _guard(_set(handle,1,0) and _facts(handle)==(ident,0))
    _gl=[cfg,data,0]
def bound_request41(a):
    cfg,data,phase=_gl
    _guard(not phase and a.cmd is None and not a.allow_term_own and a.script==cfg['script'])
    _guard(a.host==cfg['host'] and a.timeout==120)
    _gl[2]=1
    return data
def admit41(a,data):
    cfg,b,phase=_gl
    _guard(phase==1 and data is b and a.host==cfg['host'] and _d(data)==cfg['request'])
    _gl[2]=2
    return cfg['n']
def _win(s):return s.replace('\n','\r\n').encode('utf8')
def deposit41(meta,so,se):
    cfg,b,phase=_gl
    _guard(phase==2 and meta['request_sha256']==cfg['request'])
    _guard(type(meta['n']) is int and meta['n']==cfg['n'] and meta['host']==cfg['host'])
    _guard(meta['stdout_sha256']==_d(so) and meta['stderr_sha256']==_d(se))
    _gl[2]=3
    ok=True
    for (handle,ident),raw in zip(cfg['writers'],(so,se,_win(_j.dumps(meta,indent=1)),_win(_j.dumps(meta)+'\n'))):
        if _facts(handle)!=(ident,0):
            ok=False
            continue
        cnt=_U()
        if raw and (not _write(handle,_c.create_string_buffer(raw),len(raw),_c.byref(cnt),None) or cnt.value!=len(raw)):
            ok=False
        if _facts(handle)!=(ident,len(raw)):ok=False
    _guard(ok)
