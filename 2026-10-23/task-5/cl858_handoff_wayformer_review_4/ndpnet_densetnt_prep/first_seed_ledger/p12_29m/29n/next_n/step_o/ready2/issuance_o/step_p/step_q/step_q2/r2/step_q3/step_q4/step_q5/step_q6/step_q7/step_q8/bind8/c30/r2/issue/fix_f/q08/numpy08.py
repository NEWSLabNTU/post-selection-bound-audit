from pathlib import Path
from hashlib import sha256
import sys,os,json,ast,types,subprocess
D=Path(__file__).resolve().parent
def h(b):return sha256(b).hexdigest()
def load(name,raw):
    m=types.ModuleType(name.stem)
    m.__file__=str(name)
    exec(compile(raw,str(name),'exec',dont_inherit=True),vars(m))
    return m
p=D/'startup08.py'
b=p.read_bytes()
assert h(b)=='a79cc4353a6fd5276cd4157cabfff70d3e5923bf97f21e8894e4ff9ffd5465f2'
q=load(p,b)
a,bill,read=q.inputs()
def save(p,b):
    with p.open('xb') as f:assert f.write(b)==len(b)
    assert p.read_bytes()==b
    return h(b)

# Investigate only the previously refused instruction, using interpreter bytecode already loaded.
base=q.get(D/'check08.py','feedd56a13e714038aed94a63eca7c8148665596126ceeafb3668cec2ecf3814').decode()
src=base[base.index('source=q.get'):base.index('probe="""')]
exec(src)
probe="""import os,sys,types,collections,json,dis
"""+base.split('probe="""import os,sys,types,collections,json\n')[1].split('before=dict(os.environ)')[0]
probe=probe.replace('        S.Gate.record',"""        if name=='os.putenv' and key in known:
            print('requested',key,'literal_one',args[1]==b'1')
        S.Gate.record""")
probe+="""
assert not (set(known)&S.ALLOWED_ENV)
assert not (set(known)&set(os.environ))
sys.addaudithook(audit)
try:
    import numpy as np
except PermissionError as e:
    tb=e.__traceback__
    count=0
    while tb:
        c=tb.tb_frame.f_code
        if tb.tb_frame.f_globals.get('__name__') in ('numpy.core','numpy._core'):
            count+=1
            op=list(dis.get_instructions(c))
            i=next(n for n,t in enumerate(op) if t.argval==known)
            for t in op[i:i+65]:
                if t.opname in ('STORE_NAME','LOAD_NAME','LOAD_ATTR','LOAD_METHOD','DELETE_NAME'):
                    if t.argval not in ('envkey','env_added','environ','os','append','pop','_envkey','_env_added','_key','_env_added_keys'):continue
                    print(t.offset,t.opname,t.argval)
                elif t.opname in ('FOR_ITER','STORE_SUBSCR','CONTAINS_OP','DELETE_SUBSCR','JUMP_ABSOLUTE','JUMP_FORWARD','JUMP_BACKWARD','POP_JUMP_IF_FALSE','POP_JUMP_IF_TRUE','POP_JUMP_FORWARD_IF_FALSE','POP_JUMP_FORWARD_IF_TRUE','POP_JUMP_BACKWARD_IF_FALSE'):
                    print(t.offset,t.opname,t.arg)
                elif t.opname=='LOAD_CONST' and t.argval in (known,'1'):print(t.offset,t.opname,t.argval)
                elif t.opname=='IMPORT_NAME':print(t.offset,'import')
        tb=tb.tb_next
    assert count==1 and seen==[['os.putenv',known[0],'forbidden']]
    print('guard rejected as expected, no update')
else:raise AssertionError
"""
cmd=['wsl.exe','--distribution','Ubuntu-22.04','--cd','/','--exec','/usr/bin/env','-i',*[k+'='+v for k,v in settings.items()],'/usr/bin/python3','-IB','-X','utf8','-']
r=subprocess.run(cmd,input=(probe%(S,G,keys)).encode(),capture_output=True,timeout=25)
print('Linux local code',r.returncode,'stderr',bool(r.stderr))
print(r.stdout.decode())
assert r.returncode==0
