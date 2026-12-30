from pathlib import Path
from hashlib import sha256
import sys, json
here=Path(__file__).resolve().parent
def eq(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want: raise SystemExit(1)
def sha(raw):return sha256(raw).hexdigest()
def read(i):
    name,pin=pins[str(i)]
    p=Path(name)
    eq('C%s file'%i,p.is_file(),True)
    b=p.read_bytes()
    eq('C%s SHA'%i,sha(b),pin)
    return b
def self_check():
    eq('script',sha(Path(__file__).read_bytes()),sys.argv[1])

pins={"1":["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_CONTACT_29P.md","dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"],"2":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_CONTACT_29P.txt","1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a"],"533":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\STOP_29P.md","3f681c9d722ed749dc266148bc9f54ef60fda4d2a947fc81238e3ddb52d9b817"],"534":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\CLAIMS_STOP_29P.txt","410f84c3542965ee11f85e908329194f4358b1e758b36d3955ced2536f508b4a"]}
self_check()
r=read(2).decode('utf-8-sig').splitlines()
eq('receipt',r[-1],'RESULT: PASS')
eq('filled',[x for x in r if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+pins['1'][1]])
d=read(1).decode('utf-8-sig').splitlines()
for n,l in enumerate(d,1):
    if l.startswith(('3. MTR','不得接站')):
        print('order',n,l)
for i in [533,534]:
    for n,l in enumerate(read(i).decode('utf-8-sig').splitlines(),1):
        if (i==533 and n==9) or (i==534 and l.startswith(('C13 ','C14 ','line 9:','flags:','RESULT:','draft sha256 after fill: '))):
            print('previous raw C%d L%d'%(i,n),l)
self_check()
print('STEP ZERO: PASS')
