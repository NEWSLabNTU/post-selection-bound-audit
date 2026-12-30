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
 "7814": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\installed\\HANDOFF_RB_12867.md",
  "6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39"
 ],
 "8155": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CL149_INSTALL_30A.md",
  "9584d1df318e7a28eceb72cf368bbb8c6fc56ab034a9f3dd0e43125c4d826afc"
 ]
}
self_pin()
for i in (8155,7814):
    for n,x in enumerate(pin(i).decode("utf-8-sig").splitlines(),1):
        if x.startswith('C7189 |') or (i==7814 and ('外退' in x or '外层' in x or 'wrapper' in x or '交还' in x or '退出' in x)): print(i,n,x)
p=T/r'cl131_post_seed2_tools\phase_b\ssh_log\12874_10.4.42.241'
for f in ['meta.json','request.txt','stdout.txt','stderr.txt']:
    raw=(p/f).read_bytes()
    print('REF',f,sha(raw),len(raw),'lines',len(raw.splitlines()))
    if f=='meta.json':print(raw.decode('utf-8-sig'))
self_pin()
