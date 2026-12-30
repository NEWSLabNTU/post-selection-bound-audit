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
  "1091": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_PC_28H.md",
    "12ccc770847bee68cf10895cfe640ada4fecc2ac04e910269b4cac6ec7c8cfd8"
  ],
  "1093": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_RANGE_AND_SOURCES_28H.md",
    "b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b"
  ],
  "2100": [
    "cl1329_keyan11\\range_a04_28h\\HANDOFF_ROUTE_H.md",
    "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
  ],
  "2101": [
    "cl1329_keyan11\\range_a04_28h\\CLAIMS_HANDOFF_ROUTE_H.txt",
    "b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c"
  ],
  "2102": [
    "cl1329_keyan11\\range_a04_28h\\route_h.py",
    "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
  ],
  "2103": [
    "cl1329_keyan11\\range_a04_28h\\adapt_h.py",
    "1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206"
  ],
  "2104": [
    "cl1329_keyan11\\range_a04_28h\\verify_h.py",
    "21be042f54c473e92cce77a670351821134c760adca0ec0552a9ca8c465c212a"
  ],
  "2105": [
    "cl1329_keyan11\\range_a04_28h\\PLAN_ROUTE_H.md",
    "a1928e1d6b534a01edf004f252d1ba2a2451cc6575f4f0b04aba9fb01b8bfaab"
  ],
  "2106": [
    "cl1329_keyan11\\range_a04_28h\\CLAIMS_PLAN_ROUTE_H.txt",
    "da1057da534c40b13aa883a80dd4b06509042cb6e7f66e806068e01c8f00b501"
  ],
  "2107": [
    "cl1329_keyan11\\range_a04_28h\\run_h.py",
    "41638793e50af94cd9345eb58c51db7e9c8c7ad40e4f0f9865843a9720dcfa6f"
  ],
  "2108": [
    "cl1329_keyan11\\range_a04_28h\\records\\run_h.txt",
    "5ae18ea299c77a765745687ba435d5897c1eda16d4e8cd166707f0b951b5daca"
  ],
  "2109": [
    "cl1329_keyan11\\range_a04_28h\\records\\audit_h.txt",
    "3931e39ad0fd9f894afc850600082fb98c05107fb52193c14898a67462c143de"
  ],
  "2200": [
    "cl1331_wf_nuplan_142\\range_a04_28h\\HANDOFF_NW_A04_28H.md",
    "32ca4d46569749e6c93d8904412f723bafc20dc621be7600b4ed0c750e00c837"
  ],
  "2201": [
    "cl1331_wf_nuplan_142\\range_a04_28h\\CLAIMS_HANDOFF_NW_A04_28H.txt",
    "3518990535b7b69e121418a6ffb3cfb5d52423b3870755370628ac6c3b136a1b"
  ],
  "2202": [
    "cl1331_wf_nuplan_142\\range_a04_28h\\nw28h.py",
    "e8aa04a768156abd9a469680e262db57670abe0f7e74d5f87a269b2338afd5cc"
  ],
  "2203": [
    "cl1331_wf_nuplan_142\\range_a04_28h\\check_nw28h.py",
    "a8072dee7bc7ad660ee17169d3d786f2b699191204c7f7b5c162dead86de7210"
  ],
  "2204": [
    "cl1331_wf_nuplan_142\\range_a04_28h\\plan_nw28h.tsv",
    "471b7832f91a672437d896e90307b0303a5c76d6a355f89813d9bb1e91984125"
  ],
  "2205": [
    "cl1331_wf_nuplan_142\\range_a04_28h\\records\\accept_nw28h.txt",
    "f8b7d82da6c84fa0efd915fba4523cd708b821f0dfad12734b080f38bacd4509"
  ],
  "2206": [
    "cl1331_wf_nuplan_142\\range_a04_28h\\records\\location_first.txt",
    "89f12dddb2a83a8d5a3a8bf13dd5d70fa90f347bff951373bdd3358e87019444"
  ],
  "2207": [
    "cl1331_wf_nuplan_142\\range_a04_28h\\records\\location_raw.txt",
    "855297d6dfc4e487c3394dbbef8253d7bd7d851625685e41676865518767351a"
  ],
  "2208": [
    "cl1331_wf_nuplan_142\\range_a04_28h\\records\\location_change.diff",
    "0b4b2dd7d419839aa17e1713890c56c026bf59af90ec3281e71f156b559b74d7"
  ],
  "2209": [
    "cl1331_wf_nuplan_142\\range_a04_28h\\records\\location_e1.txt",
    "5d4d2f16020f142f95339b7c3087d4eb95ea81342a0b1c6eeb4672fc32a58abe"
  ],
  "2210": [
    "cl1331_wf_nuplan_142\\range_a04_28h\\records\\scan_nw28h.txt",
    "c2cedb9e4eb905a51eb59861eecdb60268517eff3c523e5686b825622d77efd2"
  ],
  "2300": [
    "cl1328_wf_origin\\range_a04_28h\\HANDOFF_A04_WF_WOMD_28H.md",
    "bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b"
  ],
  "2301": [
    "cl1328_wf_origin\\range_a04_28h\\CLAIMS_HANDOFF_A04_WF_WOMD_28H.txt",
    "b087b805256f6a842501a7e54a4f72ca1602091e99f11da47c639884e68d5f12"
  ],
  "2302": [
    "cl1328_wf_origin\\range_a04_28h\\wf_a04_28h.py",
    "4cdf17be269ff2457666b994b8e5a7ca7834b8198acef014954156e3931b6526"
  ],
  "2303": [
    "cl1328_wf_origin\\range_a04_28h\\accept28h.py",
    "da44434bceb6edf618bf531edf022725c51395e538206dc11b6982a262f151db"
  ],
  "2304": [
    "cl1328_wf_origin\\range_a04_28h\\PLAN_A04_WF_28H.md",
    "2d78c2f53b225ff085f84eb2d07dea6c193f86f17345e5e18de0fcc996f73d28"
  ],
  "2305": [
    "cl1328_wf_origin\\range_a04_28h\\records\\accept28h.txt",
    "65c8d9533348d0019125effb3decfeac498d4f65f5245446f9e3d90d48baf11e"
  ],
  "2306": [
    "cl1328_wf_origin\\range_a04_28h\\records\\outer.txt",
    "2b8909b32503f49f2f37e4ae5348f683beb7d2a5da1343d2e44b9252d0299c9f"
  ],
  "2307": [
    "cl1328_wf_origin\\range_a04_28h\\records\\audit28h.txt",
    "a1d10cd5ac1c933869426684ec6bce69864c425e6a988bddbc2dad31d586a048"
  ],
  "2400": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\HANDOFF_W10_PORT_28H.md",
    "0a26731a18b69ba1b540d4f02200587323366dd3c012e42bf5675e84c641af4c"
  ],
  "2401": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\CLAIMS_HANDOFF_W10_PORT_28H.txt",
    "a1a66254a10620f65ddd7bad2ea10a144675fa32c30d2f61b25a73a735568bd3"
  ],
  "2402": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\route10.py",
    "c5eebc09487dbfbea37bb8473b4559d1043c8d4d67edea7f0c4e43985bafe5f9"
  ],
  "2403": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\check10.py",
    "7e2fc1cde8bcbf5aa44909b71ca88960a0267d098ab177d28c9adccfe00e3b0d"
  ],
  "2404": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\manual10.json",
    "4d64db1c3c67898b004b06fe1a3e1274e280275849964b953ac6d148b3c6c4a2"
  ],
  "2405": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\route10.plan",
    "6f5badb07e359809e04098f6d04d5622ab521520782882617ee3d84e3e4aa0c5"
  ],
  "2406": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\records\\route.post",
    "b859ae0d9f95261c693424a26f9a6d6702a0462bca65fcdc62ab9c179370a5a4"
  ],
  "2407": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\records\\audit.post",
    "3d6bffd1ff3e48f8a65ab06d99adc8d871d0afb1d5b9a2e1b9a7d60a64ebfa72"
  ],
  "2408": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\records\\diagnostic.post",
    "3d86d5d28c87839683092fcd6ab8b117c2424734a5905f14e54671578838cb2d"
  ],
  "2409": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\records\\reason_E.txt",
    "18674b998e3bf0057dc5bcdfdcfb2267ab83d8722b8959263014a39f0fb9b2fd"
  ],
  "2410": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\records\\change_E.diff",
    "cdf94e781a45b7b66f98e7ca6ed29342b9e13dd05933983c678d1373ea3376dc"
  ],
  "2411": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\records\\classify.post",
    "e6262e32a6fb6e805f19889ddf2b94edfee2effe34d7349d34c47e92935a7835"
  ],
  "2500": [
    "cl1332_mtr_nuplan_118\\range_a04_28h\\HANDOFF_NM_A04_28H.md",
    "657ba6e3fe52fb624e9f55669cd15e4f461a09d65eafe79aec1c7a32c795d54f"
  ],
  "2501": [
    "cl1332_mtr_nuplan_118\\range_a04_28h\\CLAIMS_HANDOFF_NM_A04_28H.txt",
    "f192fd39d606b3aadb1eb6fe98d47084a9f6e61fa8b51bbe42cc7c06dc54f630"
  ],
  "2502": [
    "cl1332_mtr_nuplan_118\\range_a04_28h\\nm28h.py",
    "77cc4168d05914e628e412172f48a3144bd5860008f6aa9b5b075e0eb96c708a"
  ],
  "2503": [
    "cl1332_mtr_nuplan_118\\range_a04_28h\\cases_nm28h.py",
    "6b7754cff3b95115b34f4b56dd8fc81f3a5d651995fbb20c493ab79c246224ad"
  ],
  "2504": [
    "cl1332_mtr_nuplan_118\\range_a04_28h\\verify_nm28h.py",
    "8132a2a5659f67a348c9fbeef6c000cd0814b6a101c9a444e225821fccb56f08"
  ],
  "2505": [
    "cl1332_mtr_nuplan_118\\range_a04_28h\\run_nm28h.py",
    "4408d52911745aec2e2912893a8c817ff59e45e14e44c213d3a11e426d1e5e3a"
  ],
  "2506": [
    "cl1332_mtr_nuplan_118\\range_a04_28h\\PLAN_NM_A04_28H.md",
    "24bd5f3713e6078d242af94c99c7f2565aa24cd1e62a4ce760a01478a609399d"
  ],
  "2507": [
    "cl1332_mtr_nuplan_118\\range_a04_28h\\CLAIMS_PLAN_NM_A04_28H.txt",
    "e91fc9154116a59622b32036d5bd4c1e3279702490bd147dcb553299b638c06d"
  ],
  "2508": [
    "cl1332_mtr_nuplan_118\\range_a04_28h\\records\\accept_nm28h.txt",
    "a1fb35f3c52dfd5b6a9a4df428163a5da60815d937666c809d0dbabb950f254e"
  ],
  "2509": [
    "cl1332_mtr_nuplan_118\\range_a04_28h\\records\\scan_nm28h.txt",
    "6faf71ffd418bfc74b82d5936080fc28aaf3eb36c8f48f740f96f03910a5760a"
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


for i in (2100,2200,2300,2400,2500):
    pair(i)
    check('dispatch '+str(i),pins['1091' if i==2400 else '1093'][1] in v[i],True)
    check('no flags '+str(i),'flags: 0' in v[i+1],True)
for i in (2105,2506):pair(i)
def counts(i,s,n):
    check(str(i)+' '+s,v[i].count(s),n)
def has(i,s):check(str(i)+' '+s,s in v[i],True)
def tail(i,x):check('tail '+str(i),v[i].strip().splitlines()[-1],x)
def repeated(i,sep,sp):
    pairs=[]
    for line in v[i].splitlines():
        if sep not in line:continue
        a,b=line.split(sep,1)[1].split(sp,1)
        pairs.append(a.strip()==b.strip())
    check(str(i)+' observed matches literal',all(pairs),True)
    return len(pairs)
for s in ('ADAPTERS PASS','ROUTING PASS','case exit observed 0 expected 0','no dev A32 observed route expected route','different order observed scope expected scope','intersection observed route expected route'):has(2108,s)
for model in ('AutoBot','NDPNet'):
    counts(2108,model+' distinct projections observed (24, 120, ()) expected (24, 120, ())',1)
counts(2108,"qualification gap observed (6, 18, ('legal_basis',))",2)
for i in (2108,2109):tail(i,'exit observed 0 expected 0')
check('NW 6 identity + 9 positive + 28 negative',repeated(2205,' observed= ',' expected= '),6+9+28)
tail(2205,'PASS checks 43 local fictional fields only')
has(2206,'handover_digest.py')
has(2209,'cl834_reviewer_dispatch_conflict_check')
has(2210,'END 23 commands 8 edits')
has(2306,'Codex A04 shell exit 0')
tail(2305,'RESULT: PASS')
tail(2307,'RESULT: PASS')
counts(2305,' MATCH',41)
has(2305,'observed (0, 1, 2, 2) MATCH')
counts(2305,"observed ('MissingEvidence',",5)
counts(2305,"observed ('ValueError',",16)
for s in ('alpha','beta','gamma'):has(2406,"toy:"+s+" observed= ('TOY_ROUTE_ONLY', 1)")
counts(2406,'sizes observed= (992, 992) expected= (992, 992)',3)
counts(2406,'all local observed= True expected= True',3)
counts(2406,'all joint observed= True expected= True',3)
cases=v[2406].splitlines()[37:64]
check('W10 distinct faults',len(set(z.split(' observed= ')[0] for z in cases)),27)
a=[z.split(' observed= ')[1].split(' expected= ') for z in cases]
check('W10 hand table agreement',all(x==y for x,y in a),True)
check('callback count for all 27', [ast.literal_eval(x)[1] for x,y in a],[0,1]+[0]*25)
has(2406,"ack_locked observed= ('spent', 0)")
has(2406,'ROUTE10_COMPLETE')
has(2406,'exit observed=0 expected=0')
has(2407,'exit observed=1 expected=0')
for s in ('needed = set(SEEDS)','needed.remove(g.seed)','remaining = {(s, m, i)','remaining.remove(key)'):has(2408,s)
counts(2411,'in-memory set operation',2)
has(2411,'exit observed=0 expected=0')
tail(2508,'RESULT: PASS')
c=[s for s in v[2508].splitlines() if s.startswith('single change ')]
check('NM distinct single changes',len(set(s.split(' observed ')[0] for s in c)),35)
check('NM change results',all(s.split(' observed ')[1].split(' expected ')[0]==s.split(' expected ')[1] for s in c),True)
check('NM five groups',sorted(set(re.findall(r'^P(\d+) ',v[2508],re.M))),list('12345'))
for i in (2502,2503,2504,2505,2506,2507):
    for where in ("before ","after "):
        check("NM "+where+str(i),sum(x.startswith(where) and pins[str(i)][1] in x for x in v[2508].splitlines()),1)
check('post',sha(script.read_bytes()),sys.argv[1])
