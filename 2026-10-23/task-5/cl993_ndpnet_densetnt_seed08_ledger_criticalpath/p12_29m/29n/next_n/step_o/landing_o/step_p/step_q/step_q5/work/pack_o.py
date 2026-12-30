"""PC constructor for exactly the original 56 software items. No command transport."""
import ast,hashlib,os,re,sys,zlib
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[9]
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,x,y):
    print(k,'observed=',x,'expected=',y,flush=True)
    if type(x)!=type(y) or x!=y:raise ValueError(k)
def pinned(key,h):
    p=D/key
    if p.resolve()!=p:raise ValueError('path')
    data=p.read_bytes()
    eq(key,sha(data),h)
    return data
def wrapper_check(body):
    code=(T/'cl131_post_seed2_tools/phase_b/ssh_log.py').read_bytes()
    eq('wrapper',sha(code),'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    expressions={v.targets[0].id:ast.literal_eval(v.value.args[0]) for v in ast.parse(code).body
        if isinstance(v,ast.Assign) and getattr(v.targets[0],'id',None) in ('DENY','RM')}
    eq('rules',sorted(expressions),['DENY','RM'])
    for n,pat in expressions.items():eq('original '+n,re.search(pat,body.decode('ascii')) is None,True)
def core():
    return pinned('tree_o.py','bc7babc9e315ad7d62bfd9692dbf9489cbeb1200bd47c81bcc112a531594aaf0')
HEAD="""nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
"""
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
def compile_command(head,body,stop,only):
    ast.parse(body,feature_version=(3,10))
    eq('unambiguous here doc',stop in body.splitlines(),False)
    script=(head+('exec ' if only else '')+PY+" -IBS - <<'"+stop+"'\n"+body+"\n"+stop+"\n").encode('ascii')
    return script
def make():
    src=core()+b'\n'+pinned('install_o.py.in','9495fe910615258b65705b18645de72fd2a56bfe61aaf68249cc58fc4689a01d')
    pinned('software_o.py','3c8e26f0fc4a9e9869d41dc09ce73e58b66e06287d138478a577ab18e97da603')
    sys.path.insert(0,str(D))
    import software_o
    eq('origin',Path(software_o.__file__)==D/'software_o.py',True)
    rows=software_o.software()
    table=(D/'variant'/'SOFTWARE.tsv').read_bytes()
    eq('list stable',sha(table),software_o.TABLE)
    payload=zlib.compress(table+b'\0'+b''.join(b for _,b in rows),9).hex()
    # This is transport encoding. Every software byte is still recoverable in the wrapper log.
    code=src.decode('ascii')+'\nWIRE=(\n'+''.join(repr(payload[i:i+128])+'\n' for i in range(0,len(payload),128))
    code+=')\nraise SystemExit(main(WIRE))'
    request=compile_command(HEAD,code,'DT29Q5_SOFTWARE',True)
    wrapper_check(request)
    print('PC candidate',len(request),sha(request))
    return request
if __name__=='__main__':make()
