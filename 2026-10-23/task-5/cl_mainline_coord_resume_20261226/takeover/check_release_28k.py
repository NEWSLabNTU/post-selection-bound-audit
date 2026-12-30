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
 "1900": [
  "cl_mainline_coord_resume_20261226\\takeover\\AUX_REGISTER_20261228_r3.md",
  "7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001"
 ],
 "3530": [
  "cl_mainline_coord_resume_20261226\\takeover\\AUX_40_DEPENDENCIES_28J.html",
  "c02916c706c00a23e9dd28b5635707d21a194f2295e681cd0191215f894ada4c"
 ],
 "3553": [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_AUX_28J_r2.md",
  "e0bf5f2cc9448abc815b43bbbd6908a2450eb80322cc575249271a4aa9bb5d5b"
 ],
 "3554": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_AUX_28J_r2.txt",
  "38953906c1386d097e0c316c7e6ff10de14e31e8fea8396bd9505d0a68b1f51d"
 ],
 "3600": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_and_status_28k.json",
  "4a60ed2d7126775e83420448d1a28c6724e91efaf28a9a8d71249b4bec025adb"
 ],
 "3601": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_TO_EXECUTION_28K.md",
  "68965e22036ef95dd59f14bcb2d71d5ada4c5a29821b99f2dde7792032fee433"
 ],
 "3602": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_TO_EXECUTION_28K.txt",
  "ea3f11576b1ba08cc3ba825a4c79c79fdac76dad94534a85896c306bcd11f446"
 ],
 "3603": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/first_28k.json",
  "e22fb639cea1fba74b402ac18602477618071d3925a3ca88de83a3e483fc95f6"
 ],
 "3604": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issue_28k.json",
  "b5a5fa9224faef4abdaf686057e36e6feb562512d39886487dd89ddc7b3ee5a1"
 ],
 "3605": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AB_CUSTODY_28K.md",
  "78534da7143f2d972579fa4a775969ab9fbf7ebbe93ee32f5b2d0f18f869eaaa"
 ],
 "3606": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AB_CUSTODY_28K.txt",
  "8e268ae399dddd802927c030e797cc4bda3f62194ce9488d4c75638247962874"
 ],
 "3620": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/aux_nm28.json",
  "78d04120ad11a60ecb40e70fdb7dfb6822e6d26b01582fcae785ffd4e06416bb"
 ],
 "3630": [
  "cl1331_wf_nuplan_142/aux_nw_28k/HANDOFF_NW_28K.md",
  "dd737356e8f56c2f41a91aeb118548e45042f4e627a979c5955969e280e2a3f4"
 ],
 "3631": [
  "cl1331_wf_nuplan_142/aux_nw_28k/CLAIMS_HANDOFF_NW_28K.txt",
  "0e62474a22c6c71dcac8d56d743b1a8c478510f72c39dcdf399ba05d4d93abf0"
 ],
 "3632": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/ab_scope_28k.json",
  "fabbc9dcef439a082449819ec051a393ffd9790cad380ae27fc5ef572e79a7b1"
 ],
 "3633": [
  "cl_mainline_coord_resume_20261226\\takeover\\AB_MINIMUM_BINDING_28K.md",
  "c2434e112d4cc35f37293d3b75fe0a47adc43ac6a258c48a29a3e8f141fa8a14"
 ],
 "3634": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_AB_MINIMUM_BINDING_28K.txt",
  "5e82f06789bb91c7e5766c0a41dfb390dd16fc126a653dec9e8710df0832e8f7"
 ],
 "3635": [
  "cl443_wayformer_plan_v0_3\\out\\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md",
  "405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"
 ],
 "3636": [
  "cl1331_wf_nuplan_142\\aux_nw_28k\\records\\audit_28k.txt",
  "850161fc76dcb4daaeba930ee14fccab1b1335ee13084a1d970536d58177450b"
 ],
 "3640": [
  "cl_mainline_coord_resume_20261226/takeover/aux_np_28k/HANDOFF_NDP_28K.md",
  "3e6518aeab82c72d78bbc7c5d23ede69f234134a68f10f2250de365ca5a568b5"
 ],
 "3641": [
  "cl_mainline_coord_resume_20261226/takeover/aux_np_28k/CLAIMS_HANDOFF_NDP_28K.txt",
  "7112d3e00d301bd579cbc2e3179e6d4f6c0c0c532f44f80e3384264965413c12"
 ],
 "3642": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_np_28k\\records\\batch.txt",
  "7e29acfa27d5c696c0679f9853ac119adf68050d4916f22a7a53b7a402aca83d"
 ],
 "3643": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_np_28k\\schedule.py",
  "cb273c3c1faf452a2296ab964ef911a9316cdb0057715710210a0ee31189f922"
 ],
 "3644": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_np_28k\\records\\run.txt",
  "3d5fb0214a5bfcaa40cfdcf1b117b950eb5136bf6a226ef8d662ed33ce26c61b"
 ],
 "3650": [
  "cl1329_keyan11/aux_nd_28k/HANDOFF_AUX_K.md",
  "bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec"
 ],
 "3651": [
  "cl1329_keyan11/aux_nd_28k/CLAIMS_HANDOFF_AUX_K.txt",
  "62580952442ee52e3f7b46452de4bfe8f87e125db12955c8d96b16c54bbbc623"
 ],
 "3652": [
  "cl1329_keyan11\\aux_nd_28k\\cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 "3653": [
  "cl1329_keyan11\\aux_nd_28k\\records\\verify_k.txt",
  "5a704536c42ece793108e07ce9192c9bd05c581c0f819def34decb620a5dad02"
 ],
 "3654": [
  "cl1329_keyan11\\aux_nd_28k\\records\\ab_zero_k.txt",
  "81223b8cb509a6442513532a952fc339fa3e71d22ece872f0f72cc73483d285c"
 ],
 "3656": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/aux_mt_28k/HANDOFF_MTR_WOMD_28K.md",
  "a4d061e777454972ae0fb9055aa647aad9419813b510dfb15dca77e046720299"
 ],
 "3657": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/aux_mt_28k/CLAIMS_HANDOFF_MTR_WOMD_28K.txt",
  "3a2f09d96da07a11a2181cf1fc801f4a97c1678499a5a514ffbc1b93c616360a"
 ],
 "3658": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\contrast_k.py",
  "d9cab036faa29f36212f77a81739c05c6de8d9d5e5ece92d86f5724030b94a78"
 ],
 "3659": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\records\\check_contrast_k.txt",
  "5b6976ec73439808eaf934dd19a38940b888647e849a39eee5316544a39fdae3"
 ],
 "3660": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\records\\authority_k.txt",
  "c6941fc60e7f863fd540c6c2894bfef2151de26d2411908357dd267076439666"
 ],
 "3668": [
  "cl1328_wf_origin/aux_wf_28k/HANDOFF_WF_28K.md",
  "cd6267e3f183dc3ca71ded5e25b454c3398871814a06eb7702154bba7c0149af"
 ],
 "3669": [
  "cl1328_wf_origin/aux_wf_28k/CLAIMS_HANDOFF_WF_28K.txt",
  "89a9a241d97ce768303dfbcdbe4bb3994247fb9817f51a5922b11958afb549c3"
 ],
 "3670": [
  "cl1328_wf_origin\\aux_wf_28k\\wire28k.py",
  "0d7ff9c135e857f83782efdd6638fc7a01006def578948ca4ed79488dc60936d"
 ],
 "3671": [
  "cl1328_wf_origin\\aux_wf_28k\\join28k.py",
  "f70681eace74d77ba6b6fd304dbd0825ac267cbffec0480266e735a443e84862"
 ],
 "3672": [
  "cl1328_wf_origin\\aux_wf_28k\\bridge28k.py",
  "e45e1291d6c79ac3641afe64ae3f522d40e96410a57b6e7187c511bb8e1ec484"
 ],
 "3673": [
  "cl1328_wf_origin\\aux_wf_28k\\records\\checked.txt",
  "6ad41f69737eb11f5860beeda5630509c46403e278feb402904a850ee72d00cc"
 ],
 "3680": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/checkpoint_28k.json",
  "7a0de96a5d31e645942852b3f84e1f847357d40b1b33c05834edce2e0c6a1bf6"
 ],
 "3681": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/later_dispatch_28k.json",
  "47e0a625d3f63b3ed95b2d8a92c7b1774b99a01b1e8e80e49ee7fb9274afd838"
 ],
 "3682": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/matrix_28k.json",
  "279be132be14bb2f80dba8be83f027b6c872f7a501f237cd528c5dcee9038aa9"
 ],
 "3692": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.md",
  "48bf9338a01895eaa76919d51a688041c62e47113d912d174bc5ee71090e13ed"
 ],
 "3693": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.txt",
  "ea3e3c3fe5ab5655b29f939c20b1d88bd60d96900e46bd08a0167f55235f800c"
 ],
 "3696": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/second_wave_28k.json",
  "c88742b46d80aef8d023d40d8c059986c11418a41a78ed2df5b6a6f1ad9c6226"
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

