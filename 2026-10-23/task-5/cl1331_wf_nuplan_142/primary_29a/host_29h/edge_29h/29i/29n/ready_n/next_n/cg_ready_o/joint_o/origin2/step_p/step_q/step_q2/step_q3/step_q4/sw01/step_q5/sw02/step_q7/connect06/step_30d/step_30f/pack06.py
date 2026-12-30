"""PC only. Make one unused request, never submit it. No executing installation."""
import ast
import hashlib
import json
from pathlib import Path
import sys
import types
import zlib

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if p.name == 'task-5')
SSH = T5/'cl131_post_seed2_tools/phase_b/ssh_log.py'
ORIGINAL = T5/'cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/install_only_q2.sh'
NAMES = ['pack06.py','put06.py','PLAN_F.tsv']
EXPECTED = ["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/release06.py","cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/mount06.py","cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/p09_load06.py","cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/program_q7.py","cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/link_q5.py","cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/routes_q3.py","cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/CATALOG_Q7.json","wayformer_posttraining_ports/policy31/cl1206_7b/pdiff_cuda_20261219/setB/cl449/realbind.py","wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review/REVIEW.tsv"]
ROWS = [["release06.py",4844,"7353cb447668d348270b340a0d7150d0fb1ecbf5c0265cef6d8da2c056453e32"],["mount06.py",1764,"26578f752db82c652fe10a24623586ce7d8303ac2c795e693119a2f796e96656"],["p09_load06.py",5312,"5fc838af2109bf27bfa0d5ecfbff74494dbe446ae0f3f33015fcd3b2ddb25a80"],["program_q7.py",16574,"4bcb21fae0382c2a85c4a49a2d05b6353f439628ee5ac495b9f6e74548dfc068"],["link_q5.py",5703,"4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a"],["routes_q3.py",7550,"de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec"],["CATALOG_Q7.json",4341,"ac1a31ad2e2ad63123b45f4d88a14ff19342ce468fd3915b2ac2dfb081bece55"],["realbind.py",10021,"4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48"],["REVIEW.tsv",1170,"3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0"]]


def check(label,x,y):
    print(label,'observed',x,'expected',y,flush=True)
    if x!=y:
        raise ValueError(label)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def body(path,pin):
    raw = path.read_bytes()
    check(path.name,sha(raw),pin)
    return raw


def constants(raw):
    return {n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(raw).body
            if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)
            and n.targets[0].id in ('BOOT','INDEX','DELTA','TARGET','ROWS','INDEX_BYTES','EXE')}


def verify_payload(raw, table):
    data = zlib.decompress(bytes.fromhex(raw))
    pos=0
    for leaf,length,digest in table:
        if sha(data[pos:pos+length])!=digest:
            return False
        pos+=length
    return pos==len(data)


def main():
    check('pre count',len(sys.argv),4)
    before=[body(HERE/n,p) for n,p in zip(NAMES,sys.argv[1:])]
    setup=before[1]
    info=constants(setup)
    check('index',info['INDEX'],'47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542')
    check('base code',info['BOOT'],'490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7')
    check('directory',info['TARGET'],'host06_30f')
    check('installed index bytes',info['INDEX_BYTES'],1901)
    check('table',info['ROWS']==ROWS,True)
    check('PC delta identity',info['DELTA'],'1f4d09bb613dd71af6647f69a0a7c2d802ef7f98d272661ad8fecf1e843886fa')
    d=json.loads(body(HERE.parent/'DELTA06.json',info['DELTA']))
    supplied=[d['host']['entry'],*d['host']['software'].values()]
    check('exact paths',[r['t5'] for r in supplied]==EXPECTED,True)
    chunks=[body(T5/r['t5'],r['sha256']) for r in supplied]
    table=[[Path(name).name,len(x),sha(x)] for name,x in zip(EXPECTED,chunks)]
    check('host only',table==ROWS,True)
    check('file names',len({r[0] for r in table}),9)
    data=b''.join(chunks)
    check('source bytes',len(data),57279)
    packed=zlib.compress(data,9).hex()
    check('exact reconstruction',verify_payload(packed,table),True)
    wrong=zlib.compress(data[:-1]+bytes([data[-1]^1]),9).hex()
    check('one changed byte',verify_payload(wrong,table),False)
    check('wrong target','software'==info['TARGET'],False)
    prior=body(ORIGINAL,'4fed8012d7a9539705d4df8e7f13b22a35b2506f299b9bd2954b06991ea86565')
    header=b'\n'.join(prior.split(b'\n')[:4])+b'\n'
    check('original exec',header.splitlines()[-1],("exec "+info['EXE']+" -IBS -X utf8 - <<'CG_SOFTWARE_Q2'").encode())
    check('device query',header.splitlines()[2],b'nvidia-smi --query-gpu=index --format=csv,noheader,nounits >/dev/null')
    suffix=b"\nsys.stdout.buffer.write(install('"+packed.encode()+b"'))\n"
    request=header+setup+suffix+b'CG_SOFTWARE_Q2\n'
    check('LF ASCII',request.isascii() and b'\r' not in request,True)
    check('one boundary',request.splitlines().count(b'CG_SOFTWARE_Q2'),1)
    compile(setup+suffix,'host06.sh','exec',dont_inherit=True)
    original=body(SSH,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    # Evaluate only the existing two pattern definitions, never import the wrapper.
    import re
    defs=[v for v in ast.parse(original).body if isinstance(v,ast.Assign)
          and getattr(v.targets[0],'id',None) in ('DENY','RM')]
    check('guard declarations',len(defs),2)
    for v in defs:
        pat=re.compile(ast.literal_eval(v.value.args[0]))
        check(v.targets[0].id+' original expression',pat.search(request.decode('ascii')) is None,True)
    check('source unchanged',[sha((HERE/n).read_bytes()) for n in NAMES],sys.argv[1:])
    entries=sha((json.dumps(table,separators=(',',':'))+'\n').encode())
    print('entries',entries)
    print('blocks@4096 including directory',1+sum((len(x)+4095)//4096 for x in chunks))
    print('request length',len(request),'sha256',sha(request))
    with (HERE/'host06.sh').open('xb') as out:
        check('exclusive write',out.write(request),len(request))
    check('stored request',sha((HERE/'host06.sh').read_bytes()),sha(request))
    print('PASS PC assembly only')


if __name__=='__main__':
    main()
