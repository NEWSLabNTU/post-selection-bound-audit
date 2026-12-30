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
 "3852": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\prestart_admin_1228\\PREFLIGHT_241.in.json",
  "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
 ],
 "3991": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json",
  "0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"
 ],
 "3992": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "3993": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "4051": [
  "cl1332_mtr_nuplan_118\\primary_29a\\collect_29f\\disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
 ],
 "4052": [
  "cl1332_mtr_nuplan_118\\primary_29a\\collect_29f\\runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "4060": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "4063": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "4065": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/p06_reference_29h.txt",
  "274bc3a125a6daea55242b75c31f566ad20faba5fa41d1f043f7dadd91b2e22d"
 ],
 "4066": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/HANDOFF_P09_READER_29H.md",
  "55278e336c4f3dd5afd875bcea0c6453ae357195a8d39ebbaf64519b9e8ca7b9"
 ],
 "4067": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/CLAIMS_HANDOFF_P09_READER_29H.txt",
  "4be40d0c8f6d1ee20267680877de141e39b9ae9a2ab09d87951470b749fb16ff"
 ],
 "4068": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/reader29h.py",
  "bac5278d8caa5770d563a81625cbbef98409065d47560d1e38bdd4747e41bf0b"
 ],
 "4069": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/host29h.py",
  "0bf6f698d1a90ae9a98bcbaabf81fba9d3c8b8a84b5b97fbf747204305c82525"
 ],
 "4071": [
  "cl_mainline_coord_resume_20261226\\takeover\\P09_EDGE_29H.md",
  "2792a271956a46c8b41b7b295f8feb9308ae01b6515edaf221c438a307f46c92"
 ],
 "4072": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P09_EDGE_29H.txt",
  "854e13bf16a7fc10e205d2b060e54730d5ec7ffd39a2ff4fafab8f9172332cd6"
 ],
 "4076": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/records/first.txt",
  "84f4f8726be21bd3c6d2896f8808771f14a745313a9e7ba9cce08fb4a4e67096"
 ],
 "4077": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/cases29h.py",
  "6525a0a5fa91cb68822e094fa8f4979f7a56c60df33fe054ed3109953a61d7bc"
 ],
 "4082": [
  "cl1329_keyan11/primary_29a/p12_29h/PLAN_P12_29H.md",
  "bc9e3e59be7ca85f2e336230449ae90af9c644ca11c950bb18ba43755862110f"
 ],
 "4083": [
  "cl1329_keyan11/primary_29a/p12_29h/CLAIMS_PLAN_P12_29H.txt",
  "8f57ff6eda60dc18e8ca071e0056c3c69533d83afe4ae89411905ecfd9c7d301"
 ],
 "4085": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_ENGINEERING_29H.md",
  "4176bf7de0c20f7a80d0145254818634e39f1a99434f03888bb5631972f99248"
 ],
 "4086": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_ENGINEERING_29H.txt",
  "b0f080ca0eead49abb41d32875a8dbed6534533f775678aba845b0a631f508d0"
 ],
 "4087": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py",
  "bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5"
 ],
 "4102": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/HANDOFF_P06_29H.md",
  "8391e825fe5ee5c08d04870be3bf5fe4e6dbae7975d8bdfb1a748a4f5c03e01e"
 ],
 "4103": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/CLAIMS_HANDOFF_P06_29H.txt",
  "b4b8dddadba1433f52b5b6500f14758951acb8843e2199cec99e9631394c2c3d"
 ],
 "4104": [
  "cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\P06_ENV_29H.in.json",
  "0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd"
 ],
 "4105": [
  "cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\request_h_r2.py",
  "453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1"
 ],
 "4106": [
  "cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\parse_h.py",
  "a59483fb93a49cd89baad4aea0825158c3101b0cd84cb755a8030d0f6af59343"
 ],
 "4107": [
  "cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\records\\accept_h.txt",
  "c9f69e7ba7f37eeda058cc52e2493c886c2efd788152abf3a7d03954d5ed04ab"
 ],
 "4108": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/autobot_p12.py",
  "491c2e24c3e9db752ea0a43b7bd7742f17b64ae05486bab8bc7c12d9f9d5d365"
 ],
 "4110": [
  "cl1328_wf_origin/p12_29h/wf29h.py",
  "9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f"
 ],
 "4111": [
  "cl1328_wf_origin/p12_29h/wire29h.py",
  "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"
 ],
 "4113": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/HANDOFF_P09_READER_EDGE_29H.md",
  "08054aaa82d4016ade347477f1b8b5372eee163c7a69a72f8c9fcad0dfa110e7"
 ],
 "4114": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/CLAIMS_HANDOFF_P09_READER_EDGE_29H.txt",
  "9d5526e874d615053775e16abbbdd789dac06598996f8a1f820b8522cd6a8d4f"
 ],
 "4115": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/records/gate29h.txt",
  "465072fbbcc99b4505096086124143d78225ebac457c31034fff85e5d5c0d67a"
 ],
 "4117": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/records/cases29h.txt",
  "70e5d38b5f6d3eac41cf67103fa7156daa759df66343628743069d5b30942705"
 ],
 "4118": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/records/first.txt",
  "cca792f08299a1049e52e83e30392b6031c107727da1388676c7b1e58f034f16"
 ],
 "4119": [
  "cl1328_wf_origin/p12_29h/records/verify29h.txt",
  "56ffa0ce650ca0f95b100a2918cfe632f5a11ac93a2c73f3ee064f3c38d491d5"
 ],
 "4120": [
  "cl1328_wf_origin/p12_29h/verify29h.py",
  "7e9ed911a1dfd3af5336087fa1f6d2fe0dbc1c266a42a9feddf0721cf5f2e508"
 ],
 "4121": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/HANDOFF_AB_P12_29H.md",
  "2cfd093645709ea712a01cc58f413a453304985e6adfff5649adf2cbb6d1c98b"
 ],
 "4122": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/CLAIMS_HANDOFF_AB_P12_29H.txt",
  "3fd1b7a690d4869aaa653111c50e2deae0f973daa48e01d666f72fa91f2de55b"
 ],
 "4123": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/records/synthetic_first.txt",
  "9ef863c2d48adef94cedc97793e45a0496985bdb8a0671592f4b274876d3a8ac"
 ],
 "4124": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/check_autobot_p12.py",
  "3f5e0e6a047d78345762b58140f6de0f95f4f2cfaff3f18431a89897b665bcef"
 ],
 "4130": [
  "cl_mainline_coord_resume_20261226\\takeover\\p12_two_ports_29h.py",
  "cffd7a9e92316383dfb7456519e35ec0f94596c007874f6e4842f701b45ce085"
 ],
 "4131": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/p12_two_ports_29h.txt",
  "b7e76c6b83411bb5bb900ccfde3c80ef3853aa1a961e57d035e266fd175b5dab"
 ],
 "4132": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/p12_two_ports_plan_29h.txt",
  "3406bc95052f35ad7201735efd90d3f1724aebf456161623bc2673547b43e637"
 ],
 "4137": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/HANDOFF_P09_29H_r2.md",
  "e0c7387eef99f1c47164a2e4d378dccd0ce79939a0b9968af7960400760a3bd3"
 ],
 "4138": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/CLAIMS_HANDOFF_P09_29H_r2.txt",
  "04e77580edae4a19aac8811d626aee5892d97845b5fec0d3729ca7a9a42bc148"
 ],
 "4140": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/host29h.py",
  "6478df60a0acfb63f4cdda2688b15fa3dc74280b6646a1ad959599873016dc65"
 ],
 "4141": [
  "cl_mainline_coord_resume_20261226\\takeover\\pair_services_29h.py",
  "55f88327c7777a759120cf79f5dc9f1cd73ae869639faef64feca5b2bef3715a"
 ],
 "4142": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/pair_services_29h.txt",
  "962151cc1c9b0aca03cc480647cd2cc43005299fa1190af5acce26fcb87b4d69"
 ],
 "4143": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/plan_pair_services_29h.txt",
  "3cfc27b5c1f806a424d879fd82b8a86a881572c50075be07c676ae1daa34cc4f"
 ],
 "4144": [
  "cl1328_wf_origin/p12_29h/HANDOFF_WF_P12_29H.md",
  "4e9a3b2e10aba70da6918902a49cb1da5b92f86ca157db34df548ead2fff73e9"
 ],
 "4145": [
  "cl1328_wf_origin/p12_29h/CLAIMS_HANDOFF_WF_P12_29H.txt",
  "343d08c791681dd2617913f8dcdf6110200047c2d60bdba9f863ecbd4ff3f3c5"
 ],
 "4146": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_FIT_LINK_29H.md",
  "31c04314f3b7d64bf6bf32517b40895b7f9c410ede2aca680b3505fa00a63849"
 ],
 "4147": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_FIT_LINK_29H.txt",
  "1cfc15ff2cba76ad583f02a4daf9790060aba8d7acb46836a1aa065838a05d83"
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

