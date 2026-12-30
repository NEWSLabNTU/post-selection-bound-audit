from pathlib import Path
import csv, hashlib, io, re, zlib
import json, sys
OUT=Path(__file__).resolve().parent
T5=OUT.parents[2]
AB='cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/'
PARENT=T5/AB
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
    c=load(AB+'CLAIMS_HANDOFF_AB_FIXED_29J.txt','df719796e89190da97483ed3803f73202a74b21868420fc142b5928db4701d66').decode('utf-8-sig').splitlines()
    b=load(AB+'HANDOFF_AB_FIXED_29J.md','36ed61218e2ae4b8881c80e39a3a42c8aa2c65b9afea10ad2230e21ea6409c64')
    check('receipt',c[-1],'RESULT: PASS')
    check('fill',c[1],'draft sha256 after fill: '+digest(b))
    load('cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md','32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')
    wrap=load(SH,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    pins={'admission/AB_29J_STAGE.tsv':'3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776',
          'launch_ab_29j.sh':'e0cb910991d95236b34176cf4bea33e6532f1373263e0d20eae58af7ebb0b7bf'}
    items={k:load(AB+Path(k).name,h) for k,h in pins.items()}
    table=csv.reader(io.StringIO(items['admission/AB_29J_STAGE.tsv'].decode('ascii')),delimiter='\t')
    check('schema',next(table),['path','sha256'])
    for n,h in table:
        if not re.fullmatch(r'[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+',n) or set(n.split('/')) & {'.','..'} or 't5/'+n in items:
            raise ValueError('path')
        if not n.endswith(('.py','.tsv')):
            raise ValueError('type')
        items['t5/'+n]=load(n,h)
        pins['t5/'+n]=h
    check('count',len(items),53)
    check('worker pin',pins['t5/'+AB+'worker_ab_29j.py'],'92250e76597923fbf8649d81b53c5066b4c2315b2d21dae6d1fef65bf0a84ff3')
    tree=''.join(k+'\t'+v+'\n' for k,v in sorted(pins.items())).encode('ascii')
    head="""nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'PY_AB_29K'
"""
    src=(OUT/'install.py.in').read_text(encoding='ascii').replace('__BUNDLE__',digest(tree))+'\n'
    data=[(k,zlib.compress(v,9).hex()) for k,v in items.items()]
    src+='ITEMS = [\n'+''.join('    '+repr(row)+',\n' for row in data)+']\nraise SystemExit(main())\n'
    compile(src,'<fixed-241-software>','exec')
    body=(head+src+'PY_AB_29K\n').encode('ascii')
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
