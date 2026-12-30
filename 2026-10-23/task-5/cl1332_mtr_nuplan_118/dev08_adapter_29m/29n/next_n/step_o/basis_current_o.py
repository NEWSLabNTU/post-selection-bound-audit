"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C8400": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "C8401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
  "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
 ],
 "C8470": [
  "cl_mainline_coord_resume_20261226/takeover/P12_PREP_ENGINEERING_REPAIR_29O.md",
  "59cbb7ea4c65c32dbeb72277a67927c1eab0f8d1196f8322c00c008ff3438665"
 ],
 "C8471": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_PREP_ENGINEERING_REPAIR_29O.txt",
  "35985075954287258c30e75e9d3aafb0d2feb3d8dd510ab2ec0f79d59130a6e0"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C4063": [
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "C5046": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ],
 "C4416": [
  "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
  "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
 ],
 "C7686": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.worker.in",
  "ce11cf87c0985ef77e439088229acdad4399fd583d358c15cfe54115d2de1675"
 ],
 "C5827": [
  "cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2"
 ],
 "C5833": [
  "cl_mainline_mtr_nuplan_dev_20261226/GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md",
  "c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8"
 ],
 "C8462": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "C8463": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
  "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
 ],
 "C8464": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/registered_scores.py",
  "74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9"
 ],
 "C5597": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md",
  "ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c"
 ],
 "C5832": [
  "cl_mainline_coord_resume_20261226/takeover/records/bind131_29n.txt",
  "6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"
 ],
 "C5878": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md",
  "74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"
 ],
 "C5934": [
  "cl_mainline_coord_resume_20261226/takeover/p06_later_29n/envpath/HANDOFF_P06_ENVPATH_29N.md",
  "bbc0111f9cd1f70fddc39396815ae9e37851908bc764ecc55b6e269e84904fcf"
 ],
 "C6411": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/bind29k.py",
  "2df5f3238662ef0346817e91a0c9e31c581e05e7a1a246fb9f493a5519037066"
 ],
 "C6409": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh",
  "e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7"
 ],
 "C6804": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md",
  "3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384"
 ],
 "C8280": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/soft06_live.py",
  "56b56079e11748040c89c71db5cc1a1ddd05ff513d6b0dac113b51f89203c352"
 ],
 "C8281": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/soft06_pc.py",
  "74b6060e0db8847025eed0033d94c36419dec6ad479cdc3ddc15213eb881650e"
 ],
 "C6328": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md",
  "ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/basis_current_o.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    import ast
    pair('C8400','C8401')
    pair('C8470','C8471')
    data={k:raw(k) for k in pins}
    for k in ('C8462','C8463','C8464'):
        tree=ast.parse(data[k])
        log('SOURCE',k)
        for x in tree.body:
            kind=type(x).__name__
            if kind in ('Import','ImportFrom'):
                log(x.lineno,kind,ast.unparse(x))
            elif kind=='FunctionDef':
                log(x.lineno,kind,x.name,x.end_lineno)
            elif kind=='If':
                log(x.lineno,kind,ast.unparse(x.test),x.end_lineno)
            else:log(x.lineno,kind,x.end_lineno)
        for x in ast.walk(tree):
            if isinstance(x,ast.Call) and isinstance(x.func,(ast.Name,ast.Attribute)):
                name=ast.unparse(x.func)
                if x.lineno<60 or name in ('open','main','parse_args','run','run_entry','gate.run_gate') or name.endswith(('.parse_args','.read_bytes')):
                    log('CALL',x.lineno,name)
    old=json.loads(data['C3206'])
    worker=old['worker_template'].splitlines()
    eq('worker.step',old['step'],'01_s06_f3')
    for i,row in enumerate(worker,1):
        if 'start_probe.py' in row or 'scoring_entries.py' in row or 'attempt/START' in row:
            log('WORKER',i,row)
    for i,row in enumerate(data['C4416'].decode().splitlines(),1):
        if any(t in row.lower() for t in ('h5py','numpy_version','python_version','3.10.','__version__')):log('prior',i,row[:120])
    for k in ('C8462','C8463','C8464'):
        name=Path(pins[k][0]).stem
        eq('inner '+name,sha(data[k]),json.loads(data['C4063'])['inner'][name]['sha256'])
    me()
    log('RESULT: PASS')