for j in [3553,3601,3605,3630,3633,3640,3650,3656,3668,3692]:pair(j)
import collections
base=json.loads(re.search(r'<script id="manifest"[^>]*>(.*?)</script>',v[3530],re.S)[1])
def view(rows):
    return [(r['id'],r['tag'],r['model'],r['name']) for r in rows if r['tag'] in ('追证','可拆分')]
rows=json.loads(v[3682])
check('old and new ID, group, model, title',view(rows),view(base))
check('unique',len(set(r['id'] for r in rows)),35)
check('scope',dict(collections.Counter((r['tag'],r['disposition']) for r in rows)),{('追证','欠证'):19,('可拆分','实跑未放'):16})
check('row complete',all(r['need'] and r['what'] and r['jobs'] for r in rows),True)
start=json.loads(v[3600])
check('owner',start['user']['id'],'01a2bd39-4dcf-72e0-8644-7e1f2dcd3d0c')
prior=start['status']
check('seven inactive',sum(x['live']['type']=='idle' and x['state']=='completed' and x['prior']==x['last'] for x in prior.values()),7)
first=json.loads(v[3603])
check('seven started',sorted(x['threadId'] for x in first.values() if x['status']=='inProgress'),sorted(x['id'] for x in prior.values()))
issued={**json.loads(v[3604])['initial'],**json.loads(v[3681]),**json.loads(v[3696])}
refs={k:(a['result']['threadId'],a['result']['turnId']) for k,a in issued.items()}
check('issue messages, threads, turns',[len(refs),len(set(q[0] for q in refs.values())),len(set(refs.values()))],[16,10,11])
for k,a in issued.items():
    d=3692 if k in ['ndpass','nmpass'] else 3633 if k in ['abk','ndk2'] else 3605 if k in ['reviewk','ark'] else 3601
    check('order and D '+k,all(s in a['prompt'] for s in [pins[str(d)][1],pins[str(d+1)][1],'**D 检索范围。**']),True)
