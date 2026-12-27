"""Test only. Both new order numbers through the real sender text on one small host. run_ocert.py ROOT"""
import sys,json,os,time,importlib.util,threading
root=sys.argv[1]
from common import *
root=Path(root).resolve();sys.argv=['x',str(root)]
import run08b as K
H=root/'h';SUPPLEMENT=H/'MT139-CL1311-08-a01.CL1330_08B/SUPPLEMENT'
RULING=b'synthetic ruling for the new numbers\n'
def module(s,name):
    p=root/f'pc/ocert{s}'
    for n in ('wire','install'):sys.modules.pop(n,None)
    sys.path[:]=[x for x in sys.path if 'pc\\ocert' not in x and 'pc/ocert' not in x]
    spec=importlib.util.spec_from_file_location(name+s,p/(name+'.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def grant(s,**change):
    old=H/('MT_CL1330_ORDER_HIGH_S'+s+'_'+s)
    g=dict(attempt='ORDERCERT139_'+s,seed=s,verdict='PASS',package=sha((root/f'pc/ocert{s}/FILES').read_bytes()),from_ns=1797784341835774059,until_ns=1798473540000000000,k6_active=False,
        other_ram_bytes=0,other_gpu_mib=0,ruling=sha(RULING),old_hold=sha((old/'HOLD').read_bytes()))
    if s=='08':
        sup=SUPPLEMENT.read_bytes();g.update(supplement=sha(sup),authority=json.loads(sup)['authority'],delegated='99b858a540cd844dd75b61ed31eb9501efb3dea8036fb4dbfef15e3db3746562')
    else:g['s08_expected']=SUPPLEMENT.exists()
    g.update(change);return {k:v for k,v in g.items() if v is not None}
def issue(s,g):
    raw=enc(g);m=module(s,'wire');return K.shell(m.packet(g['package'],raw,sha(raw),RULING))
def collect(s,g):
    src=(root/f'pc/ocert{s}/collect.py').read_bytes()
    return K.shell(f"set -eu\ndate -Is\n/usr/bin/python3 -IBS - {s} {g['package']} {sha(enc(g))} <<'END'\n".encode().replace(b'/usr/bin/python3',posix(root).encode()+b'/bin/python3')+src+b"\nEND\ndate -Is\n")
if __name__=='__main__':
    t=time.time();P=H/'MT139-CL1311-08-a01'
    olds=[H/x for x in ('MT_CL1330_ORDER_HIGH_S08_08','MT_CL1330_ORDER_HIGH_S07_07','MT_CL1330_ORDER_HIGH_07','MT139-CL1311-08-a01','MT139-CL1311-08-a01.CL1330_08B')]
    before={str(p):K.tree(p) for p in olds}
    for s in ('08','07'):
        g=grant(s);rc,out,err=issue(s,g);K.show('issue '+s,rc=rc,tail=out.splitlines()[-2:],err=err[-500:])
        base=H/('MT_CL1330_ORDER_CERT_'+s);code=base.with_name(base.name+'_code')
        K.show('ended '+s,code_exit=(code/'EXIT').read_text().strip() if (code/'EXIT').exists() else None,exit=(base/'EXIT').read_text().strip() if (base/'EXIT').exists() else None,
            hold=(base/'HOLD').read_text().strip() if (base/'HOLD').exists() else None,controller=(code/'controller.log').read_text()[-400:] if (code/'controller.log').exists() else None,
            files=sorted(p.name for p in base.iterdir()) if base.exists() else None)
        a=base/'certificate'
        for n in ('produce.log','verify.log'):
            if (a/n).exists():K.show(n,tail=(a/n).read_text()[-700:])
        rc,out,err=collect(s,g);K.show('collect '+s,rc=rc,lines=[l[:110] for l in out.splitlines()],err=err[-300:])
        if (a/'ledger/RUN_IDENTITY.json').exists() and (base/'CLOSED').exists():
            r=json.loads((a/'ledger/RUN_IDENTITY.json').read_bytes());old=H/('MT_CL1330_ORDER_HIGH_S'+s+'_'+s)/'formal'
            zc=json.loads((base/'CLOSED').read_bytes())
            K.show('twin '+s,names_old_formal=r['certificate_of']['order_verified_sha256']==sha((old/'ledger/ORDER_VERIFIED.json').read_bytes()),
                closed_names_old_formal=zc['formal_closed']==sha((old/'CLOSED').read_bytes()),totals=zc['arms']['certificate']['totals'],c_phase=json.loads((a/'START').read_bytes())['proof']['c_phase'])
    K.show('old folders unchanged',**{Path(p).name:K.tree(Path(p))==v for p,v in before.items()},seconds=round(time.time()-t,1))
