"""Local byte and syntax inventory, no import of the candidate or ABI calls."""
import ast,difflib,hashlib,json,zipfile
from pathlib import Path
D=Path(__file__).resolve().parent
OLD=D.parent/'ipc_r2'
T=D.parents[2]
def need(x):
    if not x:raise ValueError('retain')
def h(b):return hashlib.sha256(b).hexdigest()
def pinned(p,want):
    b=p.read_bytes()
    print(p.relative_to(T),want,h(b),file=out)
    need(h(b)==want)
    return b
with (D/'CHECK_R3.txt').open('x',encoding='utf-8') as out:
    print('T5 relative paths / expected and observed SHA-256 / static only',file=out)
    l=T/'cl131_post_seed2_tools/phase_b/ssh_log/9701_10.4.42.241'
    meta=json.loads(pinned(l/'meta.json','bb202de983db1ba30bbdd8600b1a0c018e8920f1eb0e624b366adf00f45814df'))
    need(meta['n']==9701 and meta['rc']==0 and meta['host']=='10.4.42.241')
    pinned(D.parent/'abi24.sh',meta['request_sha256'])
    need(not pinned(l/'stderr.txt',meta['stderr_sha256']))
    evidence=pinned(l/'stdout.txt',meta['stdout_sha256']).decode()
    for x in ("('pidfd_open', None)","('pidfd_open', False)","('syscall', True)",'#define __NR_pidfd_open 434',
              "('SCM_CREDENTIALS', 2)","('SO_PEERCRED', 17)","('SO_PASSCRED', 16)",'x86_64 6.8.0-149-generic glibc 2.35 8'):
        need(x in evidence)
        print('9701',x,file=out)
    pinned(OLD/'CHECK_R2.txt','543bc35d9844974137ffb259107157f13ff27520c28476d68501656aa7b5c065')
    m=json.loads(pinned(OLD/'LAYOUT.json','37798e8e921fd2b4097a0515e21edae66d588bb482655c4c25528449c0b352e2'))
    old=pinned(OLD/'wire24.py','600813cb6bb296426bd2929fa1460e99f454de85ede2544a412aee4243068833')
    new=(D/'wire24.py').read_bytes()
    with (D/'R3.diff').open('x',encoding='utf8',newline='') as f:
        f.writelines(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),
                    'ipc_r2/wire24.py','ipc_r3/wire24.py'))
    layout=(D/'LAYOUT.json').read_bytes()
    q=json.loads(layout)
    need(set(q)==set(m) and {k for k in m if q[k]!=m[k]}=={'wf_main.py','send24.py','coord_once.py'})
    for n in ('coord_body.py','wf_body.py','send_body.py','pack_link24.py'):
        pinned(D/n,h((OLD/n).read_bytes()))
    with zipfile.ZipFile(D/'O_LINK24.zip') as z:
        need(sorted(z.namelist())==sorted(list(m)+['LAYOUT.json']) and z.read('LAYOUT.json')==layout)
        for n,pin in sorted(q.items()):
            b=z.read(n)
            need(h(b)==pin)
            print(n,pin,h(b),file=out)
            if pin==m[n]:continue
            v=pinned(OLD/n,m[n])
            need(v.startswith(old) and b==new+v[len(old):] and b==(D/n).read_bytes())
            need(b'os.pidfd_open' not in b and b'os.memfd_create' not in b)
            tree=ast.parse(b)
            calls=[x for x in ast.walk(tree) if isinstance(x,ast.Call) and isinstance(x.func,ast.Name) and x.func.id=='invoke']
            need(len(calls)==1 and ast.literal_eval(calls[0].args[0])==434)
    for name in ('LAYOUT.json','O_LINK24.zip','COLD_ONLY.sh','REGISTER_WAIT_ONLY.sh','R3.diff','check_r3.py','pack_link24.py','wire24.py'):
        print(name,h((D/name).read_bytes()),file=out)
    print('All 6 matched. Only common pidfd compatibility delta. #9701 checked metadata, not syscall success. No IPC, deployment, registration or issue.',file=out)
