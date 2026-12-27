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
require(not any(os.path.lexists(S/n) for n in ('label_ac.json','RELEASE','RELEASE.start_line','reader_env/lib/python3.10/site-packages/custody30/peer.json')))
read(S/'outer/dispatch_path30.py','174e69a3495724af7508a39a3e6001eb3d745f112ea921d85416ff93301550e9')
