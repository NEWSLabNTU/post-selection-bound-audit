"""Offline review input. No producer import or submission path."""
import hashlib, sys, types
from pathlib import Path

D=Path(__file__).resolve().parent
L=D.parent/'link08prod'
TAG='order139_diag07_0847'
def verified(p,h):
    raw=p.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=h:
        raise ValueError('pin')
    return raw

if __name__=='__main__':
    if sys.argv[1:]!=['closed07_lines'] or not sys.flags.isolated or not sys.dont_write_bytecode:
        raise SystemExit(47)
    verified(L/'order139_collect07_return_0847.out','da8dca4293ee91eeb2354a4714c0eecf16f26da716aa7ba1df1fd27626c9f044')
    verified(L/'order139_collect07_return_0847.status','0295b186820e7ad3d23f215dcb887e92a8808c4da7b46bd9ad29ecfe32f9c451')
    packet=verified(D/'frames07.py','ef3dc95686bdb09467c499d0dd4f8d939d7ef6f7a834059ef63943ab3a2cd810')
    src=verified(L/'contact08.py','7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33')
    mod=types.ModuleType('contact08')
    mod.__file__=str(L/'contact08.py')
    exec(compile(src,mod.__file__,'exec'),mod.__dict__)
    mod.deliver(TAG,'/usr/bin/python3 -IBS -',packet)
