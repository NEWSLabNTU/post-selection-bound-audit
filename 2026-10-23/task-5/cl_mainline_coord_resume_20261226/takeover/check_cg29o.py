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
 "6132": [
  "cl_mainline_mtr_nuplan_heldout_20261225/SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md",
  "7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861"
 ],
 "6133": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229_3.txt",
  "81934f938c483d6ebe93370fbd10e6089da39be46728b1b3bf5af44f26496cf5"
 ],
 "6136": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/signed_heldout_29n.json",
  "30f1d64fdc49ebc26f069d52fff8b696c4ff44b597236743c2daf1d65eb3de8a"
 ],
 "6180": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/fitcore.py",
  "90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5"
 ],
 "6181": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/worker.py",
  "15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30"
 ],
 "6182": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/inputs.py",
  "9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9"
 ],
 "6184": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/fit241/plan.md",
  "405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"
 ],
 "6185": [
  "cl1330_keyan10/wf/WF241_RECEIPT_r2.md",
  "612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce"
 ],
 "6251": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_29n_cg_direction.json",
  "be0b87c0a60734103e13516c0522b29a2f63cda05a8421ba8761dfc5c8ca9b12"
 ],
 "6252": [
  "cl_mainline_coord_resume_20261226\\takeover\\ENGINE_29O_CG_DIRECTION_AND_KEEPER.md",
  "927ab958ea2a70f20db66db773e97bb651a146912eec907e3ae794c48f950dc4"
 ],
 "6253": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ENGINE_29O_CG_DIRECTION_AND_KEEPER.txt",
  "d706bb9e79e571745b25eae9fffac5b42f16f7db7823b343931a92433f02dc44"
 ],
 "6324": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/ORIGIN_REQUEST_N.json",
  "4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"
 ],
 "6325": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/accept_soft_n.txt",
  "f47ef5d5fd0d92ed002060c75397eeafd12c51e33e4d1161e64957af31de73f2"
 ],
 "6328": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md",
  "ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920"
 ],
 "6329": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/CLAIMS_HANDOFF_P06_SOFT_N.txt",
  "239b84ddcbd5ce6d6bdf52154c9598f71f6d830e17e3a329ecf6f95a1a6ff088"
 ],
 "6330": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "6331": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
  "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
 ],
 "6332": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issued_env_29o.json",
  "bd26a68331eedb1464ab16609b3ae23232cc7c0aacfcfe9215e76caba6896583"
 ],
 "6333": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_ND_AND_ADMISSION_29O.md",
  "b66844944ecf7ecda859e0f6bbb09dff5cfb5a39027e583facd1620907164243"
 ],
 "6334": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_ND_AND_ADMISSION_29O.txt",
  "dfa728a0007b6c92ee4a1b2e513e30c6e5916024af54d2ceb114e4e57cb29abd"
 ],
 "6335": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issued_nd_and_admission_29o.json",
  "bab7f69c6322fb88476e193367aea30ebe5f3f44fb37f55b3ef950a9b63634ee"
 ],
 "6336": [
  "cl_mainline_coord_resume_20261226\\takeover\\DENSE241_CUSTODY_ENGINEERING_AM28.md",
  "3fd5e56620ec0c077bb74a15869ddff5327dc1a43b00f66895f6704fa48d8903"
 ],
 "6337": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DENSE241_CUSTODY_ENGINEERING_AM28.txt",
  "1c6fc26b9c32c251b89a040951b1ec55e42a9a0067baf48fb03c337fb2821748"
 ],
 "6338": [
  "cl_mainline_coord_resume_20261226\\takeover\\DENSE241_PRIVATE_B_ONCE_AM28.md",
  "19326d55d008585111c6226981d1309f07ec2436b79f59d32cc2a833d9c15a1f"
 ],
 "6339": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DENSE241_PRIVATE_B_ONCE_AM28.txt",
  "fd2b4ce29b5de47e12d8e46de5f986372b7d34d18bc3c54498a624c5bbe1dc1a"
 ],
 "6340": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_AUDIT_29O.md",
  "a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13"
 ],
 "6341": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AUDIT_29O.txt",
  "51ea966ba9ade49caf17ea45ff9b575d5aa2e80dec7b607bcddaf11b9723524a"
 ],
 "6342": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issued_log_29o.json",
  "9927a747fc716d24a6b8e415f193eba38ff4950ef69c22d40224972e7fcf1890"
 ],
 "6343": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\step_o/cg_single.py",
  "7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6"
 ],
 "6344": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\step_o/INPUT_CONTRACT_O.json",
  "222eacbd10c7a0e6c4b6fcf7e061d70f276714c61d5eba0a60e70e867633d979"
 ],
 "6345": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\step_o/PLAN_O.tsv",
  "55a8d16cf08c39fa6474650391726a0257014829d7bc49b646d869444543dd32"
 ],
 "6346": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\step_o/accept_o.py",
  "3661bea065682494b225115a7939ff754815026cb9795e8eea3b9b6f2360972c"
 ],
 "6347": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\step_o/reference_o.py",
  "8cc035257c2d6a2922fc45d4ec15b10c9dc090a003ef9ae820a6171109ce453a"
 ],
 "6348": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\step_o/records/accept_o_rc.txt",
  "92a40490568abea85e056c923dcf21fd224fae358493932bf06a6bdaca3286f2"
 ],
 "6349": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\step_o/records/accept_o.txt",
  "f4e20d35bd1463f943f0217935f53cc572faf5658b2a9fac1f20f5dbfefafd88"
 ],
 "6359": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/P12_scope_29K_18.txt",
  "b1e6ef3bf3cfccb80283eb05cf3f03567d9a55dfce06943ab0ffddceb3c71991"
 ],
 "6360": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/HANDOFF_KEEPER_29O.md",
  "893c31cbed8e9934215d724bd56f25b922a41584814485bb4ea260e0fcb91794"
 ],
 "6361": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/CLAIMS_HANDOFF_KEEPER_29O.txt",
  "221e25b422c7117a6a48de063aece8c410b288c486cb0019b29b10dd122d4b43"
 ],
 "6362": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/ISSUER_INTERFACE.json",
  "00f638888cf9d24f8876aa2fb6dcd7acf8b4a4170276ba65651eeaf82e3f5121"
 ],
 "6363": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/keeper_n.py",
  "a6db6c096278135490d5f0cc44ba473e92680b0c5163aa355442c65d0d79b626"
 ],
 "6364": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o\\records\\e\\check.txt",
  "7bd42b6ede4d42aa7ade4d98507974a4caa28c671b9d35f5556c9b34d963105d"
 ],
 "6365": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o\\records\\register.txt",
  "78f9c4442e3a7cad039ebbf58c993d21da61d56400df17bc93f683e492f76557"
 ],
 "6366": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/capacity_29o.sh",
  "fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8"
 ],
 "6367": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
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

