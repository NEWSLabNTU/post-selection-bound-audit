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
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4078": [
  "cl1329_keyan11/primary_29a/p12_29h/records/verify_h.txt",
  "50da84f647ca00b9fe256eefe4babf2a69d723ee36abf07e02a5c43decb78dc5"
 ],
 "4080": [
  "cl1329_keyan11/primary_29a/p12_29h/verify_h.py",
  "c6179ef151ed0a433a1a5fd4df554564a4d8b6ffb3659529e20d23e6931fe6c0"
 ],
 "4084": [
  "cl1329_keyan11/primary_29a/p12_29h/reduced_h.py",
  "b0683e0662569c6fa05950489e05dc1f19af8247882ac2fc500ad6a2b7fca038"
 ],
 "4133": [
  "cl1329_keyan11/primary_29a/p12_29h/r3/records/verify_index_h.txt",
  "19128468f579572578e0195bb8d7c18e33728831f48c89dce44366f7b10d47c0"
 ],
 "4134": [
  "cl1329_keyan11/primary_29a/p12_29h/r2/reduced_h.py",
  "da335541d1246b489694c2b7a5423b51b9b11f250c7bb2154fa6cec348171da6"
 ],
 "4136": [
  "cl1329_keyan11/primary_29a/p12_29h/r3/verify_h.py",
  "ccdd9e92bb16b210a551fc4466c47255b4ddbdceeebde5910b7557ab139d5479"
 ],
 "4140": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/host29h.py",
  "6478df60a0acfb63f4cdda2688b15fa3dc74280b6646a1ad959599873016dc65"
 ],
 "4150": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/records/verify_groups_h.txt",
  "d4b0bdac46dae89b82bcc19e88d566ec347c3d27b048eb179b64267ac46ea8c8"
 ],
 "4151": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/verify_h.py",
  "d58677b5c7c67481f484b9c3b6d2f25be87223da517d0cc3dbe1db332fe16e17"
 ],
 "4152": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"
 ],
 "4153": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/reduced_h.py",
  "6904fd4f76ad5d0f93dd4dd6e10ae1624941a16e573771655640bc69ea492b3d"
 ],
 "4154": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/records/changes_groups.txt",
  "524a779e41252d4af8a6b79c59b4a53efae8b90bc6a30d17e35aa1a1c17bf387"
 ],
 "4155": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/records/decision_groups.txt",
  "4ca46ebc260677cfc7e47a120936c1753f3f3273faa1419b1c3812f387544e7c"
 ],
 "4156": [
  "cl1329_keyan11/primary_29a/p12_29h/r2/records/verify_resume_h.txt",
  "c758552ec9787d2dce6f37bf3c1ae4042d7f0576b7a607a5b74c5846c7e91954"
 ],
 "4157": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "4158": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "4160": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_COMMON_LINK_29H.md",
  "cb74de472afea145c095bdb5e52d54ea196aab50b797f6fde3164139a758d60f"
 ],
 "4161": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_COMMON_LINK_29H.txt",
  "ca921e6ea012716a22f59e38b9907f81d3abe82c32127ab143bd37517f84a3cf"
 ],
 "4162": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/HANDOFF_P09_EDGE_29H.md",
  "ad9fcde699bf17a89a27fb5771ed73c9d38bb8acba7e212cab81782f92b5a596"
 ],
 "4163": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/CLAIMS_HANDOFF_P09_EDGE_29H.txt",
  "1b44931372cb486b3d37dc566b9d8224cbdf47167d68f82477b4c25654fa1fb2"
 ],
 "4164": [
  "cl1329_keyan11/primary_29a/p12_29h/HANDOFF_P12_29H.md",
  "32903089f0da9ea5a4fca641427a09f32e6304765839c5d4a800e09deb501096"
 ],
 "4165": [
  "cl1329_keyan11/primary_29a/p12_29h/CLAIMS_HANDOFF_P12_29H.txt",
  "204a9cb53f48d4120f2f000791376c455a87046cda2244b1013d15e76a26c882"
 ],
 "4166": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/HANDOFF_AB_P12_F0_SPLIT_29H.md",
  "12df2e23e4dff5344342abd701408d875cb6f1e4a11d34f3da8d4ac35bffac91"
 ],
 "4167": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/CLAIMS_HANDOFF_AB_P12_F0_SPLIT_29H.txt",
  "8a5afaad1e3c74515ee0dbaf2a8e459e8812969d7e10ea00c5a8774e36c07733"
 ],
 "4168": [
  "cl253_swap_information_final_and_cg_f1/code/cl245_run.py",
  "8619be90f12af7eee460009605e424b8761cacce2ed049e4eb45ffbe9be2b096"
 ],
 "4170": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\records\\cases_edge.txt",
  "0ceb41482df941583420a3294dcdd90fdbb92644af9fa7f13a4915a39350305c"
 ],
 "4171": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/autobot_f0_supports.py",
  "975ceb0639106b93cb53f55f5571ec441d0a459812715e6c2b2c810307f9d284"
 ],
 "4172": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/records/f0_split_first.txt",
  "e58c5f5565cf3d64aff170fe54d8ccce63e83e658b18dd051d2cff6f6131a8e0"
 ],
 "4173": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/HANDOFF_P09_EDGE_29H_r2.md",
  "5d89f680ec7027e23ded90a81ec77673790d390cbc94a853a4d313bec75876f5"
 ],
 "4174": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/CLAIMS_HANDOFF_P09_EDGE_29H_r2.txt",
  "64a9c6536b89c644a918a3d71134afb6ef156f531b60c7196490ff21e05c072a"
 ],
 "4175": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/HANDOFF_AB_P12_F0_SPLIT_29H_r2.md",
  "e1f79f70bf9e206d9a233879fc0c887bec2ec7c0af605807b5c8c2cf1d7a6ffa"
 ],
 "4176": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/CLAIMS_HANDOFF_AB_P12_F0_SPLIT_29H_r2.txt",
  "0dac5a691484ef7e2aa8786b2c38f1af331c7f10990a252f29cda0a733954c4e"
 ],
 "4177": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/jobs_primary_29h.json",
  "349a6db69532385a6f7f4e0895b19ecd3fd0a2bf05fbc2af739e394d91aba336"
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

