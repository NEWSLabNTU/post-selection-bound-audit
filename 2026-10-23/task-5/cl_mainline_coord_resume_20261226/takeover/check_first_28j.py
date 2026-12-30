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
 "13": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "27": [
  "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "146": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\contract_r3_frozen\\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",
  "e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"
 ],
 "1800": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3300": [
  "cl_mainline_coord_resume_20261226\\takeover\\AUX_51_OWNERS_28I.html",
  "68e090368e586dd8a27763f276cd0ca23699c5cd91836c90d15abbc5a52635df"
 ],
 "3328": [
  "cl428_womd_addendum04_freeze\\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md",
  "73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff"
 ],
 "3343": [
  "cl1018_womd_noise_after_main_reads\\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md",
  "5da7beced1f9c43808e8b982b4ca251201b19d7e27b9bf279eb1c54b5d792ab4"
 ],
 "3352": [
  "cl_mainline_coord_resume_20261226\\takeover\\FOUR_DECISIONS_28I_r3.md",
  "6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77"
 ],
 "3353": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_FOUR_DECISIONS_28I_r3.txt",
  "7524e1956693caf4ceefa3883a1ca668df2696e8520a11dbec24171dd44f9fb6"
 ],
 "3356": [
  "cl_mainline_coord_resume_20261226\\takeover\\W05_W06_W07_TWO_BATCH_METHOD_28I.md",
  "f0e9a6d0a5635ef52cf77cd051eddc09f6a50d9e6ed330cd39f0814a0bec6ed5"
 ],
 "3357": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_W05_W06_W07_TWO_BATCH_METHOD_28I.txt",
  "5bfd9d623304d2b70d2443780cc5572ce3f412dccd0842f9570c14caf1048a4b"
 ],
 "3400": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_and_pre_28j.json",
  "6a0e140cceaac5d996d55ee28caf4f15974a59d6413a4e79fef7cea313f083e7"
 ],
 "3401": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PARALLEL_28J.md",
  "50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8"
 ],
 "3402": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PARALLEL_28J.txt",
  "e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408"
 ],
 "3403": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/first_28j.json",
  "37865a7a4285858a5f991f0eb8e9f97b45bcb4a7970d503c0f40b97d55e9d73f"
 ],
 "3405": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_28J_ORIGIN.md",
  "bd3bf742be9a0d1a6b72a4ce0130608000a8d776d6a6339a3b1e5d74074e6de5"
 ],
 "3406": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_28J_ORIGIN.txt",
  "a2baac831306cf8e4e8e1678abad7d277bd089230f37d27bcb0402bd56510112"
 ],
 "3407": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/cache_note_28j.txt",
  "bc55e9e8a6b0cfb4100f437e53e2a4f32fcdda4debaff8d1f1e9c81e8790282c"
 ],
 "3408": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/ledger_locations_aux28.txt",
  "25f5ee7b09fed74ff846486928fad45d8a6aeb369e6c71692da6b3e8268748d3"
 ],
 "3409": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/aux_ledger_add28.txt",
  "62ac2c5b6c4a237a1d4e2d7100615f66fd256d4be8966f8eb1af77d3429f0d0f"
 ],
 "3410": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/source_28j.json",
  "946122a8ca3215ae859f2a809a21cfc3c79bef6bb1c6f812d8f65955690ef37e"
 ],
 "3411": [
  "cl436_womd_reader_implementation\\k31_cl1027\\wf\\WF.md",
  "76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988"
 ],
 "3412": [
  "cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\code\\p7g\\noise_wf.py",
  "65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01"
 ],
 "3413": [
  "cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\code\\p7g\\cl807_wayformer_noise_production\\code\\cl807_forward.py",
  "2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d"
 ],
 "3414": [
  "cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\code\\p7g\\cl286_noise_controls_execution\\stageB\\code\\cl286_forward.py",
  "713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2"
 ],
 "3415": [
  "cl1328_wf_origin\\aux_w05_index28\\window_index.py",
  "e082079e714dc5f346e9460a1e7341c42a3a4ff4a84223e66fd9ec6dc9a55e9a"
 ],
 "3420": [
  "cl_mainline_coord_resume_20261226/takeover/aux_np_28j/HANDOFF_NDP_28J.md",
  "244efe8f3919edb7c024d2a35f008d31b9b01ee74deb7d9ed1c1b8fe7d9861c4"
 ],
 "3421": [
  "cl_mainline_coord_resume_20261226/takeover/aux_np_28j/CLAIMS_HANDOFF_NDP_28J.txt",
  "3d8c041d296e20488d62c1c28a84b477c64647828c4fbce43f69f951c141a208"
 ],
 "3422": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_np_28j\\bridge.py",
  "4559e8a8184e1402ec7b3f41104cec63ae4aff1aa1d351bd561cd6ab4d9ca05a"
 ],
 "3423": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_np_28j\\records\\checks.txt",
  "0bf8e3d06b233605ed8d8dd4aa9097ad98d235467a678b9c0d4ab9c544ed2e45"
 ],
 "3424": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_np_28j\\records\\run.txt",
  "8140c953b2adc191603f1d50c787ca7d0a8906bdd13c67f7dd6ca02888e03d21"
 ],
 "3425": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1167_ndp_repeat243\\code\\n0_ledger_r4.py",
  "b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461"
 ],
 "3426": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\cl1118_inputs\\verify.py",
  "4bad2bdfb7bde81aa5c5cf4f021ce43f91c3118de0a65de587eed94fde6b2e54"
 ],
 "3427": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_np_28j\\checks.py",
  "b43d8c3db2eebcfaf77f35872b9f09ae6f99e5508888648e7958fe07d5da2398"
 ],
 "3428": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_np_28j\\PLAN.md",
  "653a03ba37d55332e0aa3e729d5c922f3df3f3dde869a7964cb65ae6164fe022"
 ],
 "3430": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_NDP_OCCUPANCY_28J.md",
  "5f2e90ff24ee6351503a75ebc952631bd455db24b9f810de97bf6499947f0327"
 ],
 "3431": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_NDP_OCCUPANCY_28J.txt",
  "0dd4b77a8e6b3244aba769928ed7f0cacbb752f9ea1aa9cd442da549a6e485a7"
 ],
 "3432": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issued_28j.json",
  "c3dd53a92997691788e0dc99cdfe9f0fcd6d3c2fb207114919afc27d2279696e"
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

