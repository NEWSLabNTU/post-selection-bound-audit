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
import importlib.util, sys
P={
 "412": [
  "cl131_post_seed2_tools\\tools\\cl131\\ledger.py",
  "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"
 ],
 "413": [
  "cl131_post_seed2_tools\\tools\\cl131\\semantics.py",
  "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"
 ],
 "414": [
  "cl131_post_seed2_tools\\tools\\cl131\\model_adapter.py",
  "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"
 ],
 "830": [
  "cl100_f3_scorer\\tests\\test_ego_scorer.py",
  "03f8bcd30f410229f06153e4b7b7c894f8e84ed9b202cb26d1339c6a222d73c6"
 ],
 "831": [
  "plan_2026-10-31_first_training\\f1_facts\\f1_city_facts.py",
  "f2b1dd20a1d8eb43c5d42335f0f83e30618557b7dd793dc4d277478042e4ee29"
 ],
 "832": [
  "cl63_serial_driver\\dev_inputs\\build_dev_inputs.py",
  "d83e48e240d251a7bf3cc587eb4205fea0fdb02540308f48955318df99b5c442"
 ],
 "5821": [
  "cl131_post_seed2_tools\\tools\\cl131\\__init__.py",
  "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126"
 ]
}
self_pin()
print('PC', sys.version, sys.executable)
if importlib.util.find_spec('numpy'):
    import numpy as np
    print('numpy',np.__version__)
else:
    print('numpy not present')
for key in [5821,412,413,414,830,831,832]:
    lines=pin(key).decode('utf-8-sig').splitlines()
    for j,l in enumerate(lines,1):
        if (key in (5821,412,413,414) and l.startswith(('from ','import '))) or (key==830 and 17<=j<=45) or (key==832 and any(w in l for w in ('match','timestamp','sdc','vehicle_day','scene'))):
            print(key,j,l)
self_pin()
