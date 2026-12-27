"""PC static packaging only. Does not load any operational module, run a shell or contact a host."""
import ast,hashlib,io,json,re,zipfile
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[2]
def h(b):return hashlib.sha256(b).hexdigest()
def need(v):
    if not v:raise ValueError('preserve')
def raw(p,pin):
    b=p.read_bytes()
    need(h(b)==pin)
    return b
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def save(name,b):
    with (D/name).open('xb') as f:f.write(b)
    need((D/name).read_bytes()==b)
    print(name,len(b),h(b))
common=(D/'wire24.py').read_bytes()+b'\n'
files={name:common+(D/src).read_bytes() for name,src in (
     ('wf_main.py','wf_body.py'),('coord_once.py','coord_body.py'),('send24.py','send_body.py'))}
files['event241.py']=raw(T/'cl1324_keyan10/hp/event241.py','a5b34407abb5645df633c70458101667fb0ba4777b92e644620a2bda966ce54b')
files['operator_entry24.py']=raw(D.parent/'operator_entry24.py','e373cca9b8efea512b498e8c645e55e435cfe9cd6ce82ea59d4c15a5ee34b47a')
files['wf_parent24.py']=raw(D.parent/'wf_parent24.py','022f539a4b025db049f9799b3591869c4ae0114a54250e447126664be54ec7d1')
for name,b in files.items():ast.parse(b,filename=name)
layout=wire({name:h(b) for name,b in files.items()})
f=io.BytesIO()
with zipfile.ZipFile(f,'w') as z:
    for name,b in sorted(files.items()):z.writestr(zipfile.ZipInfo(name),b)
    z.writestr(zipfile.ZipInfo('LAYOUT.json'),layout)
archive=f.getvalue()
preamble=r"""set -euo pipefail
umask 077
ulimit -c 0
export PATH=/usr/bin:/bin
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
test "$(stat -c '%u:%a' .)" = 1000090:700
test "$(cat /proc/sys/kernel/random/boot_id)" = a11acd87-d3ec-4314-b818-3d5377592b66
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
B=/home/thsxw/WF_O_LINK24
O=/home/thsxw/WF-O-CL1307-a01
for p in "$O" "$O.entry" "$O.grant.json" "$O.server23" "$O.issue23" "$O.occupied24" WF_O_CL1306 WF_CL1324/state/O.registration.json WF_CL1324/state/O.event WF_CL1324/state/O.HOLD WF_CL1324/state/O.handover.json /tmp/tmux-1000090/WFO1307a01; do
  test ! -e "$p" && test ! -L "$p" || exit 32
done
printf '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8  %s\n' "$P" | sha256sum -c -
printf '2956760debc5e922077720e9fe27b5f38a349116714d41b2c5051601cc25b7e0  WF_CL1324/state/prepared.json\nada8ae62927a476b2893e9330c3920c449c2e9fe515e4c707ada18cf4e240976  WF_CL1324/MANIFEST.json\n' | sha256sum -c -
"""
stage=preamble+r"""test ! -e "$B" && test ! -L "$B" || exit 33
/usr/bin/python3 -I -B -S - <<'COLD'
import io,hashlib,zipfile,json,os
from pathlib import Path
def need(v):
    if not v:raise ValueError('hold')
def sha(b):return hashlib.sha256(b).hexdigest()
def sync(p):
    fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
b=bytes.fromhex('''
@DATA@
''')
need(sha(b)=='@ZIP@')
base=Path('/home/thsxw/WF_O_LINK24')
with zipfile.ZipFile(io.BytesIO(b)) as z:
    index=z.read('LAYOUT.json')
    need(sha(index)=='@LAYOUT@')
    m=json.loads(index)
    need(len(m)==6 and all(Path(k).name==k and k.endswith('.py') for k in m))
    need(sorted(z.namelist())==sorted(list(m)+['LAYOUT.json']))
    need(all(sha(z.read(k))==v for k,v in m.items()))
    base.mkdir(mode=0o700)
    (base/'code').mkdir(mode=0o700)
    (base/'state').mkdir(mode=0o700)
    for k,v in dict(m,**{'LAYOUT.json':sha(index)}).items():
        p=base/k if k=='LAYOUT.json' else base/'code'/k
        data=z.read(k)
        with p.open('xb') as out:
            need(out.write(data)==len(data))
            out.flush()
            os.fsync(out.fileno())
        need(sha(p.read_bytes())==v)
        print(k,v)
    for p in (base/'state',base/'code',base,base.parent):sync(p)
print('CODE_ONLY')
COLD
"""
arm=preamble+r"""cd "$B"
test "$(pwd -P)" = "$B"
for sub in . code state; do test "$(stat -c '%u:%a' "$sub")" = 1000090:700; done
test -z "$(ls -A state)"
sha256sum -c - <<'PINS'
@PINS@
PINS
exec /usr/bin/env -i PATH=/usr/bin:/bin HOME=/home/thsxw SHELL=/bin/bash LC_ALL=C.UTF-8 CUDA_VISIBLE_DEVICES='' /usr/bin/tmux -L WFO1307a01 -f /dev/null new-session -d -x 180 -y 40 -s WF-O-CL1307-a01 "$P" -I -B "$B/code/wf_main.py" @LAYOUT@
"""
payload=archive.hex()
stage=stage.replace('@DATA@','\n'.join(payload[i:i+128] for i in range(0,len(payload),128))).replace('@ZIP@',h(archive)).replace('@LAYOUT@',h(layout))
arm=arm.replace('@PINS@','\n'.join([h(layout)+'  LAYOUT.json']+[h(v)+'  code/'+k for k,v in sorted(files.items())])).replace('@LAYOUT@',h(layout))
guard=raw(T/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
rules={n.targets[0].id:ast.literal_eval(n.value.args[0]) for n in ast.parse(guard).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None) in ('DENY','RM')}
need(len(rules)==2 and not any(re.search(pattern,cmd) for pattern in rules.values() for cmd in (stage,arm)))
ast.parse(stage.split("<<'COLD'\n")[1].split('\nCOLD\n')[0])
need(bytes.fromhex(stage.split("bytes.fromhex('''")[1].split("'''")[0])==archive)
for n in ('wf_main.py','coord_once.py','send24.py'):save(n,files[n])
save('LAYOUT.json',layout)
save('O_LINK24.zip',archive)
save('COLD_ONLY.sh',stage.encode())
save('REGISTER_WAIT_ONLY.sh',arm.encode())
