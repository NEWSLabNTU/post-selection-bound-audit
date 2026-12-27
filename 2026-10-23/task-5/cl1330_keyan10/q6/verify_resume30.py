"""Inline before the specific pinned original Q6 command. No observation of study content."""
import os,sys,stat,json,socket,hashlib
from pathlib import Path
S=Path('/home/thsxw/cl131/cl1005_multiobj/heldout/q6_cl1330_a01')
def require(ok):
    if not ok:raise ValueError('inactive station')
def read(p,h):
    z=p.lstat()
    require(p.resolve(strict=True)==p and S in p.parents and stat.S_ISREG(z.st_mode))
    require(z.st_uid==1000090 and z.st_nlink==1 and stat.S_IMODE(z.st_mode)==0o400)
    b=p.read_bytes()
    require(hashlib.sha256(b).hexdigest()==h)
    return b
require(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode)
require(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
require(Path('/proc/sys/kernel/random/boot_id').read_text().strip()=='a11acd87-d3ec-4314-b818-3d5377592b66')
require(S.resolve(strict=True)==S and Path.cwd()==S/'outer')
index=json.loads(read(S/'pins.json','e433193255384957efcea51ad05428a6e27fc107963561f094be51a85553e57c'))
require(len(index)==51 and 'outer/dispatch30.py' in index)
for n,h in index.items():read(S/n,h)
link=S/'reader_env/bin/python'
target='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
require(link.is_symlink() and os.readlink(link)==target and link.samefile(target))
read(S/'outer/dispatch_path30.py','174e69a3495724af7508a39a3e6001eb3d745f112ea921d85416ff93301550e9')

read(S/'OWNER_RESUME_10189.md','88d7bd6f24161380b26907b984fe86cde62211c5bfaff4f0e7c113a80e6da298')
read(S/'RESUME_10189.md','ee0f964aae52cda813870e15202c57a4bf5be4adb36ba6f52ebb7dd14b0f9fd7')
read(S/'outer/dispatch_resume30.py','81b8916dba3df2b9d6d38c95afb1aab7ba26448738294ac29a618fc86a439c10')
read(S/'outer/station_resume30.py','e81a0e28cc5cae298adaa83596077e551e39214f60a0a2650a4f30159bf641dc')
for name,h in index.items():
    if name.startswith('reader_env/'):read(S/name.replace('reader_env/','reader_resume30/',1),h)
newlink=S/'reader_resume30/bin/python'
require(newlink.is_symlink() and os.readlink(newlink)==target and newlink.samefile(target))
require(not any(os.path.lexists(p) for p in (S/'continuation30.json',S/'reader_resume30/lib/python3.10/site-packages/custody30/peer.json',
    S.parent/'formal',S.parent/'formal_launch',S.parent/'q6_retained_CL1330_a01')))
