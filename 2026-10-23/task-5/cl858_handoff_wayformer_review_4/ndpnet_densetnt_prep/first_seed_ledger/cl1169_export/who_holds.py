"""Read-only Windows Restart Manager query on one known CL1169 relay payload. Never close any other handle or stop an application."""
import ctypes as c
from ctypes import wintypes as w
from pathlib import Path
import json,hashlib
o=Path(__file__).resolve().parent
entry=json.loads((o/'records/cleanup_07_a.json').read_bytes())['items'][211]
p=Path(entry['path'])
assert p==o.parents[3]/'cl131_post_seed2_tools/phase_b/ssh_log/8254_10.4.42.243/stdout.txt'
if not p.exists():print('already absent');raise SystemExit()
assert hashlib.sha256(p.read_bytes()).hexdigest()==entry['sha']
class Proc(c.Structure):
    _fields_=[('pid',w.DWORD),('start',w.FILETIME)]
class Info(c.Structure):
    _fields_=[('proc',Proc),('app',w.WCHAR*256),('svc',w.WCHAR*64),('kind',w.DWORD),('status',w.DWORD),('session',w.DWORD),('restartable',w.BOOL)]
api=c.WinDLL('rstrtmgr.dll')
handle=w.DWORD()
key=c.create_unicode_buffer(33)
start=api.RmStartSession(c.byref(handle),0,key)
print('Expected own query start 0, observed',start)
if start==0:
    try:
        files=(w.LPCWSTR*1)(str(p))
        rc=api.RmRegisterResources(handle,1,files,0,None,0,None)
        print('Single file query',p,'expected register 0 observed',rc)
        if rc==0:
            need=w.UINT()
            count=w.UINT(64)
            buf=(Info*64)()
            reason=w.DWORD()
            rc=api.RmGetList(handle,c.byref(need),c.byref(count),buf,c.byref(reason))
            print('query code',rc,'count',count.value)
            if rc==0:
                for i in range(count.value):
                    print('holder',buf[i].app,'PID',buf[i].proc.pid)
    finally:api.RmEndSession(handle)
