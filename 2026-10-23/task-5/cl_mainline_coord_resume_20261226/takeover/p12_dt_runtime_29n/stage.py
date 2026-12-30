"""Offline: stage verified ABI3 runtime files in a dedicated venv. No user project imports."""
from pathlib import Path
import sys, subprocess, hashlib, base64, importlib.metadata as md
home=Path(__file__).resolve().parent
env=home/'py312'
exe=Path(r'C:\Users\12254\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe')
assert hashlib.sha256(exe.read_bytes()).hexdigest()=='50f885251e42eb8cd1fbf5d4fbcc01efdbe8b9f4d4379e16664d4d0f3d4a9869'
d=md.distribution('psutil')
assert d.version=='7.1.3' and 'Tag: cp37-abi3-win_amd64' in d.read_text('WHEEL').splitlines()
print('psutil',d.version,d.read_text('WHEEL'),flush=True)
files={}
for f in d.files:
    if len(f.parts)!=2 or not ((f.parts[0]=='psutil' and f.suffix in ('.py','.pyd')) or (f.parts[0]=='psutil-7.1.3.dist-info' and f.name in ('WHEEL','LICENSE','METADATA'))):continue
    data=f.locate().read_bytes()
    assert len(data)==f.size and f.hash.mode=='sha256' and base64.urlsafe_b64encode(hashlib.sha256(data).digest()).decode().rstrip('=')==f.hash.value
    print(f,hashlib.sha256(data).hexdigest(),flush=True)
    files[f]=data
assert len(files)==13
env.mkdir(exist_ok=False)
subprocess.run([str(exe),'-IB','-m','venv','--without-pip','--system-site-packages',str(env)],check=True)
for f,data in files.items():
    p=env/'Lib'/'site-packages'/f
    assert p.resolve().is_relative_to(env)
    p.parent.mkdir(exist_ok=True)
    with p.open('xb') as of:of.write(data)
    assert p.read_bytes()==data
subprocess.run([str(env/'Scripts'/'python.exe'),'-IB','-c',"import sys,numpy,psutil; print(sys.executable,sys.version,numpy.__version__,psutil.__version__,psutil.__file__); assert psutil.__version__=='7.1.3' and psutil.Process().memory_info().rss>0 and list(zip([1],[2],strict=True))==[(1,2)]"],check=True)
print('LOCAL INTERPRETER ONLY OK')
