"""Test only. Old order numbers of both seeds plus test copies of the two new packages, on a small host whose 08B is sealed.
python pack_ocert.py ROOT   (run with the stand-in layer on PYTHONPATH)"""
import sys,os,json,time
import posix_on_pc as host
from common import *
root=Path(sys.argv[1]);z=json.loads((root/'subst2.json').read_bytes());H=root/'h';fix=json.loads((root/'fix.json').read_bytes())
numbers=dict((int(a),b) for a,b in z['numbers']);D=z['digests'];R=str(root).replace('\\','/')
def j(p,x):return write(p,enc(x))
OLD={'08':dict(base='MT_CL1330_ORDER_HIGH_S08_08',package='706acea7bb8b78dfe5e88e65be14470fce2a6d13d3127281bfd794832e4a9f55',grant='0e92d90f7a2215ca66b902b6562234f439d1234f94325b22f750324f08e4c5eb',
        start='7e9b516a93b60dfe15ff698df79b7d0ca9fcb026e9bbe3f10ff7743c0048c310',closed='fdac890182183c41c7342aedf2e8e90e93d8fc0e160df12191bd435855ef003e'),
     '07':dict(base='MT_CL1330_ORDER_HIGH_S07_07',package='a870969ad2033aa715b7e4b8d2035ffbc340bd6c072553270508158f01f73079',grant='e362462baf8b0dcf587fc82f9284af3528e41c3315a3c1ce9184ed1c5d914928',
        start='1dbb6d30ac49cd9f0c1a12458d48530fed03fd11a25c72a788fe59efd27ba2b4',closed='e4bcfd3f046507f8893ca038dea6c06b3e5a2eb3526c63b55dec387b4cc09b31')}
# the first, failed order number of 07
b=H/'MT_CL1330_ORDER_HIGH_07';c=H/'MT_CL1330_ORDER_HIGH_07_code'
for p,h in ((c/'FILES','f103d4e107232e9b6147450159c84213bf0ae628666fd1ab3a82085ae0d09aed'),(c/'grant.json','73d7b93c43d9664bfe3ed748991ece5bb5a9a193f44f5992c08b3142dee18f1e'),
    (b/'formal/START','531d98bc5dfa96b4ad36256c8b4f495d570bcc1fa9dc090c7dad23cdf5d35de9'),(b/'formal/produce.exit','36a18634e27edff448b58ca2a6baf6dd866986eaf9cb8969d424f23dc0c7cd94'),
    (b/'HOLD','8e79dbe96a43d052e59e2dd3a47ba2caf2a7be56b6850c7f5fcb2f7bb790c8f0')):D[h]=j(p,dict(synthetic=p.name,first=7))
write(b/'EXIT',b'1\n');write(c/'EXIT',b'1\n')
def package(s,name):
    src=TAIL/('ocert'+s+'_r4');files={};sub=Sub(root,D,numbers,{'evidence.py':z['lines']['evidence.py']});sh=posix(root)
    for l in (src/'FILES').read_text().splitlines():
        h,n=l.split('  ');b=(src/n).read_bytes();assert sha(b)==h
        shell=n in ('wire.py','install.py')
        if n.endswith('.py'):
            b=sub(n,b,shell)
            if shell:
                t=b.decode()
                for x in ('python3','ionice'):t=t.replace('/usr/bin/'+x,sh+'/bin/'+x)
                b=t.encode()
        files[n]=b
    out=root/'pc'/name
    for n,b in files.items():write(out/n,b,False)
    names=listing(files);write(out/'FILES',names,False)
    write(W/'records'/(root.name+'_substitutions_'+name+'.txt'),'\n'.join(n+'\t'+json.dumps(d) for n,d in sub.log).encode(),False)
    return out,sha(names)
