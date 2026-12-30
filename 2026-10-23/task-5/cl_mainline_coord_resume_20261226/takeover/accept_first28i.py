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
 "2": [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_AUX_28H_r2.md",
  "e387d046e643b515263bd5f7622bf96a6e66f66ab7a11a8e4fcb46eff3a6a899"
 ],
 "3": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_AUX_28H_r2.txt",
  "ea42cc7232e3e47aa08c3c6d1a2e7a554d946a6d51f19ed463fc371c7291db50"
 ],
 "4": [
  "cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r11.html",
  "42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42"
 ],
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
 "3100": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_aux_28i.json",
  "86636aace6cd0e95c5e64c4581c778e8724eac8490e4b810dfcf2b29fa299311"
 ],
 "3101": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_28I.md",
  "545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7"
 ],
 "3102": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_28I.txt",
  "6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c"
 ],
 "3103": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/receipts_28i_first.json",
  "533871208b29d46c0d099023fbe6014ead1532e37c8af6e309ac81462c3f9dac"
 ],
 "3104": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/originals_28i_first.json",
  "08681800e378716522a14a843243dda895ce8a82edb10c3c6630e0fc44a8df6a"
 ],
 "3105": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/status_pre_28i.json",
  "be1d51d12f6fbce015816e2362805ed32515c2f4933ab755dfdd3acc0811062a"
 ],
 "3106": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_NDP_AUX_READY_28I.md",
  "7c1410e17300cfabde4c678164fff8f34a7d092daf4fc5cc93b8f4e716926c01"
 ],
 "3107": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_NDP_AUX_READY_28I.txt",
  "fab75e66452b2accb85c7ccfc0ac0d1a1bb559961afb8d73d0ab7e3751621d2b"
 ],
 "3111": [
  "cl1328_wf_origin\\aux_parent_map28\\HANDOFF_A23_PC41_PARENT_MAP28.md",
  "e72aa7260d61f122e971da94a74c243f13359d4b291d7bb40feb349f59b0f4c4"
 ],
 "3112": [
  "cl1328_wf_origin\\aux_parent_map28\\CLAIMS_HANDOFF_A23_PC41_PARENT_MAP28.txt",
  "6158e2d73ae509ae70828d965a5d3843d9dd4712c66f87db263ed553b8cd2e40"
 ],
 "3114": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/aux_i_locator_e.json",
  "e070d87534fe9bbe6e9cab4a3f97e673c34adb12c786ea7a64c6910dc7e8303b"
 ],
 "3115": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A23_PARENT_28I.md",
  "fb7ba3bac196d94d2acd010229331db4dd71a3f8ff9b8b17236b5aecb3f12059"
 ],
 "3116": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A23_PARENT_28I.txt",
  "a4d9d1bbd4bb45ad551c3801b2fe5fe0034bacaad8efc52642ea643bdc28ce8f"
 ],
 "3120": [
  "cl1331_wf_nuplan_142/aux_28i/HANDOFF_NW_AUX_28I.md",
  "fc0b119010f41c7bbb6fc9f058cb8180b3baaea71e0b0a5ab85b26b906d60ac5"
 ],
 "3121": [
  "cl1331_wf_nuplan_142/aux_28i/CLAIMS_HANDOFF_NW_AUX_28I.txt",
  "ecc6c724932203b19dc0ecb55456db4abf7ac2451c18be0a7d204549914449e3"
 ],
 "3122": [
  "cl1331_wf_nuplan_142\\aux_28i\\records\\verify_28i.txt",
  "9ec9352cdd9b65555e084d61fce26c775256f6fc36ca1c63440008d0351ce10b"
 ],
 "3123": [
  "cl1331_wf_nuplan_142\\aux_28i\\nw_receipts.py",
  "45f756061cf1c8eb056d0f8bfdafad1290b16caf921daaa3a2f3ad7214acc5c6"
 ],
 "3124": [
  "cl1331_wf_nuplan_142\\aux_28i\\plan_28i.tsv",
  "80a4ad5a5c682645417f6a36b46749cac7d1cd7a81b099afdf42d118ecb640ff"
 ],
 "3130": [
  "cl1329_keyan11/aux_28i/HANDOFF_AUX_I.md",
  "5afef24b5a29abb6bb25f7730c3203d7fab1f8c1a0ac986c2a71339dc10a6479"
 ],
 "3131": [
  "cl1329_keyan11/aux_28i/CLAIMS_HANDOFF_AUX_I.txt",
  "45efb737a9262cf8b95aeb7c77241ba0fc62a7b1f1ae9826bf675caeb00b1e0f"
 ],
 "3132": [
  "cl1329_keyan11\\aux_28i\\records\\verify_i.txt",
  "7f42468237739b2167180be50415fccf9a016e51933e0b6831b68a52fe49866b"
 ],
 "3133": [
  "cl1329_keyan11\\aux_28i\\aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "3134": [
  "cl1329_keyan11\\aux_28i\\PLAN_AUX_I.md",
  "2ac7051c5b03c18ff8d2dbee9ca5e351b430672c6dc1dfcda0faaf42eab965e9"
 ],
 "3135": [
  "cl1329_keyan11\\aux_28i\\CLAIMS_PLAN_AUX_I.txt",
  "e8af02573be5e384d12d5b272c1c0a0079bcc554a76f588974f55730a3f71c80"
 ],
 "3140": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/aux_28i/manual_i.py",
  "33293410c491963eb8755889d01d9061af1015bbdf3ed10c4bd46db304dae7fb"
 ],
 "3141": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/aux_28i/records/check_i.txt",
  "54ccc5cb551d3f983baca80b72b046592844fc8a3b168eba662020e81d3e6d89"
 ],
 "3142": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/aux_28i/PLAN_PAIRING_28I.md",
  "99f57056ae617d63c7140ec667ae7a6784a3d2fa4a44f65b39973bd8e7da76c6"
 ],
 "3143": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/aux_28i/CLAIMS_PLAN_PAIRING_28I.txt",
  "f807f7c200acb3019d5f34fbd3c462a4603b6c1cbfc6ce69754779b2c950d751"
 ],
 "3144": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/aux_28i/paired_i.py",
  "573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4"
 ],
 "3145": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/aux_28i/check_i.py",
  "e34323237f07fe4f5c6e5ae8ca790fd9fe240f3e3d20a4e01139fc165e9d4efa"
 ],
 "3146": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\segments.py",
  "2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09"
 ],
 "3150": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PAIRING_AND_KEY_28I_R2.md",
  "51a33c3dcd6e2d7031215df697a885a1aad270d94292f06e1f76c10a806d5746"
 ],
 "3151": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PAIRING_AND_KEY_28I_R2.txt",
  "00e8f56a17aa680fb45d52da075b522e43e70ad300896c1cfcdca9ea49e02c65"
 ],
 "3160": [
  "cl1328_wf_origin\\aux_28i\\accept28i.py",
  "c2bf66b3cdbc2f7da8a3b7bb35ba62bdf3bbfe76b90d770480f982f398c4b333"
 ],
 "3161": [
  "cl1328_wf_origin\\aux_28i\\consume28i.py",
  "7f794ab5ccfbacbb79ca403f575b9524d3c91be4a1658856c7c66f40676cd9e2"
 ],
 "3162": [
  "cl1328_wf_origin\\aux_28i\\PLAN_W05_28I.txt",
  "f58a788c3a21d52c5f1f99b82691c22712ad2a76d9f782c921da7d3a1840c070"
 ],
 "3163": [
  "cl1328_wf_origin\\aux_28i\\records/accept28i.txt",
  "07e5f185e34ba315437cb98c221554bc100954abca627b696a5f8deb5eb27903"
 ],
 "3164": [
  "cl1328_wf_origin/aux_aw2_pc28/aw2_keys.py",
  "d91fb670546d28cfce0341df2c1b45c74b8119dd40172b2f5c3cd4e39ddecfca"
 ],
 "3165": [
  "cl1328_wf_origin/aux_w05_index28/window_index.py",
  "e082079e714dc5f346e9460a1e7341c42a3a4ff4a84223e66fd9ec6dc9a55e9a"
 ],
 "3166": [
  "cl1328_wf_origin/aux_W05_28h/symbolic_w05.py",
  "7b8e5b4a62cda53dd27e8445420e6a1fe927aafddb2b0df95cf7a4b74d296e3e"
 ],
 "3167": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_W05_INDEPENDENT_28I.md",
  "d790faffb43820804b08ca84031d4d4bcf6ab06b6d3f96d8ed031efd2641f4ca"
 ],
 "3168": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_W05_INDEPENDENT_28I.txt",
  "c6f54e1e48b0f40ec681170263818ff341ad309f0faee6ff0b5b17295ba97e8e"
 ],
 "3170": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_28i/HANDOFF_DENSE_28I.md",
  "a909bb30ea952c19c00ef5efbea0d475a7f4239a3399312cd131a0465bb73123"
 ],
 "3171": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_28i/CLAIMS_HANDOFF_DENSE_28I.txt",
  "01acf3a84d56deb0395be951b03f08ae95b4d403b01b773096c7480d268e257f"
 ],
 "3172": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_28i/records/functional.post",
  "1bd356cae6ba75a03731cdc1989e8ecef7a5974d8a27d78b1f367c2c2647382f"
 ],
 "3173": [
  "cl1332_mtr_nuplan_118/aux_28i/PLAN_NM10_28I.md",
  "354d5ed58930e307352fee08fafc5b6d12f0eae6ae8d41f44024bf8c2ae8485c"
 ],
 "3174": [
  "cl1332_mtr_nuplan_118/aux_28i/CLAIMS_PLAN_NM10_28I.txt",
  "642c7e9208e3deae7311c6d81fc0c4756ae35b3430c0fb3a80f407278863aa17"
 ],
 "3175": [
  "cl1332_mtr_nuplan_118/aux_28i/accept_i.py",
  "88a9778c5a11a330aa9f685eaf0ef25fbcd4c47f6941236c2d4273576d326180"
 ],
 "3176": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_28I_CITATIONS_ONLY.md",
  "611f5782336294b54941cc6f7b8ea7cce982d8dcf1ff33e5ad7dadbd21d04693"
 ],
 "3177": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_28I_CITATIONS_ONLY.txt",
  "0d3021432699dc0a3e85ee2ca7abc6d5f3a31ef2bf562a852070d8055abc71ab"
 ],
 "3180": [
  "cl_mainline_coord_resume_20261226/takeover/ndp_ready_28i/HANDOFF_NDP_READY_28I.md",
  "898ae8c5b5ff60459359da71f6810d8bf1d4366aae65a05175bfa461130fbbce"
 ],
 "3181": [
  "cl_mainline_coord_resume_20261226/takeover/ndp_ready_28i/CLAIMS_HANDOFF_NDP_READY_28I.txt",
  "56e8f10f6aae39c844734d9ec69865af51fffbd3d98fd9270d488c1d537214e4"
 ],
 "3182": [
  "cl_mainline_coord_resume_20261226\\takeover\\ndp_ready_28i\\records\\run.txt",
  "3da5d4d44c472401f994b5010ae3a2d951c63c72baf9ac794a4bb7a2de1925aa"
 ],
 "3183": [
  "cl_mainline_coord_resume_20261226\\takeover\\ndp_ready_28i\\records\\examples.txt",
  "7a8f473e5d35a9158531259f6e4acb32bd15bc9e425b379930eb4d4ad05cff8d"
 ],
 "3184": [
  "cl_mainline_coord_resume_20261226\\takeover\\ndp_ready_28i\\ready.py",
  "8c6b591ef95ccbb239e68608876cd70e4fe3abc4361ae85b5ae61b07c5f0990a"
 ],
 "3190": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_28i/HANDOFF_DENSE_28I_r2.md",
  "b7da1bf97d3674cebbf0d378a7dcae69f8ceb15a46dd206b9b633c5633934738"
 ],
 "3191": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_28i/CLAIMS_HANDOFF_DENSE_28I_r2.txt",
  "6b04ea54b25573e1859e3c5a625b135bbc98ee99a0be8e5b2691f9ff4a3023ce"
 ],
 "3192": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_28i\\spend_i.py",
  "a36d531ef16a46d79b6456e82a1329dc57b6511cf95de1f37cef5f9714cf77cf"
 ],
 "3193": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_28i\\records\\links_i.tsv",
  "88ed03deea94b28a5da44136049017827ba90a78e97ceee25afc8a8589c1d517"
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