check('every item assigned',all(set(r['jobs'])<=refs.keys() for r in rows),True)
for i in (3603,3680):
    for k,x in json.loads(v[i]).items():check('bound turn '+k,(x['threadId'],x['turnId']),refs[k])
check('independent recipients / same-turn updates', [refs['ndpass']==refs['key10k'],refs['nmpass']==refs['nmk'],refs['ndk2']==refs['ndk']],[True]*3)
check('118 ordinary record, no repeat',('两道零幅门通过' in v[3620] and '六份噪声前向均完成' in v[3620] and '六件读回，两项零幅通过、四份正幅完整' in v[1900]),True)
check('historical identity A21 A22',all(k in v[1900] for k in ('三颗已有历史记录已核','历史确认从等待清单移出')),True)
check('WF dev count',all(k in v[3635].splitlines()[279] for k in ('每颗一次共享进程','CL152','3+3×2×2=15')),True)
check('WF dev primary',v[3636].strip().splitlines()[-1].startswith('PASS 27 pins, 4 receipt pairs'),True)
check('NDPNet scheduling sequence',[int(s.split()[0]) for s in v[3642].splitlines() if s.split() and s.split()[0].isdigit()],list(range(1,33)))
check('NDPNet first output',all(v[i].strip().endswith('FINISHED new schedule observations 32') for i in (3642,3644)),True)
check('AB ND WF projections',[sum(l.startswith(x) for l in v[3653].splitlines()) for x in ('PASS ','REJECT ')],[8,8])
check('projection refusals',all((lambda f:f[0]==f[1])(s.split(' observed ')[1].split(' expected ')) for s in v[3653].splitlines() if s.startswith('REJECT ')),True)
check('projection implementation identity',pins['3652'][1] in v[3653] and 'RESULT: PASS' in v[3653],True)
check('MTR three checks',"original phases observed= ['planted', 'blank', 'formal'] expected= ['planted', 'blank', 'formal']" in v[3659] and v[3659].strip().endswith('CONTRAST K PASS') and v[3660].strip().endswith('ADMIN K PASS'),True)
folds={}
for s in v[3659].splitlines():
    if s.startswith('hand fold '):
        j,s=s[10:].split(' observed= ')
        a,b=s.split(' expected= ')
        check('fold '+j,ast.literal_eval(a),ast.literal_eval(b))
        folds[j]=1
check('15 folds',sorted(folds),[str(i)+'/'+str(j) for i in range(3) for j in range(5)])
check('WF control totals',[v[3673].count(' MATCH'),sum(l.startswith('refusal ') for l in v[3673].splitlines()),v[3673].strip().endswith('RESULT: PASS')],[47,26,True])
check('WF wiring',all(pins[str(i)][1] in v[3673] for i in (3670,3672)) and pins['3671'][1] in v[3668],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
