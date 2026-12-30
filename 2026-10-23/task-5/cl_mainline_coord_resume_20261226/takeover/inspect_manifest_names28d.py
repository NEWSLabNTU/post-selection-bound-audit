from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"576":["cl162_policy_pipeline_code\\code\\cl162\\features_v1.py","aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5"],"580":["cl162_policy_pipeline_code\\SHA256SUMS_CL162.txt","8cbcfbb18db6c7634819e47d37f87256bd8e660d2a649ac7431986416e108f2d"],"645":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_RANGE_AND_DIAGNOSTICS_28D.md","9b066af24e2c4e72112ee6c3050d0f797311c073e31d3f3c65ce38e997e00fd0"],"671":["cl162_policy_pipeline_code\\SHA256SUMS_CL162B.txt","74d9fb4f35ce2271e143abc9f59a17798e81896fd1dd1380aecc9e162585009e"],"672":["cl_mainline_coord_resume_20261226\\takeover\\records/first_receipt28d_refusal.txt","d7a3a1d439edf06a1af81099d7f657bd103104242577564984e343328194ae00"]}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for k in (580,671):
    print(k,'first two',*v[k].splitlines()[:2],sep='\n')
    print(k,'feature lines',[(n,l) for n,l in enumerate(v[k].splitlines(),1) if 'features_v1.py' in l])
    print(k,'matches digest',[(n,l) for n,l in enumerate(v[k].splitlines(),1) if pins['576'][1] in l])
print(v[672],end='')
check('post',sha(script.read_bytes()),sys.argv[1])
