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
 "827": [
  "cl100_f3_scorer\\REPORT_CL_v1_01.md",
  "b2660d17b8c787970cfd0022ac81c29048f74eb72b26e48a69cc649b08f77e3e"
 ]
}
self_pin()
pin(827)
for name,end in [('cl100_f3_scorer/tests/test_ego_scorer.py',110),('plan_2026-10-31_first_training/f1_facts/f1_city_facts.py',24),('cl63_serial_driver/dev_inputs/build_dev_inputs.py',126)]:
    f=T/name
    print('METHOD POINTER',name,f.is_file())
    if not f.is_file():continue
    b=f.read_bytes()
    print('METHOD SHA',name,sha(b))
    for j,line in enumerate(b.decode('utf-8-sig').splitlines(),1):
        if j<=end and (end<125 or re.search(r'eligib|time|vehicle_day|anchor|scenario|recording|stamp',line,re.I)):
            print(j,line)
self_pin()
