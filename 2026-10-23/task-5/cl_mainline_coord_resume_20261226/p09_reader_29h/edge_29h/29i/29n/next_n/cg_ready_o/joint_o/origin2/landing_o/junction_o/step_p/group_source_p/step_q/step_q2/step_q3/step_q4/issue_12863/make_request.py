"""Offline finalizer. No network. Uses the authorized original software receipt only."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import zlib

HERE=Path(__file__).resolve().parent
T5=HERE.parents[17]
FILES={
    "host_q2.py": ("cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py", '490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7'),
    "routes_q3.py": ("cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/routes_q3.py", 'de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec'),
    "MANIFEST_Q2.json": ("cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/MANIFEST_Q2.json", '47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542'),
    "MODULES_Q2.sha256": ("cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/MODULES_Q2.sha256", '09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f'),
    "local29p.py": ("cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/local29p.py", 'c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6'),
    "bounded_q.py": ("cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/bounded_q.py", '12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3'),
    "linux_q.py": ("cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/linux_q.py", '462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa'),
    "live_q2.py": ("cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/live_q2.py", 'b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632'),
    "install_independent_q4.py": ("cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/install_independent_q4.py", '8a8df1ed116e162fd35918a660d960abf42862f5c846c6b024a6fbd81e0bb673'),
}
APPROVED_CANDIDATE=('/home/thsxw/wf_cg_dev_29o_a01/software',
                    '/home/thsxw/wf_cg_dev_29o_a01/oversight')
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
SHA=lambda b:hashlib.sha256(b).hexdigest()


def need(ok):
    if not ok:
        raise ValueError('software request mismatch')


def get_inputs():
    data={}
    for name,(path,pin) in FILES.items():
        raw=(T5/path).read_bytes()
        need(SHA(raw)==pin)
        data[name]=base64.b64encode(raw).decode('ascii')
    return data


def original(raw):
    obj=json.loads(raw)
    need(type(obj) is dict and obj['root']==[2065,36447877] and
         obj['code']==[2065,36447878] and obj['uid']==1000090 and
         obj['host']=='newslab-server-241' and obj['status']=='SOFTWARE_ONLY'
         and obj['count']==21 and obj['packages']==166 and obj['logical_bytes']==170393
         and obj['manifest']==FILES['MANIFEST_Q2.json'][1] and
         obj['python']=='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
         and obj['version']=='f3d75376f3eb55cfaee80d548d3a992b0a3df2dc5361921de12a2aeccda127ab'
         and obj['catalog']=='e99446330f47c535aa8ac0d53f272c37d117d9d5e8b10150bac6cb1b343732f5'
         and len(obj)==12)
    need(raw==(json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode('ascii'))


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--receipt',type=Path,required=True)
    p.add_argument('--sha256',required=True)
    p.add_argument('--released-root',required=True)
    args=p.parse_args()
    need(args.released_root==APPROVED_CANDIDATE[1])
    raw=args.receipt.read_bytes()
    need(SHA(raw)==args.sha256)
    original(raw)
    data=get_inputs()
    payload=base64.b64encode(zlib.compress(json.dumps(data,sort_keys=True).encode('ascii'),9)).decode('ascii')
    head=('#!/bin/bash\nset -eu\nnvidia-smi --query-gpu=index --format=csv,noheader,nounits >/dev/null\n'
          +'exec '+PY+" -IBS -X utf8 - <<'CL812_SOFTWARE_ONLY'\n"
          +'PACK='+repr(payload)+'\nPINS='+repr({n:p for n,(_,p) in FILES.items()})
          +'\nRECEIPT='+repr(raw)+'\nEXPECTED='+repr(args.sha256)
          +'\nAPPROVED='+repr(APPROVED_CANDIDATE)+'\n')
    code=(HERE/'remote_body.py').read_bytes()
    need(SHA(code)==BODY_PIN)
    payload=head.encode('ascii')+code+b'\nCL812_SOFTWARE_ONLY\n'
    output=HERE/'install_oversight_once.sh'
    with output.open('xb') as stream:
        need(stream.write(payload)==len(payload))
    need(output.read_bytes()==payload)
    print(output.name,len(payload),SHA(payload))


BODY_PIN='8f1de47f679da16d8aaea2d1d7f9739d63ae7eaea86684747ecea9cf7d00c99c'
if __name__=='__main__':
    main()
