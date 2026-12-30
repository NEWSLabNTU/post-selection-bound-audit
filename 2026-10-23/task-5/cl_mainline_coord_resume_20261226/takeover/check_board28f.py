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
  "710": [
    "cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r6.html",
    "21bb498cabdcbab2879bcd206fb46799623d30378ba6a9f52229531bc37bbe37"
  ],
  "734": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/owner_28f.json",
    "947183d2919a669331708eecce794cccff6ec1ef452a0b7126c624422a431f5b"
  ],
  "740": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.md",
    "4d069a5968a7f58de35e1a18e2ab23591366c299b9ca9fceac78a2e455330bb3"
  ],
  "772": [
    "cl1329_keyan11\\four_tables_28f\\HANDOFF_T2_28F.md",
    "e29a265e078c0d4a2b501471d2a59caabcce8fee6d0fc1efa7918b3cec8ed4c1"
  ],
  "775": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\check_draw_contract_28f.txt",
    "22b42ec06bee9e0e00d3e080e723063edd054a5bc9b676170fca0ebb6b35e91a"
  ],
  "778": [
    "cl1328_wf_origin\\womd_table2_28f\\HANDOFF_WF_WOMD_TABLE2_28F.md",
    "54e4b940cade08464aa3dfac1cd546291a546321a30a470bdd4169680df7b573"
  ],
  "787": [
    "cl_mainline_coord_resume_20261226\\takeover\\AB_OFFSET_28F_COORD_PATHS.md",
    "c9cab3a645f80b60012eb9ac3574826cba1e48fc2fb7ef90f5e6e2dc11beaf16"
  ],
  "802": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\review_layer_axes28f.txt",
    "3abb05283d655ed15c17b4c4db5b88d72ac4dd34433e831c06a90dc4c4bfadd7"
  ],
  "806": [
    "cl1329_keyan11\\four_tables_28f\\HANDOFF_MORE_28F.md",
    "9bf5ba4a184e858e8ea5b6dd36ece8d45839a1e43d5a032aa2a39318baf19a5b"
  ],
  "810": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\review_handoffs28f.txt",
    "04852912cb7a0058d018c6d6ab30eddfc66c50a3bc8e233091feb48b6b77f9ed"
  ],
  "811": [
    "cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r7.html",
    "c2b440fd16b8d7c6b59c8bb0b940a3400d1feb119a999cbf55d03f1e14c8407d"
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


def read(k):return json.loads(v[k].split('<script id="source" type="application/json">')[1].split('</script>')[0])
old,cur=read(710),read(811)
new=['A31','A32','A33','A34']
rows=cur['rows']
check("tasks",len(rows),87)
check("IDs",len({r[0] for r in rows}),87)
check("legacy count",len(old['rows']),83)
check("legacy rows",[r for r in rows if r[0] not in new]==old['rows'],True)
check("legacy sources",all(cur['src'][k]==s for k,s in old['src'].items()),True)
check("new order",[r[0] for r in rows if r[0] in new],new)
check("old lanes unchanged",cur['lanes']==old['lanes'],True)
aa=[r for r in rows if not r[0].startswith('P')]
done=sum(r[4]=='已收' for r in aa)
totals=[len(aa),done,len(aa)-done,len(rows)-len(aa)]
check('counts',totals,[75,20,55,12])
check('header',list(map(int,re.findall(r'<b>(\d+)</b>',v[811].split('<header>')[1].split('</header>')[0]))),totals)
for r in rows:
    if r[0] in new:
        check(r[0]+' admin status',r[4],'待核证')
        for src in r[-1].split():
            check(r[0]+' source '+src,cur['src'][src],Path(pins[src][0]).name)
check('new filter',v[811].split('<script>')[-1]==v[710].split('<script>')[-1].replace('const updated=["A04","P12"]','const updated=["A31","A32","A33","A34"]'),True)
check('new single-click',v[811].count('data-sel="A31 A32 A33 A34"'),1)
check('old single-click',v[811].count('data-sel="A04 P12"'),1)
check('CSP',v[811].split('<header>')[0]==v[710].split('<header>')[0],True)
check('post',sha(script.read_bytes()),sys.argv[1])
