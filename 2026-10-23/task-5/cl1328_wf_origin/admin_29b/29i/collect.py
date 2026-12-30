"""Use the original administrator and original review functions on our one new receipt only."""
from pathlib import Path
from hashlib import sha256
import sys, json
D=Path(__file__).resolve().parent
T=D.parents[2]
def load(k):
    p,h=REF[k]
    raw=(T/p).read_bytes()
    if sha256(raw).hexdigest()!=h:raise ValueError()
    return raw
REF={i:(p,h) for i,p,h in [[64,"cl1328_wf_origin/admin_29b/parent29c.sh","7ab88b694fe5e291a1702e4784b946b19b377b908b8c1859b4e1b29ed32c0f96"],[65,"cl1328_wf_origin/admin_29b/review29c.py","df0670e9a1d3f47cedfad9fc42e26f33fcfb4e6918c10eec5d856eab99927ec8"],[66,"cl1328_wf_origin/evidence_link_pc_1228/once28/pc_receipt.py","0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728"]]}
def module(k):
    ns={'__name__':'_review'}
    exec(compile(load(k),str(k),'exec'),ns)
    return ns
def inspect(rc):
    request=load(64)
    review=module(65)
    inspect_once=module(66)['inspect_once']
    root=T/'cl131_post_seed2_tools/phase_b/ssh_log/12770_10.4.42.241'
    observed=(root/'request.txt').read_bytes()
    if observed!=request.decode().replace('\r\n','\n').replace('\n','\r\n').encode():
        raise ValueError()
    m,so,se=((root/name).read_bytes() for name in ('meta.json','stdout.txt','stderr.txt'))
    v=review['on_authorized_receipt'](inspect_once,12770,rc,request,m,so,se)
    meta=json.loads(m)
    if meta.get('n')!=12770:raise ValueError()
    real=meta.get('rc')
    if type(real) is not int and real!='timeout':real='unknown'
    print('ssh_rc',real,'empty_stderr',not se,file=o,flush=True)
    return v
with (D/'records/terminal.txt').open('x',encoding='utf8',newline='\n') as o:
    result='HOLD'
    try:
        rc=int(sys.argv[1])
        print('wrapper_rc',rc,file=o,flush=True)
        result=inspect(rc)
    except Exception:
        result='HOLD'
    print('status',result,file=o)
    print('downstream_release false',file=o)
    print('slot closed',file=o)
    print('A21',result)
    if result not in ('CODE_REFERENCE_MATCH','NOT_FOUND'):sys.exit(2)
