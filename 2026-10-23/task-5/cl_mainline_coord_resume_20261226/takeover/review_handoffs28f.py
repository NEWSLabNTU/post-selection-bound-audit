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
  "740": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.md",
    "4d069a5968a7f58de35e1a18e2ab23591366c299b9ca9fceac78a2e455330bb3"
  ],
  "741": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.txt",
    "14eb84908ab5e3e63e2369c026f2e23fbdef8b3ae21fe254de55abadef12c05f"
  ],
  "747": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WF_WOMD_TABLE2_SCOPE_28F.md",
    "96374c84fba47090258b1e29d45b64849573f96285b7fafc4f87f5fe05962f98"
  ],
  "748": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WF_WOMD_TABLE2_SCOPE_28F.txt",
    "c269ef9e8d747a672c18ec772c19c487f1270357e0c37dda613e76fc207453fc"
  ],
  "756": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AB_WOMD_OFFSET_28F.md",
    "6b67d22df6e4629dcb0b862fe975b2e268b753b2e95d1a02b0a3f4fe54a9a34a"
  ],
  "757": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AB_WOMD_OFFSET_28F.txt",
    "a86fc2bb9a8c3438fe9ac566d1581eb54fe613603746e8e11f930a21150087c4"
  ],
  "772": [
    "cl1329_keyan11\\four_tables_28f\\HANDOFF_T2_28F.md",
    "e29a265e078c0d4a2b501471d2a59caabcce8fee6d0fc1efa7918b3cec8ed4c1"
  ],
  "773": [
    "cl1329_keyan11\\four_tables_28f\\CLAIMS_HANDOFF_T2_28F.txt",
    "d05c6e7f80fdf99183d72a702a50dafaaa3102ede16c2937caf80ef161577f0c"
  ],
  "778": [
    "cl1328_wf_origin\\womd_table2_28f\\HANDOFF_WF_WOMD_TABLE2_28F.md",
    "54e4b940cade08464aa3dfac1cd546291a546321a30a470bdd4169680df7b573"
  ],
  "779": [
    "cl1328_wf_origin\\womd_table2_28f\\CLAIMS_HANDOFF_WF_WOMD_TABLE2_28F.txt",
    "f8241a27aa405bb0b4abc4b1d2f5e50fdd96f8c992e4469c5a9cb82b60041a97"
  ],
  "782": [
    "cl_mainline_coord_resume_20261226\\takeover\\ab_offset_28f\\REPORT_AB_WOMD_OFFSET_28F.md",
    "07f7d5373740af2bc76a91e9721c21348553d094d899f83bf9efd3ea798c9b77"
  ],
  "783": [
    "cl_mainline_coord_resume_20261226\\takeover\\ab_offset_28f\\CLAIMS_REPORT_AB_WOMD_OFFSET_28F.txt",
    "e30a51f1ea76e825ea2aabbc4172a9bff00dddadd7315813e2bb74e92ff30582"
  ],
  "787": [
    "cl_mainline_coord_resume_20261226\\takeover\\AB_OFFSET_28F_COORD_PATHS.md",
    "c9cab3a645f80b60012eb9ac3574826cba1e48fc2fb7ef90f5e6e2dc11beaf16"
  ],
  "788": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_AB_OFFSET_28F_COORD_PATHS.txt",
    "02bd0a1e9dc70257d699b4ee173fdfd5f2ce2370ab433305c350fb51dbcb10a7"
  ],
  "795": [
    "cl1329_keyan11\\four_tables_28f\\extensions.py",
    "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
  ],
  "796": [
    "cl1329_keyan11\\four_tables_28f\\more_hand.py",
    "827e6e7e59a02d1f651ddd47040da8762d7e4757ed0b1c1ab6d3051f69f284e7"
  ],
  "797": [
    "cl1329_keyan11\\four_tables_28f\\check_more.py",
    "8dd5063f6393b44867818031d28ef282fd7b23ecd731e78afd4132f39b8b94b6"
  ],
  "798": [
    "cl1329_keyan11\\four_tables_28f\\PLAN_MORE_28F.md",
    "2504c876fe8f8da95c9bd834f568fc3c74f3152bac3c21eb7d61f020262d4f97"
  ],
  "799": [
    "cl1329_keyan11\\four_tables_28f\\CLAIMS_PLAN_MORE_28F.txt",
    "490ea49077af14629138eae5b98e36710ca227dbc4abc2d85e83d3ccd95ac0b7"
  ],
  "803": [
    "cl1329_keyan11\\four_tables_28f\\records\\run_more.txt",
    "4d43d77c240eaf0d37c222627ed9f52499cfa219d7c4e415faed701ab9fbd2fa"
  ],
  "805": [
    "cl1329_keyan11\\four_tables_28f\\records\\audit_more.txt",
    "95755614caa63581277ceb7de2ba8633bb93ec0d10299b2ed0ab9f00180c6d04"
  ],
  "806": [
    "cl1329_keyan11\\four_tables_28f\\HANDOFF_MORE_28F.md",
    "9bf5ba4a184e858e8ea5b6dd36ece8d45839a1e43d5a032aa2a39318baf19a5b"
  ],
  "807": [
    "cl1329_keyan11\\four_tables_28f\\CLAIMS_HANDOFF_MORE_28F.txt",
    "3329250f2286a86efc96cdbda8e7ef4615877ffad28c2a9c0961f90d8356e2d7"
  ],
  "808": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/routes28f.json",
    "e260e66c11b7814ff4c7f624c24a71b6fcbe71dcfd2059e95f0ff2fa889608a2"
  ],
  "1800": [
    "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
    "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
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


def sourcecheck(i,total):
    pair(i)
    rows=[s.split(" | ") for s in v[i].splitlines() if re.match(r"^C[0-9]+ \| ",s)]
    check("binding total "+str(i),len(rows),total)
    for row in rows:
        code,kind,file,dig=row
        if not file.startswith("T5\\") or ".." in file or not re.fullmatch("[0-9a-f]{64}",dig) or kind!="sha":raise SystemExit("unknown source")
        check(str(i)+' '+code,sha(Path(file[3:]).read_bytes()),dig)
sourcecheck(778,23)
sourcecheck(787,18)
sourcecheck(806,39)

doc=json.loads(v[808])
for a,src,out in [('nd',740,(772,773,806,807)),('wf',747,(778,779)),('ab',756,())]:
    part=doc['dispatch'][a]
    response=json.loads(part['result'])
    live=doc['admin'][a]
    for k in ('threadId','turnId'):check(a+' '+k,live[k],response[k])
    check(a+' terminal',live['status'],'completed')
    for k in (src,src+1):check(a+' dispatched '+str(k),pins[str(k)][1] in part['prompt'],True)
    check(a+' D',v[1800].split('**D 检索范围。**')[1].splitlines()[0].strip() in part['prompt'],True)
    answer=live['messages'][-1]
    check(a+' returned',answer['phase'],'final_answer')
    for k in out:check(a+' handoff '+str(k),pins[str(k)][1] in answer['text'],True)
    if a=='ab':check('refusal preserved',all(Path(pins[str(k)][0]).name in answer['text'] for k in (782,783)),True)
    if a=='nd':
        check('overall before second',any(pins['772'][1] in x['text'] and pins['806'][1] not in x['text'] for x in live['messages'][:-1]),True)
out=v[803].splitlines()
for side in ['before','after']:
    check(side+' files',len([x for x in out if x.startswith(side+' ')]),27)
    for k in range(795,800):
        f,h=pins[str(k)]
        check(side+' '+str(k),out.count(side+' '+Path(f).name+' observed '+h+' expected '+h),1)
check('more properties',[x for x in out if x.startswith('More property')],['More property '+str(n)+' PASS' for n in range(1,5)])
def eq(a,b):
    if isinstance(b,list):return type(a)==list and len(a)==len(b) and all(eq(i,j) for i,j in zip(a,b))
    if type(a) in (float,int) and type(b) in (float,int):return abs(a-b)<=1e-9
    return type(a)==type(b) and a==b
lines=0
for s in out:
    if not ' observed ' in s:continue
    name,rest=s.split(' observed ',1)
    a,b=rest.split(' expected ',1)
    if a==b:ok=True
    else:ok=eq(ast.literal_eval(a),ast.literal_eval(b))
    print(name,'observed',a,'expected',b)
    if not ok:raise SystemExit('different')
    lines+=1
check('paired output lines including before/after',lines,275)
check('test rc',out.count('child exit observed 0 expected 0'),1)
for i in (803,805):
    check('rc '+str(i),v[i].strip().splitlines()[-1],'exit observed 0 expected 0')
check("post",sha(script.read_bytes()),sys.argv[1])
