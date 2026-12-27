"""PC only. Research 11, HP07-a05. Pack research 10's PC simulation (verify_order29.py, bound to the a05 files)
with exactly the files it reads into one shell script.
The simulation uses synthetic counters and a temporary folder; it enters no holder, registry or live endpoint.
Windows Python cannot run it (no O_NOFOLLOW, pread, resource), so it runs on 241 inside a throw-away sandbox
(unshare + bwrap, the same two binaries the HP07 flow uses) in which /home and the data volumes do not exist:
the simulation sees only /usr, the Python environment (read-only) and a private /tmp that vanishes at exit.

usage: python -I -B sim_build_02.py <T5>      -> sim_a05_02.sh
"""
import base64, hashlib, io, sys, zipfile
from pathlib import Path

T = Path(sys.argv[1])
D = Path(__file__).resolve().parent
A = 'cl1329_keyan11/hp07/a05/r2/accept/'
R = 'cl1329_keyan11/hp07/a05/r2/origin/'
L = 'cl131_post_seed2_tools/phase_b/ssh_log/'
names = [A + n for n in ('verify_order29.py', 'schedule29.py', 'receive29.py')]
names += [A + 'hp29/' + p.name for p in sorted((D / 'hp29').iterdir()) if p.suffix in ('.py', '.zip', '.txt')]
names += [R + n for n in ('inputs29.py', 'origin29.py', 'offer29.json', 'holder29.json', 'device29_r2.json', 'environment29_r2.json', 'inputs_evidence29_r2.json')]
names += [L + '9715_10.4.42.241/stdout.txt', L + '9820_10.4.42.241/stdout.txt']
buf = io.BytesIO()
with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in names:
        z.writestr(zipfile.ZipInfo(n), (T / n).read_bytes())
data = buf.getvalue()
h = hashlib.sha256(data).hexdigest()
text = base64.b32encode(data).decode()
ENV = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
s = """set -eu
umask 077
date -Is
test "$(hostname)" = newslab-server-241
/usr/bin/python3 -IBS - <<'HOST'
import base64,hashlib,subprocess
data=base64.b32decode('%(text)s')
assert hashlib.sha256(data).hexdigest()=='%(h)s'
env='%(env)s'
py=env+'/bin/python'
a=['/usr/bin/unshare','--user','--map-current-user','--mount','--propagation','private','--','/usr/bin/bwrap','--unshare-net','--unshare-ipc','--unshare-pid','--new-session','--die-with-parent','--cap-drop','ALL','--clearenv','--proc','/proc','--dev','/dev','--perms','0700','--tmpfs','/tmp','--chmod','0700','/tmp']
for p in ('/usr','/etc/ld.so.cache','/etc/passwd','/etc/group','/etc/nsswitch.conf','/etc/localtime',env):a+=['--ro-bind',p,p]
for n in ('lib','lib64','bin','sbin'):a+=['--symlink','usr/'+n,'/'+n]
for k,v in {'PATH':env+'/bin:/usr/bin:/bin','LANG':'C.UTF-8','HOME':'/tmp','TMPDIR':'/tmp'}.items():a+=['--setenv',k,v]
inner='''
import io,os,subprocess,sys,zipfile
assert not os.path.lexists('/home') and not os.path.lexists('/mnt/evo/thsxw/unitraj_av2_v1/isolation') and os.listdir('/tmp')==[]
os.mkdir('/tmp/sim',0o700)
zipfile.ZipFile(io.BytesIO(sys.stdin.buffer.read())).extractall('/tmp/sim')
print('sandbox without /home, python',sys.version.split()[0],'files',sum(len(f) for _,_,f in os.walk('/tmp/sim')),flush=True)
p=subprocess.run([sys.executable,'-I','-B','%(A)sverify_order29.py'],cwd='/tmp/sim',stdin=subprocess.DEVNULL)
print('simulation rc',p.returncode,flush=True)
raise SystemExit(p.returncode)
'''
proc=subprocess.run(a+['--chdir','/tmp','--',py,'-I','-B','-c',inner],input=data,cwd='/',env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8'})
raise SystemExit(proc.returncode)
HOST
date -Is
""" % dict(text=text, h=h, env=ENV, A=A)
out = D / 'sim_a05_02.sh'
with out.open('x', newline='', encoding='ascii') as f:
    f.write(s)
print(out.name, hashlib.sha256(s.encode()).hexdigest(), len(s), 'files', len(names), 'zip', h)
