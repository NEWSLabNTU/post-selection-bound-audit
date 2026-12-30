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
  "1006": [
    "cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r9.html",
    "3928872306a1989146d9fa10b9e4c9706ca6e8439206d4b2ddcbd133638087da"
  ],
  "1091": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_PC_28H.md",
    "12ccc770847bee68cf10895cfe640ada4fecc2ac04e910269b4cac6ec7c8cfd8"
  ],
  "1093": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_RANGE_AND_SOURCES_28H.md",
    "b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b"
  ],
  "1942": [
    "cl_mainline_coord_resume_20261226\\takeover\\check_edges_28h.py",
    "e0ba6ba65efc06420d09cbc992b8b3dace226b438f54358379b33de12b633440"
  ],
  "1943": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\check_edges_28h.txt",
    "108f19679ad08252715661b7e5bfea14223058b665183e927c1275662090ec03"
  ],
  "1957": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_WF_REUSE_CHECK_28H.md",
    "939060db4a485286a4241ec54a93eb88ca79cc7aba351748e720f4d2881fcc18"
  ],
  "2000": [
    "cl1328_wf_origin\\aux_W05_28h\\HANDOFF_W05_28H.md",
    "1030b60a7e49afbce8d65cc49fc31adc489746085c485212942cdfe7a25b3e2d"
  ],
  "2001": [
    "cl1328_wf_origin\\aux_W05_28h\\CLAIMS_HANDOFF_W05_28H.txt",
    "39160c24789138b1ba96a56599c6cfc052d3e2e0217f70ab719e79813257fe42"
  ],
  "2027": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\intake_w05_28h.txt",
    "bf5f0ae661179caf2f548ea5aa2943ea224020fc18cfd7ab4b39731a26a8ca1a"
  ],
  "2100": [
    "cl1329_keyan11\\range_a04_28h\\HANDOFF_ROUTE_H.md",
    "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
  ],
  "2200": [
    "cl1331_wf_nuplan_142\\range_a04_28h\\HANDOFF_NW_A04_28H.md",
    "32ca4d46569749e6c93d8904412f723bafc20dc621be7600b4ed0c750e00c837"
  ],
  "2300": [
    "cl1328_wf_origin\\range_a04_28h\\HANDOFF_A04_WF_WOMD_28H.md",
    "bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b"
  ],
  "2400": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\HANDOFF_W10_PORT_28H.md",
    "0a26731a18b69ba1b540d4f02200587323366dd3c012e42bf5675e84c641af4c"
  ],
  "2401": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\CLAIMS_HANDOFF_W10_PORT_28H.txt",
    "a1a66254a10620f65ddd7bad2ea10a144675fa32c30d2f61b25a73a735568bd3"
  ],
  "2500": [
    "cl1332_mtr_nuplan_118\\range_a04_28h\\HANDOFF_NM_A04_28H.md",
    "657ba6e3fe52fb624e9f55669cd15e4f461a09d65eafe79aec1c7a32c795d54f"
  ],
  "2511": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\check_first_batch_28h.txt",
    "bc93b40ad9b99db19e65358929ed1f8a0f7146faa01eb8b931aaa974f02d7c2f"
  ],
  "2600": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28h\\HANDOFF_DENSE_PORT_28H.md",
    "ac4096d403be29d16357b3bddac7b416ea63f8d14e180ec36e88410254277b6a"
  ],
  "2612": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\intake_dense_28h.txt",
    "a9aa4dc8fa6cbe231ca02d267e320d1f650b57a97305d1b8d6b7f3200ac4053e"
  ],
  "2700": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\DELIVERY_MTR_WOMD_28H.md",
    "debcfc3341bab79e99ec08cd47b7ba707f3366bf44f931ca4e5826b111966e11"
  ],
  "2702": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\w21_sources_28h.tsv",
    "d39500f64d4a2b252948ec89e93def77a4ff9165e5a0c01d205b128c403a416f"
  ],
  "2703": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\a03_sources_28h.tsv",
    "38a99b13cb321ce0f512b129da59e695dd7f6bc28a82f60609cf8b86999db503"
  ],
  "2719": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\intake_mtr_28h.txt",
    "16600f12a7a35bb9353a1c6060b725ac7ec4ee8f2ee2f3e3afcc29d13de74f57"
  ],
  "2900": [
    "cl1329_keyan11\\range_a04_28h_wf\\HANDOFF_WF_ROUTE.md",
    "6da0cfc5a4aaa7de41fd824e668c93d709b66f849642024392124b483927b6ea"
  ],
  "2914": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\intake_route_and_teams_28h.txt",
    "a22d841764be598f24c58829021c4cef58ac9a1f0336d8c514b79e713f8bbd11"
  ],
  "3000": [
    "cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r10.html",
    "8983347b742589d4fb9d4f8861f4a0d3115f4c12239586dc64501379b175b565"
  ],
  "3015": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_B3_STATIC_28H.md",
    "5e2f7c49c250c1de560e44aaf5b3c297e38f6ab119ad03e817eb65d502ddec8d"
  ],
  "3018": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\check_seven_sources_28h.txt",
    "eac2b4b502de3d1cb1b5792e4ee4e089191f8faf41dacf36a3995d026db13d3c"
  ],
  "3030": [
    "cl1329_keyan11\\aux_b3_map_28h\\HANDOFF_B3_STATIC_H.md",
    "ec40732a1a6885c48f4af7468315e1de71d19237059071368e490d6924b8165f"
  ],
  "3031": [
    "cl1329_keyan11\\aux_b3_map_28h\\CLAIMS_HANDOFF_B3_STATIC_H.txt",
    "26c95e6470c7efb1d4ff6fb0d6e91ac14b62f4512f0fb8ee38bdc7e308097a4f"
  ],
  "3038": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\review_scope_b3_28h.txt",
    "616d461e7145ba966d69b002b3209981a5f932395a55c4c9ac2115f7e038c151"
  ],
  "3039": [
    "cl_mainline_coord_resume_20261226\\takeover\\check_filters_r11.cjs",
    "035f9d4ccca12505cf66dbe237304c39189fc2db066b28afa0595d4cc50c3d8b"
  ],
  "3040": [
    "cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r11.html",
    "42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42"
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


focus=["W05","W09","W10","W12","W21","A03","A04","A05","P09","N04","N05","N06","N12","N08","N09","N10","A09","A10","A11","A24","A25","A26","A27"]
refs={"W05":[1091,2000,2001,2027],"W09":[1091,1943,2600],"W10":[1091,2400,2401,2511],"W12":[1091,1943,2600],"W21":[1093,2700,2702,2719],"A03":[1093,2100,2700,2703,2719],"A04":[1093,1957,2100,2200,2300,2500,2600,2700,2511,2612,2719,2900,2914],"A05":[1093,2100],"P09":[1942,1943],"N04":[1093,2200],"N05":[1093,2200],"N06":[1093,2200],"N12":[1093,2200],"N08":[1093,2500],"N09":[1093,2500],"N10":[1093,2500],"A09":[3015,3018,3030,3031,3038],"A10":[3015,3018,3030,3031,3038],"A11":[3015,3018,3030,3031,3038],"A24":[3015,3018,3030,3031,3038],"A25":[3015,3018,3030,3031,3038],"A26":[3015,3018,3030,3031,3038],"A27":[3015,3018,3030,3031,3038]}
import subprocess
def read(k):return json.loads(v[k].split('<script id="source" type="application/json">')[1].split('</script>')[0])
old,cur=read(1006),read(3040)
rows=cur['rows']
check('tasks',len(rows),87)
check('IDs',len({r[0] for r in rows}),87)
check('same ID, model, task and status',[(r[:3],r[4]) for r in rows]==[(r[:3],r[4]) for r in old['rows']],True)
check('no change in completed rows',[r for r in rows if r[4]=='已收']==[r for r in old['rows'] if r[4]=='已收'],True)
check('all prior sources retained',all(cur['src'][k]==s for k,s in old['src'].items()),True)
check('eight A04 chips',v[3040].count('data-cell="'),8)
check('revision','台北 · r11' in v[3040],True)
check('safety header',v[3040].split('<header>')[0]==v[1006].split('<header>')[0],True)
check('updated list',json.loads(v[3040].split('const updated=')[1].split(';')[0]),focus)
check('all source labels exist',all(i in cur['src'] for r in rows for i in r[-1].split()),True)
check('holdings',sum(r[4] in ('暂缓','硬停','待本人') for r in rows),13)
check('UI counts',[int(n) for n in re.findall(r'<b>(\d+)</b>',v[3040].split('<header>')[1].split('</header>')[0])],[75,24,51,12])
for row,base in zip(rows,old['rows']):
    key=row[0]
    if row[4]!='已收':
        check('next '+key, len(row[5])>=8 and bool(row[6]) and row[5]!=base[5],True)
    if key in refs:
        check(key+' linked additions',row[-1].split(),base[-1].split()+list(map(str,refs[key])))
        for i in refs[key]:
            check(key+' C'+str(i),cur['src'][str(i)],Path(pins[str(i)][0]).name)
    else:
        check(key+' old facts',row[3]==base[3],True)
prev=read(3000)
check('unchanged outside seven-row update',[r[0] for r,z in zip(rows,prev['rows']) if r!=z],['A09','A10','A11','A24','A25','A26','A27'])
check('same controls',cur['lanes']==prev['lanes'],True)
check('retained closure count',sum(r[4]=='已收' for r in rows),30)
check('all outstanding',sum(r[4]!='已收' for r in rows),57)
check('scope',len(focus),23)
p=subprocess.run(['node',pins['3039'][0],pins['3039'][1],pins['3040'][1]],input=Path(pins['3040'][0]).read_bytes(),stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=15)
print(p.stdout.decode('utf8'),p.stderr.decode('utf8',errors='replace'))
check('offline filter checks',p.returncode,0)
check('post',sha(script.read_bytes()),sys.argv[1])
