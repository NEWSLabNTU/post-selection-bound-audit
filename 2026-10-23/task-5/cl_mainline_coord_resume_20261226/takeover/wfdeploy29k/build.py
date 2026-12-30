from pathlib import Path
import csv, hashlib, io, re, zlib
import json, sys
OUT=Path(__file__).resolve().parent
T5=OUT.parents[2]
WF='cl1328_wf_origin/p12_29h/fit_h/29i/29k/'
SH='cl131_post_seed2_tools/phase_b/ssh_log.py'
def check(label,act,exp):
    print(label,'observed',act,'expected',exp,flush=True)
    if type(act)!=type(exp) or act!=exp:
        raise ValueError(label)
def digest(b):
    return hashlib.sha256(b).hexdigest()
def load(rel,pin):
    path=T5/rel
    check('ordinary '+rel,path.is_file() and path.resolve(strict=True)==path,True)
    b=path.read_bytes()
    check(rel,digest(b),pin)
    return b
def pack():
    stage=load(WF+'WF_29K_STAGE.tsv','91d6144546573582bc5edbd9e3b80b4b0f60d1f78f42206e7792e98e4b384299')
    authority=load(WF+'WF_29K_RUNTIME.tsv','e7c04c383dfe1503ca6dfeb24529d1290af8b709107ea5b17d00416343579a3e')
    load('cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md','32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')
    wrap=load(SH,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    table=csv.reader(io.StringIO(stage.decode('ascii')),delimiter='\t')
    check('schema',next(table),['source','target','sha256'])
    items,pins={},{}
    moves=[]
    for n,t,h in table:
        for x in (n,t):
            if not re.fullmatch(r'[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+',x) or set(x.split('/')) & {'.','..'}:
                raise ValueError('path')
            if not x.endswith('.py') and x!=WF+'WF_29K_RUNTIME.tsv':
                raise ValueError('type')
        if n!=t:moves.append((n,t))
        if 't5/'+t in items:raise ValueError('duplicate')
        items['t5/'+t]=load(n,h)
        pins['t5/'+t]=h
    check('count',len(items),32)
    check('only relocation',moves,[(WF+'measured_wf_k.py','cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py')])
    check('runtime pin',pins['t5/'+WF+'WF_29K_RUNTIME.tsv'],digest(authority))
    check('worker pin',pins['t5/'+WF+'worker_wf_k.py'],'74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577')
    runtime=csv.reader(io.StringIO(authority.decode('ascii')),delimiter='\t')
    check('purpose',next(runtime),['P12-29K-Wayformer-WOMD-simulation-only','C4513','no-F','admin-only'])
    check('independent list',sorted(('t5/'+n,h) for n,h in runtime)==sorted((n,h) for n,h in pins.items() if n.endswith('.py')),True)
    tree=''.join(k+'\t'+v+'\n' for k,v in sorted(pins.items())).encode('ascii')
    head="""nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'PY_WF_29K'
"""
    src=(OUT/'install.py.in').read_text(encoding='ascii').replace('__BUNDLE__',digest(tree))+'\n'
    data=[(k,zlib.compress(v,9).hex()) for k,v in items.items()]
    src+='ITEMS = [\n'+''.join('    '+repr(row)+',\n' for row in data)+']\nraise SystemExit(main())\n'
    compile(src,'<fixed-241-software>','exec')
    body=(head+src+'PY_WF_29K\n').encode('ascii')
    import ast
    restrictions=[s for s in ast.parse(wrap).body if isinstance(s,ast.Assign) and getattr(s.targets[0],'id',None) in ('DENY','RM')]
    check('guard count',len(restrictions),2)
    for node in restrictions:
        pat=ast.literal_eval(node.value.args[0])
        check(node.targets[0].id,re.findall(pat,body.decode('ascii')),[])
    print('count',len(items),'tree',digest(tree),'size',sum(map(len,items.values())),'request',len(body),digest(body))
    return tree,body,items

if __name__=='__main__':
    tree,body,_=pack()
    for name,b in [('FILES.tsv',tree),('request.sh',body)]:
        f=OUT/name
        with f.open('xb') as stream:
            check(name+' bytes',stream.write(b),len(b))
        check(name+' readback',digest(f.read_bytes()),digest(b))
