from pathlib import Path
import hashlib, re, sys
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def ck(key,obs,want):
    print(key,'observed=',obs,'expected=',want,flush=True)
    if obs != want:
        raise SystemExit(1)
def pin(i):
    name,want=P[str(i)]
    file=T/name
    ck(f'C{i} file {name}',file.is_file(),True)
    raw=file.read_bytes()
    ck(f'C{i} hash',sha(raw),want)
    return raw
def self_pin():
    ck('script',sha(Path(__file__).read_bytes()),sys.argv[1])
def ticket(doc,receipt):
    proof=pin(receipt).decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    raw=pin(doc)
    ck('filled',[x for x in proof if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw)])
    return raw.decode('utf-8-sig').splitlines()
P={
 "1010": [
  "cl_mainline_coord_resume_20261226\\takeover\\DIRECT_30E.md",
  "a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7"
 ],
 "1011": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DIRECT_30E.txt",
  "40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d"
 ],
 "1026": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\REFERENCE_E.json",
  "22020d0df36f2d83f8925f6db9c13bf94e3f5208794b930b83f15fccdf277543"
 ],
 "4811": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\build_contact7.py",
  "185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3"
 ],
 "8223": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12875_10.4.42.241\\stdout.txt",
  "f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e"
 ],
 "8224": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12875_10.4.42.241\\meta.json",
  "0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0"
 ],
 "8300": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\HANDOFF_ID7.md",
  "ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65"
 ]
}
import json
self_pin()
ticket(1010,1011)
pin(1026)
for i in (4811,8300):
    for n,x in enumerate(pin(i).decode('utf-8-sig').splitlines(),1):
        if (i==4811 and ('rows=' in x or 'rows.get' in x or 'reader.frame' in x)) or (i==8300 and ('reader' in x or 'frame' in x or 'observ' in x or '投影' in x or '记录' in x) and n<60):
            print(i,n,x[:230])
meta=pin(8224)
print('META',len(meta.splitlines()),meta.decode('utf-8-sig'))
raw=pin(8223)
rows=raw.decode('utf-8-sig').splitlines()
print('stdout lines',len(rows),'bytes',len(raw))
for n,x in enumerate(rows[:8],1):
    print('FORMAT',n,len(x),x[:155],x[-50:])
self_pin()
