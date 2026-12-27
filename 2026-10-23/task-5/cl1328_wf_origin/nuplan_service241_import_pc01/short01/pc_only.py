"""PC only: run the exact Python body with closed, in-memory software substitutes."""
from pathlib import Path,PurePosixPath
from types import SimpleNamespace as N
from hashlib import sha256
import ast, re, json
here=Path(__file__).resolve().parent
def read(p,h):
    b=p.read_bytes()
    assert sha256(b).hexdigest()==h
    return b.decode()
raw=read(here/'request_r2.sh','e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5')
old=read(here.parent/'verify241.py','c3bf407a717295f229a42cb0e6805d1d7cc4f2a300020e70025fcdca92607169')
wrapper=read(here.parents[2]/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
for line in wrapper.splitlines():
    if line.startswith(('DENY =','RM =')):
        assert not re.search(ast.literal_eval(ast.parse(line).body[0].value.args[0]),raw)
assert raw.startswith('set -euo pipefail\numask 077\nulimit -c 0\nexport CUDA_VISIBLE_DEVICES=""\n')
assert raw.endswith('\nWF241_IMPORT_ONLY\n')
body=raw.split("<<'WF241_IMPORT_ONLY'\n")[1].rsplit('WF241_IMPORT_ONLY',1)[0]
assert old[old.index('SYS='):old.index('def verify_only')] in body
code=compile(body,'<import-only>','exec')
def check(fault):
    digest={}
    class P(PurePosixPath):
        def resolve(self,strict):return self
        def read_bytes(self):return str(self)
    modules={}
    def module(name,file):
        m=N(__file__=str(file))
        modules[name]=m
        return m
    env={'CUDA_VISIBLE_DEVICES':''}
    if fault=='gpu':env['CUDA_VISIBLE_DEVICES']='0'
    if fault=='tmux':env['TMUX']='forbidden'
    if fault=='ssl':env['SSLKEYLOGFILE']='forbidden'
    system=N(argv=['-'],flags=N(isolated=1,optimize=0),modules=modules,path=[],dont_write_bytecode=True,
             executable=raw.split('exec ')[1].split()[0])
    def spec(name,path):
        return N(name=name,path=path,loader=N(exec_module=lambda m:None))
    util=N(spec_from_file_location=spec,module_from_spec=lambda s:N(__file__=str(s.path)))
    ns={'__name__':'__main__'}
    packages={'sys':system,'os':N(environ=env,getuid=lambda:1000090,geteuid=lambda:1000090),
        'socket':N(gethostname=lambda:'newslab-server-241'),'resource':N(RLIMIT_CORE=0,getrlimit=lambda x:(int(fault=='core'),0)),
        'pwd':N(getpwuid=lambda uid:N(pw_name='other' if fault=='user' else 'thsxw')),
        'sysconfig':N(get_config_var=lambda k:'bad' if fault=='abi' else 'cpython-310-x86_64-linux-gnu'),
        'importlib.util':N(util=util),'pathlib':N(Path=P),'json':json,
        'hashlib':N(sha256=lambda x:N(hexdigest=lambda:'bad' if x.endswith(fault) else digest[x]))}
    def imp(name,*args):
        if name=='pwd':
            digest[ns['PY']]=ns['EXE']
            digest.update({str(ns['SYS']/k):v for k,v in ns['PINS'].items()})
        if name=='numpy':
            m=module(name,'/fake/numpy/__init__.py')
            m.__version__='2.2.6'
            e=module('numpy._core._multiarray_umath','/fake/numpy/_core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so')
            digest[m.__file__]='6ae17b070c0f70a8e3cad89a510a256942e5a1f37ea5feb120cec167ed2a6236'
            digest[e.__file__]='c634eaf05367af02b815cf3d2020fbeee9b47426af1fe26cf3189e4798932dc5'
            if fault=='origin':e.__file__='/wrong'
            return m
        if name.startswith('cryptography.'):
            m=module(name,ns['SYS']/(name.replace('.','/')+'.py'))
            for k in ns['PINS']:
                if k.startswith('cryptography/') and not k.endswith('__init__.py'):
                    module(k.split('.')[0].replace('/','.'),ns['SYS']/k)
            m.backend=object()
            m.x25519=N(X25519PrivateKey=1,X25519PublicKey=None if fault=='symbol' else 1)
            m.ed25519=N(Ed25519PrivateKey=1,Ed25519PublicKey=1)
            m.Encoding=m.PublicFormat=N(Raw=1)
            m.hashes=N(SHA256=1)
            m.HKDF=m.AESGCM=1
            if fault=='path':system.path.append('bad')
            return m
        return packages[name]
    logs=[]
    ns['__builtins__']=dict(vars(__import__('builtins')),__import__=imp,print=lambda *a,**kw:logs.append(a))
    try:exec(code,ns)
    except SystemExit as e:
        assert fault and e.code==2 and logs[0][0]=='HOLD',logs
    else:
        assert fault=='OK' and len(logs)==1 and json.loads(logs[0][0])['symbols']==9
check('OK')
faults=['user','gpu','core','tmux','ssl','abi','origin','symbol','path','/python','/ed25519.py','/_openssl.abi3.so']
for fault in faults:check(fault)
print('PC substitutes only: PASS 1 positive + 12 refusals; exact body, guard patterns; no SSH, native imports or key operations')
