from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "13": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "5525": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "6255": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/HANDOFF_NEXT_08.md",
  "43c9d9f9682f332546b794ed279d738a8264b1bfea793a53625b0e30186a93c4"
 ],
 "6256": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/CLAIMS_HANDOFF_NEXT_08.txt",
  "64192ac485dac40823f18884a5fa4d73e9ddb192f73922f6d6bbc76b393c7f32"
 ],
 "6427": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/HANDOFF_ASSEMBLE_O.md",
  "dbc51d172488886017af2d0b8a434dccb3b7ee8ab49c327a4d5538d757730154"
 ],
 "6428": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/CLAIMS_HANDOFF_ASSEMBLE_O.txt",
  "b814533e1f2bba999643232ff148a340a69595da48a9e755f0f894d8dfc26097"
 ],
 "6433": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/SOFTWARE_08.json",
  "2a0d39219edf823ba9c6d0042a84881b1ada759f38c05568b1943aa53472a7d4"
 ],
 "6434": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/records/prove_o.txt",
  "e47cc33631c9c8dd41482cedae0fb014a555fe9f8651a1dda374bc6100134793"
 ],
 "6435": [
  "cl_mainline_coord_resume_20261226\\takeover\\PACKAGE_CONTACT_29O.md",
  "e04f6b1433b7f389ad0faa68da4f82dd35df73df2b3aa5e1727c6241206b2fca"
 ],
 "6436": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PACKAGE_CONTACT_29O.txt",
  "64873655d1660c6ce48b3c0d0960f6c6af0e5f07761dcec4b9b764949e3f5e88"
 ],
 "6446": [
  "cl_mainline_coord_resume_20261226\\takeover\\check_stage_o_next.py",
  "ef4f03d3122f517bb35e7655c013c6a1cb84025f2be131f4422da65f85112309"
 ],
 "6447": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/check_stage_o_next.txt",
  "4e0ef368655657a9ff16b9e5129464042d6b679589ae70b55f593817f2bcb6b2"
 ],
 "6513": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/HANDOFF_P06_CURRENT_O.md",
  "1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897"
 ],
 "6514": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/CLAIMS_HANDOFF_P06_CURRENT_O.txt",
  "75d3eddd7d0faced731c1554070e871651f74c90123bd023e45a043a655585f3"
 ],
 "6515": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py",
  "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
 ],
 "6516": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/accept_current_o.txt",
  "ced43b9c950a7f334c70b45a1c34d8feabdca4b9d8aa9d291c13a6adf388a4df"
 ],
 "6517": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/INSTALL_08_241.sh",
  "a104f28a4324fc4a08f1e4bd2a19da0ce196353e4d8178f21d0393be4d6d49eb"
 ],
 "6518": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/INSTALL_CONTRACT_08.json",
  "6728e5f07c7a7708743b32359f22b4ba7d883af83e31835d3aa50dc0495a946c"
 ],
 "6520": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/software_241.py",
  "e216f6a2bc6a0bb8f1f8c0b3df062ba4f2e593fea5ab753fbfc10a54169f14f5"
 ],
 "6521": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/records/check_contact.txt",
  "8d665a777ce08f852db2aead6b734a76a8de7dc4e823be42bdc5a1a2cedc3136"
 ],
 "6522": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/PLAN_CONTACT_08.md",
  "f611f38ac9859d809c73e92f3d114f92999ecc561835f77778018b0550f52d0a"
 ],
 "6523": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/CLAIMS_PLAN_CONTACT_08.txt",
  "fe4e05bfe1e00c083e0eab09212f8cbb624533a3250545b6edf2fed344ea6f60"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [6255,6427,6435,6513,6522]:pair(j)
import shlex,base64,zipfile,io
check('P06 import',('total observed 55 expected 55' in v[6516],v[6516].strip().endswith('RESULT: PASS')),(True,True))
s=json.loads(v[6518])
check('pc composed',v[6521].strip().endswith('INSTALL CONTACT PC PASS'),True)
check('no permits',all(s[k] is None for k in ('active_binding','authorization','current_signature','dispatch','production','site_check','wrapper_program','wrapper_ticket')),True)
check('no admin',s['administrative_template']['sources'],[])
wire_bytes_08=Path(pins['6517'][0]).read_bytes()
check('ticket',(len(wire_bytes_08),sha(wire_bytes_08),sha(wire_bytes_08)==s['wire_sha256']),(119190,'a104f28a4324fc4a08f1e4bd2a19da0ce196353e4d8178f21d0393be4d6d49eb',True))
check('stdin ascii',wire_bytes_08.isascii() and b'\r' not in wire_bytes_08,True)
body=wire_bytes_08.decode()
check('startup',body.splitlines()[:5],['nvidia-smi --help >/dev/null || exit 70','set -eu','umask 077','ulimit -c 0',"export CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1"])
args=shlex.split(body.split('\n',5)[5])
check('printf',args[:3],['builtin','printf','%s\\n'])
check('isolate',args[4:],['|','/usr/bin/python3','-IBS','-'])
py=args[3]+'\n'
check('source prefix',py.startswith(v[6520]),True)
t=ast.parse(py).body[-1]
check('exit',isinstance(t,ast.Raise) and t.exc.func.id=='SystemExit' and t.exc.args[0].func.id=='main',True)
blob=base64.b64decode(ast.literal_eval(t.exc.args[0].args[0]),validate=True)
archive=Path(pins['6433'][0]).parent/'DEV08_SOFTWARE_PC.zip'
check('original',blob==archive.read_bytes(),True)
check('same bundle',sha(blob),s['archive_sha256'])
check('manifest pin',pins['6433'][1],s['manifest'])
d=json.loads(v[6433])
with zipfile.ZipFile(io.BytesIO(blob)) as z:
    check('count',len(z.namelist()),16)
    check('role',sorted(z.namelist()),sorted(d['members']))
    actual={n:sha(z.read(n)) for n in z.namelist()}
    check('all',all(actual[n]==d['members'][n]['sha256'] for n in actual),True)
tree=sha(json.dumps(actual,sort_keys=True,separators=(',',':')).encode())
check('tree',tree,s['tree_sha256'])
check('expected','SOFTWARE08 VERIFIED 16 '+sha(blob)+' '+tree+'\n',s['only_stdout'])
check('hostpath',s['destination'],'/home/thsxw/cl829_mtr_scoring/dev08_29o_software_01')
patterns={x.targets[0].id:x.value.args[0].value for x in ast.parse(v[3895]).body if isinstance(x,ast.Assign) and isinstance(x.value,ast.Call) and x.targets[0].id in ['DENY','RM']}
check('guards',sorted(patterns),['DENY','RM'])
check('command',all(not re.search(q,body) for q in patterns.values()),True)
check('unchanged',sha(Path(pins['6517'][0]).read_bytes()),s['wire_sha256'])
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