for j in [4160,4164,4173,4175]:pair(j)
for i in (4078,4156,4133):check('prior '+str(i),v[i].strip().splitlines()[-1],'exit observed 1 expected 0')
check('r4',v[4150].strip().splitlines()[-3:],['RESULT: PASS','after observed '+pins['4151'][1]+' expected '+pins['4151'][1],'exit observed 0 expected 0'])
check('attached',pins['4150'][1] in v[4164],True)
for needle in ('shape observed (9, 8, 24, 3, 15, (2000, 9))','all raw indices identical observed True expected True','defined draws observed (2000, 0, 0)','all 2000 x 7 lower and cuts observed True expected True','error by scene observed True expected True'):check(needle,needle in v[4150],True)
t=json.loads(v[4150].split('STAGES ')[1].splitlines()[0]);q=t['stages']['total']
check('PC synthetic only',(q['status'],q['seconds'],q['samples'],q['tree_peak_rss_bytes'],q['misses'],t['resource_error']),('ok',88.6868261,1926,110813184,0,None))
check('exact generator edits',v[4153]==v[4084].replace('p[1+n:]','p[2+n:]').replace('(int(active),i,i+j/4.)','(int(active),2 if i==3 else i,i+j/4.)'),True)
check('edge',v[4170].strip().splitlines()[-1],'P09 EDGE WRITER ONLY SYNTHETIC PASS')
out=[json.loads(s) for s in v[4172].splitlines() if s];check('split count',len(out),16)
check('split',all(x['expected']==x['observed'] for x in out),True)
check('prior AB note',len(next(l for l in v[4166].splitlines() if l.startswith('C06 | sha')).split(' | ')[-1]),65)
for i in (4163,4167):check('early '+str(i),v[i].strip().splitlines()[-1],'RESULT: REFUSE')
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