for j in [2,3101,3106,3111,3115,3120,3130,3134,3142,3150,3167,3176,3180,3190]:pair(j)

for i in (3103,3104):
    q=json.loads(v[i]);check("roles",len(q),6)
    for label,r in q.items():
        for key in ('turnId','threadId'):check(label+' '+key, r[key], r['sent'][key])
        check('role state '+label, r['status'], 'inProgress' if i==3103 else 'completed')
        check('reply '+label, bool(r['admin'].strip()),True)
        if i==3103:check('start '+label,r['events']>0,True)
check('pre',sorted(x['status']['type'] for x in json.loads(v[3105]).values()),['idle']*6)
for i in (3123,3133,3140,3144,3160,3161,3184,3192):ast.parse(v[i])
for i,j in [(3120,3122),(3130,3132),(3180,3183),(3190,3172)]:
    check('bound evidence',pins[str(j)][1] in v[i],True)
check('NW',v[3122].strip().splitlines()[-1],'PASS 59 checks, 38 planned rejections')
check('4 groups',[len(re.findall('^'+n+' .* observed .* expected ',v[3132],re.M)) for n in ['24','25','26','27']],[6,17,9,10])
check('four exit',v[3132].strip().splitlines()[-1],'exit observed 0 expected 0')
for i in (3182,3183): check('NDP status',v[i].strip().splitlines()[-1],'FINISHED checks 179')
check('NDP ordered sample',[int(m) for m in re.findall(r'(?m)^(\d+)\s',v[3183])],list(range(1,180)))
for i,j in [(3171,24),(3174,13)]:
    check('refuse',v[i].strip().splitlines()[-1],'RESULT: REFUSE')
    check('single flag','flags: 1\nline '+str(j)+': expectation without claim tag:' in v[i],True)