for j in [6132,6252,6328,6330,6333,6336,6338,6340,6360]:pair(j)
obj=json.loads(v[6344])
check("only synthetic",(obj["permitted_now"],obj["real_read_issued"],obj["real_read_or_fit_in_this_delivery"]),("PC_SYNTHETIC",False,0))
for field,i in zip(['scope_page','scope_decision','dev_plan','engineering_order','engineering_reply'],[6132,6136,6184,6252,6251]):
    check('CG authority '+field,obj['authority_basis_only'][field+'_sha256'],pins[str(i)][1])
check('requested program',obj['executable']['cg_single'],pins['6343'][1])
for k,i in [('script',6346),('plan',6345),('oracle',6347)]:
    check('program '+k,obj['executable']['synthetic_only'][k],pins[str(i)][1])
for i in (6343,6345,6346,6347,6349):
    check('return pin '+str(i),pins[str(i)][1] in v[6348],True)
check('return code',v[6348].splitlines()[0],'exit=0')
check('plan',len(v[6345].strip().splitlines())-1,10)
srows=v[6349].splitlines()
check('accepted',srows[-1],'PASS SYNTHETIC ONLY checks 175 including expected cg.Invalid 24')
check('record counts',(sum(' observed ' in s for s in srows),sum(s.startswith('reject ') for s in srows)),(175,24))
for j,z in enumerate(obj['per_system']):
    seed=20261006+j
    check('read plan '+str(seed),[z[x] for x in ['seed','planned_source_activations','planned_fits','planned_fetches','unique_keys']],[seed,1,1,2915,2915])
    check('reserved '+str(seed),all(h is None for h in z['system_pins_required'].values()),True)
    for item in ['table shape observed 480 expected 480','fold fits plus refit observed (26, 26) expected (26, 26)','repeat stopped before fetch observed (36, 1) expected (36, 1)','supported actions and increments observed 14880 expected 14880']:
        check(str(seed)+' '+item.split(' observed')[0],srows.count(str(seed)+' '+item),1)
    for label in ['columns','calibration','standardization','ridge','winner','rows']:
        matches=[l for l in srows if l.startswith(str(seed)+' independent '+label+' observed ')]
        check('reference '+str(seed)+' '+label,len(matches),1)
        x=matches[0].split(' observed ')[1].split(' expected ')
        check('both sides',x[0],x[1])
    print('time evidence',next(l for l in srows if l.startswith(str(seed)+'  end ')))
r=next(l for l in srows if l.startswith('three synthetic seeds observed ')).split(' observed ')[1].split(' expected ')
check('synthetic coverage',ast.literal_eval(r[0]),dict(attempted_reads={s:36 for s in range(20261006,20261009)},total=108,unique=36,completed=list(range(20261006,20261009)),blocked=False))
check('logical counts',obj['proposed_total'],dict(systems=3, fits=3,reader_activations=3,attempted_window_calls=2915*3,unique_window_keys=2915,observed_vehicle_days_required=40,includes_no_legal_replacement=True))
check('P06 handoff',pins['6328'][1],'ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920')
check('P06 output',pins['6325'][1] in v[6328],True)
check('P06 request',pins['6324'][1] in v[6328],True)
check('P12 ND simulated',v[6364].strip().splitlines()[-2:],['comparisons 161','RESULT: PASS'])
for k in [6362,6363,6364,6365]:check('NDP original '+str(k),pins[str(k)][1] in v[6360],True)
check('NDP unissued',json.loads(v[6362])['new_request'],False)
check('NDP list SHA',pins['6367'][1],'8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790')
nd=[s.split('\t') for s in v[6367].strip().splitlines()]
check('software and separately kept',[sum(x[0]==k for x in nd) for k in ('software','private')],[55,5])
for cls,role,file,h in nd:
    if cls!='software':continue
    p=Path(file)
    check('NDP software path '+file,not p.is_absolute() and '..' not in p.parts and p.resolve()==Path.cwd()/p and p.suffix=='.py',True)
    check('NDP software '+file,sha(p.read_bytes()),h)
check('P12 latest',v[6359].strip().splitlines()[-1],'ACCEPTED_CHECK 223')
for i in [6332,6335,6342]:
    issued=json.loads(v[i])
    if i==6332:issued=[('pkenv',issued)]
    for role,rec in issued:
        check(role+' turn',bool(json.loads(rec['result'])['turnId']),True)
        check(role+' pins',all(pins[str(j)][1] in rec['prompt'] for j in (i-2,i-1)),True)

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
