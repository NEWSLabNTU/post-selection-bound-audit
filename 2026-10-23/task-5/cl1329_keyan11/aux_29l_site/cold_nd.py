# Run only from this directory under isolated Python. No calls to execute or one.
import sys,hashlib,types
def ck(name,a,b):
    print(name,'observed',a,'expected',b,flush=True)
    if a!=b:raise SystemExit(1)
ck('isolated',sys.flags.isolated,1)
ck('bytecode',sys.dont_write_bytecode,True)
with open('request_nd_site.sh','rb') as f:b=f.read()
ck('old shell',hashlib.sha256(b).hexdigest(),'1099eeb2a46ed19b51f4a2be69f2c73707a52a352c5ca33bc078c3c836c4ba1c')
body=b.split(b"<<'END_29L_ND'\n")[1].split(b'END_29L_ND\n')[0]
ck('old body',hashlib.sha256(body).hexdigest(),'a17c08aeda8097071c4995efd4dd81a4253f45a583b54fe8e1716b2e634d3f1f')
ns={'__name__':'cold'}
print('before load observed','numpy.random' in sys.modules,'expected raw observation')
exec(compile(body,'worker.py','exec'),ns)
w,core=ns['load']()
print('numpy version observed',w.np.__version__,'expected raw observation')
print('after load observed','numpy.random' in sys.modules,'expected raw observation')
print('namespace populated observed','random' in vars(w.np),'expected raw observation')
ck('no environment access',len(core),7)
print('RESULT: PASS')