for j in [4066,4071,4082,4085,4102,4113,4121,4137,4144,4146]:pair(j)
for doc,items in [(4102,[4104,4105,4106,4107]),(4144,[4110,4111,4119,4120]),(4121,[4108,4123,4124]),(4137,[4069,4077,4117]),(4066,[4068,4076]),(4113,[4087,4118])]:
    for z in items:
        check(f'{z} tied to {doc}',pins[str(z)][1] in v[doc],True)
ref=json.loads(v[4063]); env=json.loads(v[4104])
check('spec state',[env[k] for k in ('state','target','collector','independent_reviewer','transport','approval','slot','request_bytes')],['PC_REVIEW_ONLY','241',ref['custody_basis']['recipient'],'统筹',None,None,None,None])
check('environment binding',env['bindings'],{Path(pins[str(n)][0]).name:pins[str(n)][1] for n in (3991,3992,3852,4060,3993,4051,4052)})
check('station only unissued',env['scope'],json.loads(v[3991])['scope'])
d=env['branches']['disks']
a=env['branches']['runtime_observed']
check('first-phase limited',[d['parents'],d['control'],d['interval_s'],a['bundle'],a['interpreter'],a['deployment']],[json.loads(v[3852])['scope_only']['parents'],json.loads(v[4060])['spec_template']['control'],None,ref['bundle'],ref['python_path'],None])
for j in (4076,4107,4118,4119):check('result '+str(j),v[j].strip().splitlines()[-1],'RESULT: PASS')
check('P06 synthetic components',[any(s.startswith(k) and "'state': 'STRUCTURE_ONLY'" in s for s in v[4107].splitlines()) for k in ('H2 disk handoff','H3 software handoff')],[True,True])
check('P09 initial gate',v[4115].strip().splitlines()[-1],'SUMMARY bound=48 refusals=1')
check('P09 10 cases',sum(1 for s in v[4117].splitlines() if s.startswith('OK ')),10)
check('P09 writer',v[4117].strip().splitlines()[-1],'P09 WRITER 29H SYNTHETIC ONLY PASS')
check('P09 reader after commit', 'withdrawn observed authorization expected authorization' in v[4118],True)
check('P09 approved PC test only',all(pins[str(k)][1] in v[4141] for k in [4087,4140,4077]),True)
check('P09 4-way projection and interruption',[s.split(' expected=')[0] for s in v[4142].splitlines() if s.startswith('confirmed sequence')],["confirmed sequence observed= ['confirmed.primary', 'confirmed.prior', 'confirmed.forced', 'confirmed.bilateral']","confirmed sequence observed= []"])
check('P09 joint summary','INTEGRATION LOCAL ONLY PASS' in v[4142],True)
check('P12 local only',v[4131].strip().splitlines()[-1],'ACCEPTED_CHECK 21')
check('P12 local fail-closed',v[4131].count('single fold mismatch observed fold-pair expected fold-pair'),2)
print('No live station, data, permission or scoring evidence is claimed.')
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
