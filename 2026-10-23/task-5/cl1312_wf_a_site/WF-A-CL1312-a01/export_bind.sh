set -eu
umask 077
test "$(id -un)" = thsxw
test "$(hostname)" = arm-a100
exec /usr/bin/env -i PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES='' /usr/bin/python3 -ISB - <<'PY'
import os,sys,time,json,base64,stat,hashlib,subprocess
from pathlib import Path
D=Path('/tmp3/thsxw_wf/womd_v1')/'wft_handoff_cl1312_code_a01'
def need(v):
    if not v:raise ValueError('HOLD')
def sync(p):
    fd=os.open(p,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
def sha(b):return hashlib.sha256(b).hexdigest()
def fetch(p):
    t=p.lstat()
    need(t.st_uid==os.geteuid() and stat.S_ISREG(t.st_mode) and stat.S_IMODE(t.st_mode)==0o600 and t.st_nlink==1)
    need(p.resolve(strict=True)==p and t.st_size<1024*1024)
    return p.read_bytes()
def store(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    sync(p.parent)
    need(fetch(p)==b)
need(D.parent.resolve(strict=True)==D.parent and os.getuid()==os.geteuid()==1000090)
cmd=['/usr/bin/python3','-ISB',str(D/'run.py'),'inspect','export','08d08cc5660b8d3f717e1a75e50c99d8e88acf7870d916b4e71fe2227d02c765','3649bf33763a96cebcb51e371034a4abd17e448bd7cbbcdafc249da01ef342b6']

b=b'{"export":{"der":"308201a73082014ea00302010202141e0faed107dd2a6f2efae204e66278d24afafb65300a06082a8648ce3d040302304b3149304706035504030c4039366164666233653533353766613039313166653630356331303138663634323439353563383664633664323733396161383462376433373865663830333134301e170d3236313231363135303535305a170d3236313231363135313534355a304b3149304706035504030c40393661646662336535333537666130393131666536303563313031386636343234393535633836646336643237333961613834623764333738656638303331343059301306072a8648ce3d020106082a8648ce3d03010703420004e30ead62fe9123cf556ed30d6e6f63586cd55b10d03e3bc24f08d9171da12848fda549a0c6e16d2318cb0d35d200aa9b8413cca3bc0891175b450e0495c489c1a310300e300c0603551d130101ff04023000300a06082a8648ce3d0403020347003044022031e2130eb5df45ca2420d029d27976e4cad1dcbf9fad2870414b41ebc37a89d7022064844e137849b72c530e5825c794f605c8f9f6b74ea67954578afd758746f706","source":true,"spec":{"hosts":["arm-a100","newslab-server-241"],"limits":[100663377,66],"pair":"3649bf33763a96cebcb51e371034a4abd17e448bd7cbbcdafc249da01ef342b6","route":"pc-pipes-tls13","seconds":475,"seed":0}},"receive":{"der":"308201a83082014ea00302010202143f642e7a49d990835fc78e6efd3fc1a940af9616300a06082a8648ce3d040302304b3149304706035504030c4031363165633664346436353839656630383765366161383237336139653632636330306633336561353032363336643361633939323532653931366161656634301e170d3236313231363135303534385a170d3236313231363135313534335a304b3149304706035504030c40313631656336643464363538396566303837653661613832373361396536326363303066333365613530323633366433616339393235326539313661616566343059301306072a8648ce3d020106082a8648ce3d030107034200042ed9ad5f10c2c719bf019f465a4f0d746a9ae7807fb52c856afe06663b6077c2f39efb64df2f2049094a12a5fb1e5bb628657f94b51194bb566ae9e798b154e5a310300e300c0603551d130101ff04023000300a06082a8648ce3d0403020348003045022100a12b39192efbebf348489265d108c26cd62529aac0f6a0737f25c4251cc0e34a02204304e168ef2114fcf1486f9481f8b97800c5e4767b7dded53f7ffc2ee916b043","source":false,"spec":{"hosts":["arm-a100","newslab-server-241"],"limits":[100663377,66],"pair":"3649bf33763a96cebcb51e371034a4abd17e448bd7cbbcdafc249da01ef342b6","route":"pc-pipes-tls13","seconds":475,"seed":0}}}'
store(D/'pair',b)
def publish_marker(name,expected):
    # Same directory, exclusive temporary, atomic RENAME_NOREPLACE. No cleanup on failure.
    import ctypes
    need(name in ('offer','shell','pair'))
    final=name+'.ready'
    tmp=final+'.pending'
    d=os.open(D,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        root=os.fstat(d)
        need(root.st_uid==os.geteuid() and stat.S_IMODE(root.st_mode)==0o700 and D.resolve(strict=True)==D)
        def verify(n):
            t=os.stat(n,dir_fd=d,follow_symlinks=False)
            need(stat.S_ISREG(t.st_mode) and stat.S_IMODE(t.st_mode)==0o600)
            need(t.st_uid==os.geteuid() and t.st_nlink==1 and t.st_size==len(expected))
            need((t.st_dev,t.st_ino)==(original.st_dev,original.st_ino))
        fd=os.open(tmp,os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_WRONLY,0o600,dir_fd=d)
        with os.fdopen(fd,'wb') as f:
            need(f.write(expected)==len(expected))
            f.flush()
            os.fsync(fd)
            original=os.fstat(fd)
        verify(tmp)
        rename=ctypes.CDLL(None,use_errno=True).renameat2
        rename.argtypes=(ctypes.c_int,ctypes.c_char_p,ctypes.c_int,ctypes.c_char_p,ctypes.c_uint)
        rename.restype=ctypes.c_int
        need(rename(d,os.fsencode(tmp),d,os.fsencode(final),1)==0)
        os.fsync(d)
        verify(final)
    finally:os.close(d)
publish_marker('pair',json.dumps(sha(b)).encode())
print(json.dumps(sha(b)))

PY
