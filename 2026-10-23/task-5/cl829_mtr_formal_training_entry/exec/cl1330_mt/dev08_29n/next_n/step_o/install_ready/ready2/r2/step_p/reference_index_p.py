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

import re
pins={"1":["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_CONTACT_29P.md","dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"],"2":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_CONTACT_29P.txt","1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a"],"4":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"6":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\HANDOFF_DEV08_LINKS_R2.md","bbada27ffb1669547167c12f5701066d3836c1765a66992cac3559c26d4bbef0"],"7":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\CLAIMS_HANDOFF_DEV08_LINKS_R2.txt","a66fcfaf96ec597e09063ad93dd743bdd0eb93a2658ebe916201184bb638e071"],"9":["cl_mainline_coord_resume_20261226\\takeover\\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md","6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"],"10":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt","0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"],"82":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_REQUEST.tsv","af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba"],"148":["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\HANDOFF_08_N.md","0af554d955fcbc1cf57b692d44eba1cfd9fa62173dfafe88696aeb8973ec1136"],"199":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\boundary08.py","7547714bda514aeec5b6dbb277b37490e1dd44648a5dbab1da017872ecebb902"],"201":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\dev08_entry.py","971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c"],"204":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\mtr_binding.py","af875d0eab5f22258b2bd0a464eaabccd47ca4a0cceda302dcd2d63ba3231447"],"207":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\preconditions.py","f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"],"208":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\scoring_entries.py","8358608423e3acfeaaadfcb3f33a6c44dc80c481300e9770d7cb2d44d1a5ceca"],"275":["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\current_o.py","99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"],"277":["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\records\\ORIGIN_REQUEST_N.json","4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"],"280":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\rehearse_mtr.py","f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7"],"304":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\join_once.py","ef462df9f0c33371fdc6c2132cfb23183779571635b040cf2c5c0a6fb454e5a4"],"501":["cl_mainline_coord_resume_20261226\\takeover\\MTR_NUPLAN_EXISTING_A_29P.md","bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0"],"502":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt","f5924e2157363952b2d8d7532379c6e13bb9c0bba1fb47d76f360145de7b0e8d"],"524":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\PLAN_29P.md","7e119b4483c7021e4f41f38eafd82682a0ba088f09022129cea511a4f2c202ee"],"525":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\CLAIMS_PLAN_29P.txt","00a08f9c87f4d9e63aaab42b27264cae8762bec339fd342a1782efdd00650952"],"533":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\STOP_29P.md","3f681c9d722ed749dc266148bc9f54ef60fda4d2a947fc81238e3ddb52d9b817"],"534":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\CLAIMS_STOP_29P.txt","410f84c3542965ee11f85e908329194f4358b1e758b36d3955ced2536f508b4a"],"540":["cl131_post_seed2_tools\\REPORT_CL131_A.md","5b368db303f6a3fc924ad686d847139c6dad8c2a6bfe45aba3db78cf2704d8e8"],"541":["cl131_post_seed2_tools\\REPORT_CL131_B.md","6d360c30cc83ca3164f84c89330e1735f4bc5cd3f71c564a0ac4d2ef06e5986b"],"542":["cl131_post_seed2_tools\\SHA256SUMS_CL131_B.txt","4a24c4bf8e427a78bc1ea89b47e1873968ffbc0637176d2f4e41b189ecda3007"],"545":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\records\\origin_sources_p.txt","3da4a71a983d26e82c73506c1553766f913e68c6728a4c90b23322dd1cfed4a1"],"547":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\records\\map_usage_p.txt","bd96cbf443864a9d38fe08f1d322442c259ad511a2eca1d280e98b8ae4579a2f"],"5820":["cl131_post_seed2_tools\\SHA256SUMS_CL131_A.txt","ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"],"5832":["cl_mainline_coord_resume_20261226\\takeover\\records\\bind131_29n.txt","6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"],"5878":["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_BIND_AND_PREP_29N.md","74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"]}
self_check()
def lines(i):return read(i).decode('utf-8-sig').splitlines()
receipt=lines(2)
eq('order receipt end',receipt[-1],'RESULT: PASS')
eq('order filled',[l for l in receipt if l.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+pins['1'][1]])
order=lines(1)
for n,l in enumerate(order,1):
    if l.startswith(('3. MTR','不得接站')):print('C1 L%d'%n,l)
eq('release named in correction',sha(Path(pins['4'][0]).read_bytes()),pins['4'][1])
for i in (524,525,533,534):
    raw=lines(i)
    for n,l in enumerate(raw,1):
        if i in (525,534) and l.startswith(('flags:','claim ','RESULT:','C13 REFUSED','C14 REFUSED','line 7:','line 9:','C410 sha ')):
            print('C%d L%d'%(i,n),l)
for i in (6,7,9,10,501,502,5878,5832,277,275,304,82,148,540,541,542,5820):
    rows=lines(i)
    found=[(n,re.findall(r'(?i)(?:CL133\b|SHA256SUMS_CL131_[AB]\.txt|cl131_post_seed2_tools|cache_build\.py|deploy(?:_241|_b8)?\.tar|b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3)',l))
           for n,l in enumerate(rows,1)]
    print('C%d named administrative references'%i,[(n,k) for n,k in found if k])
for i,reg in [(545,r'^C(?:582[123]|41[01234]) import .*from \.|^C410 defines read_manifest|^C(22|172|202).*read_manifest'),
              (547,r'^C(?:23|170|198|5823) (?:call|class|method).*?(?:Reader|super|H5Truth|CB\.)|^(?:A |B |manifest item|report [AB] bytes)'),
              (201,r'^(?:def (?:scope|observed_mapping|prerequisites|pre_match|observed_match|metadata_only)|\s*(?:versions\.update|refs =|actual = |ordered = |require\(type\(registered_count|ev\.append|ids = \[list))'),
              (199,r'^\s*(?:def (?:match|mapping|entry)|insist\(req)'),
              (204,r'^PLAN_SHA'),(207,r'^def window_set_sha256|^ *return digest\(canonical\(list'),
              (280,r'^\s*(?:groups\[meta|prov = |require\(lookup|require\(file_sha\(prov)'),
              (208,r'^(?:def (?:run|checked_dev08)|\s*(?:a1 =|groups =|observe08.match|require\(asm|require\(set\(groups|result, count = gate))'),
              (304,r'^(?:def (?:enter_once|project|origin_release)|\s*(?:exact\(signature|exact\(source\[\x27C1|signature=fields|support=fields|ordinal=fields|return loaded))'),
              (275,r'^(?:def review|.*(?:gate_source|reviewed_before_entry|binding=sha|history=))')]:
    for n,l in enumerate(lines(i),1):
        if re.search(reg,l): print('C%d L%d'%(i,n),l[:255])
self_check()
print('END ADMINISTRATIVE LOCATORS ONLY')