import itertools
check('Dense differences',[i+1 for i,(a,b) in enumerate(itertools.zip_longest(v[3170].splitlines(),v[3190].splitlines())) if a!=b],[24])
for t in ("rival outcomes observed= ['TOY_T3_ACCEPTED', 'spent']", "new process consumed? observed= spent", "late.review observed= held", "exit7.review observed= held","exit observed=0 expected=0"):check(t,t in v[3172],True)
def tup(k,field):
    return ast.literal_eval(next(u.value for u in ast.parse(v[k]).body if isinstance(u,ast.Assign) and u.targets[0].id==field))
ls=tup(3140,'LAYER')
for sample,mid,high in [('A',[2,3,7,9],[4,5,8]),('B',[2,7,9],[4,4,8])]:
    ix=list(range(10)) if sample=='A' else tup(3140,'B')
    check(sample+' mid',[j for j in ix if 3<=ls[j]<=6],mid)
    check(sample+' high',[j for j in ix if 7<=ls[j]<=9],high)
check('manual conflict','"v3_v6":dict(cell(3,' in v[3140],True)
check('first stop',"v3_v6 observed= {'n': 4," in v[3141],True)
check('WF position',list(itertools.product(range(1,32),range(5)))[128],(26,3))
check('WF plan','槽27重复3' in v[3162],True)
check('first stop WF',v[3163].strip().endswith('HOLD'),True)

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
