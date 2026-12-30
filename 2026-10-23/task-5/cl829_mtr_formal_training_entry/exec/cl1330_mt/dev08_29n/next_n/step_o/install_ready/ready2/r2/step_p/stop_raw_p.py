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

pins={"4":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"501":["cl_mainline_coord_resume_20261226\\takeover\\MTR_NUPLAN_EXISTING_A_29P.md","bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0"],"507":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\records\\intake_delta_p.txt","aaed6e375a06badfc65d71de1f15e40b195c15f3bd4f33c21d60a1327fda50f4"],"524":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\PLAN_29P.md","7e119b4483c7021e4f41f38eafd82682a0ba088f09022129cea511a4f2c202ee"],"525":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\CLAIMS_PLAN_29P.txt","00a08f9c87f4d9e63aaab42b27264cae8762bec339fd342a1782efdd00650952"],"526":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\records\\plan_ticket.txt","e7a9524964e5a2d3aadbf25aa52a8dae7088182ee808acaf3430390c317e302b"],"5820":["cl131_post_seed2_tools\\SHA256SUMS_CL131_A.txt","ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"],"7073":["cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\signatures_v2\\CLAIMS_SIGNATURE_A_NUPLAN_2.txt","bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f"],"7088":["cl_mainline_coord_resume_20261226\\takeover\\records\\contact_p01.txt","2ef789efcc4b95fe37b22bf39aefd3289232de08441e2df81d718d3b03a5d118"]}
self_check()
def original(i,which):
    b=read(i)
    s=b.decode('utf-16' if b[:2] in (b'\xff\xfe',b'\xfe\xff') else 'utf-8-sig')
    for n,line in enumerate(s.splitlines(),1):
        if which(n,line):
            print('C%d L%d'%(i,n),line)
original(524,lambda n,l:n==7 or l.startswith('C410 |'))
original(5820,lambda n,l:l.endswith('/cache_build.py'))
original(525,lambda n,l:l.startswith(('claims:','flags:','C410 ','claim ','line 7:','RESULT:','draft sha256 after fill: ')))
original(526,lambda n,l:l.startswith(('flags:','C410 ','claim ','line 7:','RESULT:','document PLAN','receipt CLAIMS','gate exit','self ')))
original(4,lambda n,l:True)
original(507,lambda n,l:l.startswith(('v07 ','RESULT:')))
original(501,lambda n,l:l.startswith(('C7072 |','C7073 |','C7061 |')))
original(7073,lambda n,l:l.startswith(('draft sha256 after fill: ','RESULT:')))
original(7088,lambda n,l:l.startswith(('declaration count ','declaration columns ')))
self_check()
