"""PC build of one software-only script. No authentication material, SSH invocation or installer run."""
from pathlib import Path
import ast,hashlib,re,sys,subprocess,zipfile,io
D=Path(__file__).resolve().parent
K=D.parent
T=K.parents[2]
def need(b):
    if not b:raise ValueError('pack')
def sha(x):return hashlib.sha256(x).hexdigest()
def get(path,pin):
    x=path.read_bytes()
    need(sha(x)==pin)
    return x
def data(x):
    h=x.hex().encode('ascii')
    return b'\n'.join(h[i:i+96] for i in range(0,len(h),96))
def python_body(raw):
    return raw.split(b"<<'WF_COLD_K_EOF'\n")[1].split(b'\nWF_COLD_K_EOF\n')[0]
need(Path.cwd()==T)
boot=get(K/'boot_k.py','89fe7038b7cb55cf1a814db2e2342f0a21cd79be00aca73f696c2416636da400')
batch=get(K/'batch_k.pyz','adc7648601e8397ac477683d4d6d7d02db82b69bfdb84462b528982dec00001c')
body=get(D/'install_body.py','b114b95eba882d4e8d9265ae9dcdd5a8ad87c8da29017f17ee4351ce9c2b038d')
template=get(D/'transport.sh.in','f232c4d3d6601660bcfe00a7c4f8127aa4b14dd7b6d50663645bc0e0a64af925')
log=get(T/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
with zipfile.ZipFile(io.BytesIO(batch)) as pack:
    need(len(pack.namelist())==11)
    need(sha(pack.read('cold/seed_h.sh'))=='258cf76f671092cb09e5c78711db0922f92624f4e259adec06250ebccefb19b4')
    need(sha(pack.read('cold/w06.pyz'))=='f80860b34303f2552eb635571ea5572f0767ff441c3b258592c57395950a5525')
    need(sha(pack.read('admission_k.py'))=='2dd3f9dcfc3a5838622bd1279ba579765d124b81021da1deefa40bfd5e17d0d0')
print('Pinned public archive, original loader and three target programs')
script=template
for k,v in [(b'@PUBLIC_INSTALL_BODY@',body.rstrip(b'\n')),(b'@PUBLIC_LOADER_HEX@',data(boot)),(b'@PUBLIC_ARCHIVE_HEX@',data(batch))]:
    need(script.count(k)==1)
    script=script.replace(k,v)
need(script.count(b"WF_COLD_K_EOF")==2 and b'\r' not in script and script.endswith(b'\n'))
src=python_body(script)
compile(src,'install-request','exec')
tree=ast.parse(src)
launch=tree.body[-1].value
need(isinstance(launch,ast.Call) and ast.unparse(launch.func)=='install' and not launch.keywords)
need(len(launch.args)==2 and all(ast.unparse(node.func)=='bytes.fromhex' and not node.keywords and
      len(node.args)==1 for node in launch.args))
need([bytes.fromhex(ast.literal_eval(node.args[0])) for node in launch.args]==[boot,batch])
need(src.startswith(body))
need([ast.unparse(x.func) for x in ast.walk(tree) if isinstance(x,ast.Call) and
      ast.unparse(x.func).startswith('api.')]==['api.cold'])
print('Single cold call, AST and exact payload round trip. No order, registration, release, reading or worker call')
for n in ('DENY','RM'):
    x,=[x for x in ast.parse(log).body if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name)
        and x.targets[0].id==n]
    need(not re.search(ast.literal_eval(x.value.args[0]),script.decode('ascii')))
r=subprocess.run([sys.argv[1],'--noprofile','--norc','-n'],input=script,capture_output=True)
need(r.returncode==0 and r.stdout==r.stderr==b'')
print('Original wrapper pattern check and Bash syntax only')
out=D/'install_only.sh'
with out.open('xb') as f:need(f.write(script)==len(script))
need(out.read_bytes()==script)
print('INSTALL_ONLY',len(script),sha(script))
