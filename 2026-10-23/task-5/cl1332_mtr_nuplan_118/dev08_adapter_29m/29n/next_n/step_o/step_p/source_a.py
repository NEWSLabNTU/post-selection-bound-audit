from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[5]
O=W.parent
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    sources={
      "C9000": [
        "cl_mainline_coord_resume_20261226/takeover/MTR_NUPLAN_EXISTING_A_29P.md",
        "bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0"
      ],
      "C9001": [
        "cl_mainline_coord_resume_20261226/takeover/CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt",
        "f5924e2157363952b2d8d7532379c6e13bb9c0bba1fb47d76f360145de7b0e8d"
      ],
      "C7012": [
        "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
        "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
      ],
      "C7013": [
        "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
        "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
      ],
      "C7014": [
        "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
        "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
      ],
      "C7074": [
        "cl_mainline_mtr_nuplan_heldout_20261225/SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md",
        "44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5"
      ],
      "C7075": [
        "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.txt",
        "4e308f3dc508453b5b369f842a7b7c758f670fa5cf11038c16edf122a26def6d"
      ],
      "C7061": [
        "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md",
        "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
      ],
      "C7072": [
        "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/SIGNATURE_A_NUPLAN.md",
        "52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258"
      ],
      "C7073": [
        "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/CLAIMS_SIGNATURE_A_NUPLAN_2.txt",
        "bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f"
      ],
      "C7088": [
        "cl_mainline_coord_resume_20261226/takeover/records/contact_p01.txt",
        "2ef789efcc4b95fe37b22bf39aefd3289232de08441e2df81d718d3b03a5d118"
      ],
      "C7005": [
        "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/HANDOFF_DEV08_LINKS_R2.md",
        "bbada27ffb1669547167c12f5701066d3836c1765a66992cac3559c26d4bbef0"
      ],
      "C7030": [
        "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/CLAIMS_HANDOFF_DEV08_LINKS_R2.txt",
        "a66fcfaf96ec597e09063ad93dd743bdd0eb93a2658ebe916201184bb638e071"
      ],
      "C7057": [
        "cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md",
        "dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"
      ],
      "C7058": [
        "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_CONTACT_29P.txt",
        "1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a"
      ],
      "C8822": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/MAP_08_ADMIN.json",
        "a2de390f40bf2bbd91f56ad162087f01b284ce7af157233f5d553013be41a402"
      ]
    }
    def file(k):return T/sources[k][0]
    def get(k):return pin(file(k),sources[k][1])
    for doc,rec in [('C9000','C9001'),('C7072','C7073'),('C7074','C7075'),('C7005','C7030'),('C7057','C7058')]:
        rows=get(rec).decode('utf-8-sig').splitlines()
        eq(rec+' adjacent',file(doc).parent,file(rec).parent)
        eq(rec+' last',rows[-1],'RESULT: PASS')
        eq(rec+' receipt digest',[s.split()[-1] for s in rows if s.startswith('draft sha256 after fill: ')],[sources[doc][1]])
        b=get(doc)
        if doc=='C7072':
            eq('A second receipt',file(rec).name,'CLAIMS_SIGNATURE_A_NUPLAN_2.txt')
            log('A hash and receipt only. No declaration text or sheet printed.')
        if doc in ('C7005','C7057'):
            for i,line in enumerate(b.decode('utf-8-sig').splitlines(),1):
                if line.startswith(chr(96)*3+'claims'):break
                if doc=='C7005' or '118' in line or 'MTR nuPlan' in line or i<5:log(doc,i,line)
    for k in ('C7012','C7013','C7014','C7061','C7088','C8822'):get(k)
    eq('candidate and signature distinct',sources['C7061'][1]!=sources['C7072'][1],True)
    log('candidate and signature file identity only, untouched. Administrative correction only.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
