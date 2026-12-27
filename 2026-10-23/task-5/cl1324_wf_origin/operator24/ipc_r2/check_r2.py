"""Local byte comparison only. No operational imports or temporary files."""
from pathlib import Path
import json,hashlib,difflib,zipfile,re
here=Path(__file__).resolve().parent
old=here.parent/'ipc'
T=here.parents[2]
def require(x):
    if not x:raise ValueError('preserve')
def h(b):return hashlib.sha256(b).hexdigest()
def pinned(p,v):
    b=p.read_bytes()
    print(p.relative_to(T),v,h(b),file=out)
    require(v==h(b))
    return b
with (here/'CHECK_R2.txt').open('x',encoding='utf-8') as out:
    print('PC only / expected observed / T5',file=out)
    for i,v in [(9665,'c67f23a418318f98c01cd8afe24b4b416ed7101c667cd976f7759eadf2448687'),
                (9666,'74e32750c5ad58db2e7b9ba8feeb1276460cfb853c1d705fb5eb44ae5c032049'),
                (9670,'3273f3590d6ca195681dcac90674e5588eeed47a335af11ff265fa5bab58e08c')]:
        folder=T/'cl131_post_seed2_tools/phase_b/ssh_log'/('%d_10.4.42.241'%i)
        meta=json.loads((folder/'meta.json').read_bytes())
        require(meta['n']==i and meta['rc']==0 and meta['stdout_sha256']==v)
        pinned(folder/'stdout.txt',v)
    prior=pinned(T/'cl1318_wf_main/supervisor.py','ad60d96ded2501ea736e719e91542e22cd2a8d40db66b55e5e13f46544292579').decode()
    shared=(here/'wire24.py').read_text()
    for line in prior.splitlines():
        if line.startswith(('MFD_','F_ADD_SEALS,','F_SEAL_SEAL,','SEAL=','    create=','    create.argtypes=','    create.restype=')):
            require(line in shared)
            print('CL1318 same:',line,file=out)
    before=json.loads(pinned(old/'LAYOUT.json','47ba39ddce9183299a3b9139bbec6e1f0d029b63fc2f87e17a4927be2ea6c142'))
    index=(here/'LAYOUT.json').read_bytes()
    after=json.loads(index)
    require(set(before)==set(after) and {n for n in after if before[n]!=after[n]}=={'wf_main.py','coord_once.py','send24.py'})
    with zipfile.ZipFile(here/'O_LINK24.zip') as z:
        require(sorted(z.namelist())==sorted(list(after)+['LAYOUT.json']))
        require(z.read('LAYOUT.json')==index)
        for n,p in sorted(after.items()):
            b=z.read(n)
            print(n,p,h(b),file=out)
            require(h(b)==p)
            if after[n]!=before[n]:
                require(b==(here/n).read_bytes())
                require(not re.search(rb'os\.(memfd_create|MFD_)|fcntl\.F_(?:ADD_SEALS|GET_SEALS|SEAL_)|hasattr\(os,[\x27"]memfd_create',b))
    with (here/'R2.diff').open('x',encoding='utf-8',newline='') as diff:
        for n in ('wire24.py','send_body.py','coord_body.py','wf_body.py','pack_link24.py'):
            diff.writelines(difflib.unified_diff((old/n).read_text().splitlines(True),(here/n).read_text().splitlines(True),'ipc/'+n,'ipc_r2/'+n))
    for n in ('LAYOUT.json','O_LINK24.zip','COLD_ONLY.sh','REGISTER_WAIT_ONLY.sh','R2.diff','check_r2.py','pack_link24.py'):
        print(n,h((here/n).read_bytes()),file=out)
    print('Static only. No host, IPC, registration, issuance or trial. pidfd_open and socket bindings still require live evidence.',file=out)