# formal arms of the old numbers, with the package's own functions and the synthetic production module
first,_=package('08','draft08')
sys.path.insert(0,str(first))
import highest_order as h,original as o,verify_order as V,ledgers,io
import numpy as np
A,B=h.R07,h.R08;inputs=A/'full_inputs'
items=json.loads((inputs/'INPUT.json').read_bytes())['windows']
os.environ.update(CUDA_VISIBLE_DEVICES=fix['gpu'],CUBLAS_WORKSPACE_CONFIG=':4096:8',PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True',CUDA_DEVICE_ORDER='PCI_BUS_ID')
sys.path.insert(1,str(A/'shared/code/derived'))
for s in ('08','07'):
    v=OLD[s];base=H/v['base'];code=base.with_name(base.name+'_code');arm=base/'formal';d=arm/'ledger'
    D[v['package']]=write(code/'FILES',b'synthetic listing '+s.encode()+b'\n');D[v['grant']]=j(code/'grant.json',dict(synthetic=s))
    write(code/'EXIT',b'1\n');write(base/'EXIT',b'1\n');j(base/'HOLD',dict(phase='certificate_admission',error='ValueError',ns=int(s)))
    D[v['start']]=start=j(arm/'START',dict(grant=D[v['grant']],role='formal',seed=s))
    os.environ['PYTHONHASHSEED']='202610'+s;os.chdir(A if s=='07' else B)
    main=h.MAIN[s][1];run,head=[json.loads((main/n).read_bytes()) for n in h.NAMES[:2]]
    for n in ('womd_throughput_gpu0','production_s07','production_s08'):sys.modules.pop(n,None)
    b_,adapter,codes,gpu=h.construct(s,run,head)
    ref=dict(head,packing='formal',batch_size=128)
    write(d/'HEADER.json',enc(dict(ref,ledger='order comparison')));write(d/'RUN_IDENTITY.json',enc(dict(model=head['model'],started_utc=b_.utc())))
    rows=[]
    for item in items:
        meta,arrays,digest,_=b_.load_window(inputs,item);out,side=o.order_window(adapter,meta,arrays,128)
        side.update(input_sha256=digest,seed=b_.SEED,packing='formal',checkpoint_sha256=head['model']['checkpoint_sha256'])
        buf=io.BytesIO();np.savez(buf,side_json=np.frombuffer(b_.canonical_json(side).encode(),dtype=np.uint8),**out)
        rel='w/'+b_.shard_key(meta['window_id'])+'.npz';rows.append(enc(dict(window_id=meta['window_id'],file=rel,sha256=write(d/rel,buf.getvalue()),n_actions=side['n_actions'])))
    write(d/'LEDGER.jsonl',b''.join(rows));write(d/'READBACK.json',enc(b_.entry.readback(d)))
    write(root/f'ref{s}.json',enc(ref))
    w=V.verify(inputs,d,s,root/f'ref{s}.json',first/'FORMAL_SHARD_FIELDS.json')
    stages=[]
    for x in ('produce','verify'):
        e=dict(pid=1,phase=x,rc=0,start=1,end=2);j(arm/(x+'.exit'),e);stages.append(e)
    closed=dict(role='formal',start=start,stages=stages,verification=sha((d/'ORDER_VERIFIED.json').read_bytes()),manifest=w['sha256sums_sha256'],totals=w['totals'],pins=w['digests'],host='1'*64,tail={},release=False)
    if s=='07':
        key=str(root/'usr/lib/x86_64-linux-gnu/libnss_sss.so.2')
        closed['nss']=j(arm/'NSS',dict(path_sha=sha(key.encode()),original='8c882fc66c0b3ac61992b4415c00e72e0208ba28524ba9e89506cf809a186a19',current=sha(b'synthetic nss library\n'),category='mapped_validated',changed=True))
    D[v['closed']]=j(arm/'CLOSED',closed)
os.chdir(root)
res={}
for s in ('08','07'):out,res[s]=package(s,'ocert'+s)
write(root/'bin/python3',f'#!/bin/bash\nif [ "$2" = -c ];then shift;exec "{posix(PY)}" -IB "$@";fi\nexec "{posix(root)}/vt/thsxw_mtr_womd07_139_20261210/runtime/bin/python" "$@"\n'.encode(),False)
(root/'subst3.json').write_text(json.dumps(z))
print(json.dumps(dict(root=root.name,packages=res)))
