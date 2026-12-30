"""Static source location only. No imports of the inspected software."""
import ast
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path.cwd()
EXTRA = [
  [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/writer29i.py",
    "a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e"
  ],
  [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/runtime/producer29i.py",
    "ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4"
  ],
  [
    "cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/ref22/pairs241.py",
    "52212af5484f08a172b1dd1340ee6c4beb495a17620840484246d6efa23db776"
  ],
  [
    "cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/ref22/bridge.py",
    "40df866436a1682f5b36f7a13b8c41da5ed4e1e5a641a460c94289bc2af2538d"
  ],
  [
    "cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/ref22/actions.py",
    "84136294ab095864d96de0a991f2441b88b3b287e4b2051a6e1ef894cafecad2"
  ],
  [
    "cl471_wayformer_training/cl787_stage_a/wfledger/ledger.py",
    "8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a"
  ],
  [
    "cl1302_keyan10_preparation/wf142/r3/code/control04.py",
    "a0634055767746c77481681c0c78d0423182408c922e30b84eeb92f49b32de00"
  ],
  [
    "cl471_wayformer_training/cl787_stage_a/wfledger/adapter.py",
    "21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a"
  ],
  [
    "wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/a13_22/chain.py",
    "1293da6c0de0fe58c0d2ca83460c7365ab99a0b23d39341dd027d7d44c82889f"
  ],
  [
    "cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/ref22/synthetic_r3.py",
    "f037bf1f90193a43c253f1778ec7050f76084543b32a3f511422e85b35019c22"
  ],
  [
    "cl1330_keyan10/wf/approval22/supplement_pc01/roundtrip_r3.py",
    "08a2719f05dd2ac7867adcd3517a78f3878faff71e1bec94c32ceb656f46d848"
  ],
  [
    "wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22/integration.py",
    "9cbc8c0b3317ff2ac05420e600ed7383618afd2a6b498b582482c7d176c05311"
  ],
  [
    "cl471_wayformer_training/cl787_stage_a/wfledger/history.py",
    "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
  ]
]
HOOKS = {'push','emit','stream','accept','read_predictions','stage_pair','finish_staging',
         'take','position','install','release','acquire','valid','consume','npz_read',
         'write_ledger','apply_private','_deliver','_inputs','populate','raw','check_predictions'}
WANT = {'key','predictions_by_seed','mask30','target_xy','mask_accepted','reason'}

def get(name, reference):
    path = ROOT / name
    if not path.resolve().is_relative_to(ROOT.resolve()):
        raise ValueError('outside T5')
    buf = path.read_bytes()
    actual = sha256(buf).hexdigest()
    print('SOURCE', name, 'observed', actual, 'expected', reference, flush=True)
    if actual != reference:
        raise ValueError('source')
    return buf

def scan(src, name):
    tree = ast.parse(src, filename=name)
    loc = []
    for n in ast.walk(tree):
        if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)):
            args = [a.arg for a in n.args.posonlyargs+n.args.args+n.args.kwonlyargs]
            if n.name in HOOKS or len(WANT.intersection(args)) >= 3:
                loc.append((n.lineno,'define',n.name,','.join(args)))
        if isinstance(n,ast.Call):
            fn = n.func
            callee = getattr(fn,'id',getattr(fn,'attr',None))
            if callee in HOOKS or len(WANT.intersection(a.arg for a in n.keywords))>=3:
                loc.append((n.lineno,'call',ast.unparse(fn),ast.unparse(n)[:210]))
        if isinstance(n,ast.Name) and n.id == 'emit' and isinstance(n.ctx,ast.Load):
            loc.append((n.lineno,'emit reference','emit',''))
    for line,typ,fn,detail in sorted(loc):
        print('AT',name,line,typ,fn,detail)

def main():
    plan = json.loads(get('cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/DEPLOY29I.json', '34d4aad6b6757ea15d1e44764febdcdd1092ad0c0e9c00bbf91454aef9df59d7'))
    modules = [(row['source'], row['sha256']) for row in plan['modules']]
    print('source entries observed',len(modules),len(EXTRA),'expected',48,13)
    if (len(modules),len(EXTRA)) != (48,13):
        raise ValueError('set')
    for name, pin in modules+EXTRA:
        if not name.endswith('.py'):
            raise ValueError('non-source')
        scan(get(name,pin),name)
    print('END STATIC SOURCE LOCATIONS. Names and direct calls only. No lookup of injected code.')

if __name__ == '__main__':
    import contextlib
    with (HERE/'records'/'locations_29j.txt').open('x',encoding='utf-8',newline='\n') as log:
        with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
            try:
                main()
            except BaseException:
                import traceback
                traceback.print_exc()
                raise