for j in [3352,3356,3401,3405,3420,3430]:pair(j)
from collections import Counter
j=json.loads
before=j(v[3400])['snapshot']
first=j(v[3403]); more=j(v[3410]); sent=j(v[3432])
check('previous',len(before),7)
check('prior complete',sum(x['prior'] and x['status']=='completed' for x in before.values()),7)
check('previous states',dict(Counter(x['live'] for x in before.values())),{'idle':6,'notLoaded':1})
check('origins',len(first),7)
check('same roles',{x['threadId'] for x in first.values()},{x['threadId'] for x in before.values()})
check('supplement',len(more),3)
check('unique owners',len(set(x['result']['threadId'] for x in sent.values())),10)
check('issued',len(sent),13)
for k,t in sent.items():
    order=3430 if k in ['npj2','npj3'] else (3405 if k in more else 3401)
    for id in [order,order+1]:
        check(k+' document '+str(id),pins[str(id)][1] in t['prompt'],True)
    check(k+' scope','**D 检索范围。**' in t['prompt'],True)
for k,t in (first|more).items():
    check(k+' dispatch',t['sent'],sent[k]['result'])
    check(k+' received',(t['threadId'],t['turnId']),tuple(t['sent'][x] for x in ['threadId','turnId']))
    check(k+' started',bool(t['admin']) and t['events']>0,True)
    check(k+' state',t['status'],'inProgress' if k in first else 'completed')
for key,e in [('cj','CL841'),('arj','CL989'),('abj','文件未找到')]:
    check(key+' limit',e in more[key]['admin'],True)
check('frozen noise', all(s in v[3328].splitlines()[209] for s in ['5,858','scenario_id','UTF-8','从 0','后来被资格过滤排除的窗口']),True)
check('same cache',re.search('[a-f0-9]{64}',v[3411].splitlines()[20]).group(0),re.search('[a-f0-9]{64}',v[3328].splitlines()[209]).group(0))
check('p7 ordinal','sorted(set(ids)' in v[3412].splitlines()[73] and 'recording_id' in v[3412].splitlines()[71],True)
check('per window', "enumerate(full)" in v[3415],True)
for n,a in [(102,'T2'),(103,'T3'),(104,'T4')]:
    check(a+' contract',v[146].splitlines()[n-1].split('|')[1].strip(),a)
check('MTR separate', '主线一次，噪声一次' in v[3343], True)
check('old NDP tests',[int(s.split()[0]) for s in v[3423].splitlines()[:-1]],list(range(1,56)))
for i in [3422,3427,3428]:
    h=pins[str(i)][1]
    check('bound twice '+str(i),v[3424].count('expected='+h+' observed='+h),2)
check('r4 actual','n, L = len(base) - 1, len(outside)' in v[3425].splitlines()[114],True)
check('N2 landed','if window_offsets:' in v[3425].splitlines()[462],True)
check('full slots assumed',"need(n == 31, 'K31')" in v[3422].splitlines()[35],True)
check('fixtures',v[3427].count('roster=list(range(32))'),2)
check('counts anchor','S0 5858 D 148468 R 2996460' in v[146].splitlines()[196],True)
check('not all full',5858*31>148468,True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
