"""Serialize the exact cited runtime as its own evidence. No execution of the P06 workflow."""
from pathlib import Path
import json,sys,hashlib,types
D=Path(__file__).resolve().parent
FILES={
  "1182": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_06_G.json",
    "77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"
  ],
  "1200": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/SPEC_06_G.in",
    "9a95eafd51d98b9dd156e01fad515bfc6f1a871835149fad3fdcec9351400b24"
  ],
  "1234": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/apply06_h.txt",
    "9825b9045cdf74dc900e5c22d9337e15025a868a5024024786e121aec3073d1d"
  ],
  "1235": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_06_H.json",
    "69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb"
  ],
  "1240": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_FIRST_06H.md",
    "242194cf945d2c8b524ce45057d7a0adb6f3a4f0b1b3159c175128dddeea4d83"
  ],
  "1241": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_FIRST_06H.txt",
    "a8e636ecf05ab54b37751dbdf63bd310da8b9d715e7390b4ea8b9875a84bf997"
  ],
  "1242": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/handoff_06h.txt",
    "e97d95099c565f44e4ea409f84eecc14c7be4533547a5c32bcbed219d02969f3"
  ],
  "1243": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/diagnose_doc06h.py",
    "f50e5c780597d569ee3b71fac2bdd47dfc494ff34ce72c68d2e3884109d0121a"
  ],
  "1244": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/diagnose_doc06h.txt",
    "2879f14013f39b5e57650617a9d2f7b5b4e52a26d560bd97617b42b00b20c2c6"
  ],
  "1245": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/why_binding_06h.txt",
    "d9eea613024e1a4b1f295687d5192b14d1938e928948cac1b4ae2625aedb7644"
  ],
  "8605": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/SOURCE_06_G.json",
    "e2c9146cfa14e9a525d88d05afad6a0918913aaf4c2f3194194859e3cb7fc7c8"
  ],
  "8631": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker06_g.py",
    "4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef"
  ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(k,g,w):
    print(k,'observed=',g,'expected=',w,flush=True)
    if g!=w:raise SystemExit(1)
def lines(b):return b.decode('utf-16' if b.startswith(b'\xff\xfe') else 'utf-8-sig').splitlines()
ck('tool',sha(Path(__file__).read_bytes()),sys.argv[1])
B={}
for k,(f,pin) in FILES.items():
    B[int(k)]=Path(f).read_bytes()
    ck('C'+k,sha(B[int(k)]),pin)
expected=json.loads(B[8605])['runtime_sha256']
ck('first refusal retained',lines(B[1241])[-1],'RESULT: REFUSE')
ck('cited value',lines(B[1240])[12].count(expected),1)
ck('original comparison',lines(B[1234])[44],'C2 approved runtime observed= '+expected+' expected= '+expected)
ck('application',json.loads(B[1235])['runtime_sha256'],expected)
w=types.ModuleType('worker06_g')
exec(compile(B[8631],'worker06_g.py','exec',dont_inherit=True),vars(w))
raw=w.enc(json.loads(B[1182])['runtime'])
ck('deployed candidate field',sha(raw),expected)
ck('pending spec same bytes',raw==w.enc(json.loads(B[1200])['expected_runtime']),True)
dest=D/'RUNTIME_06H.json'
ck('new reference',dest.exists(),False)
with dest.open('xb') as f:f.write(raw)
ck('reference bytes',dest.read_bytes()==raw,True)
ck('reference SHA',sha(dest.read_bytes()),expected)
ck('tool',sha(Path(__file__).read_bytes()),sys.argv[1])
