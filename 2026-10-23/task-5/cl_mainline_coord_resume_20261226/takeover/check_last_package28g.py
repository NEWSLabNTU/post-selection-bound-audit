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
  "730": [
    "cl1329_keyan11\\b2_1226\\b2_item4b_01.py",
    "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
  ],
  "759": [
    "cl1329_keyan11\\four_tables_28f\\table2.py",
    "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
  ],
  "795": [
    "cl1329_keyan11\\four_tables_28f\\extensions.py",
    "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
  ],
  "846": [
    "cl1329_keyan11\\deep_1225\\sec4\\deep_sec4_01.py",
    "e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0"
  ],
  "853": [
    "cl1329_keyan11\\four_tables_28g\\old_g.py",
    "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
  ],
  "854": [
    "cl1329_keyan11\\four_tables_28g\\cells_g.py",
    "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
  ],
  "855": [
    "cl1329_keyan11\\four_tables_28g\\additions_g.py",
    "6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609"
  ],
  "856": [
    "cl1329_keyan11\\four_tables_28g\\job_g.py",
    "05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625"
  ],
  "863": [
    "cl131_post_seed2_tools\\phase_b\\ssh_log.py",
    "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
  ],
  "868": [
    "cl1329_keyan11\\four_tables_28g\\request28g.sh",
    "1ba8f453f6fe57eba8bf329c4e786f0151756bcd76e52b51280f967fb8df3927"
  ],
  "874": [
    "cl_mainline_coord_resume_20261226\\takeover\\check_program28g.py",
    "7df206d0165213a4a42cd146c650e44ef6f668795d722a47f6e1c24b3f4845ac"
  ],
  "876": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\check_program28g_host.txt",
    "efc1ff06a0125f1d97942d3f2b9e3ff8b43b0641ece3f19dac1e022ee7c3d0eb"
  ],
  "879": [
    "cl1329_keyan11/four_tables_28g/receive_g.py",
    "3ba1a504891319447b0759a20edd6ed5cd0abe0ccee18bea74176ccf8c6b399a"
  ],
  "881": [
    "cl_mainline_coord_resume_20261226\\takeover\\MATCH_WF_SEED_BEFORE_28G.md",
    "f0ba711f42b250b4d69058ed803c4a0dc838f7673fb8fcc2494f1dfa4f965759"
  ],
  "882": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MATCH_WF_SEED_BEFORE_28G.txt",
    "ccb1997d183814046f9f768ddb5af5fddf03635cd958bfa06442ceeadc3688a8"
  ],
  "888": [
    "cl1329_keyan11/four_tables_28g/job_g_wf.py",
    "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
  ],
  "889": [
    "cl1329_keyan11/four_tables_28g/request28g_wf.sh",
    "ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f"
  ],
  "890": [
    "cl1329_keyan11/four_tables_28g/synthetic_g_wf.py",
    "5f9a587910131801ab1b6b984ce8a4f1abc96620e22af79564fb181d27ea6a5c"
  ],
  "891": [
    "cl1329_keyan11/four_tables_28g/pack_g_wf.py",
    "1659e1f50ea4067ae5c5aa3aa4f81de9d89b257414b0364fae4160530993fd47"
  ],
  "892": [
    "cl1329_keyan11/four_tables_28g/receive_g_wf.py",
    "7751cfdddcf987722d6fc65337698d58c2abdeba03036823f3cf27c3b65cd695"
  ],
  "893": [
    "cl1329_keyan11/four_tables_28g/check_g_wf.py",
    "6c9b3a07546f7621b553c7aab2a842404e36b1e57fead22af651be65f66f2f3f"
  ],
  "894": [
    "cl1329_keyan11/four_tables_28g/records/pack_g_wf.txt",
    "a3c83975b8136be9c8ae632a699de2ad2dcc1ff9dd83f18e8f5a38a4bcebafec"
  ],
  "896": [
    "cl1328_keyan10\\wf\\cpu28\\inactive28.sh",
    "7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2"
  ],
  "897": [
    "cl1329_keyan11/four_tables_28g/PLAN_G_WF.md",
    "4bc17895e180fc64b7db4b83abcef3dfbd72811571365008a42ecd42ae100417"
  ],
  "898": [
    "cl1329_keyan11/four_tables_28g/CLAIMS_PLAN_G_WF.txt",
    "9e0944c5a6cc93b237be76ef3d62ed911c3b9c4c323ef1b683cbe1c3d8980168"
  ],
  "899": [
    "cl1329_keyan11/four_tables_28g/records/gate_plan_g_wf.txt",
    "0472b2d366df9710029069b1627590341c1d420c4f3cdcebf3a71a5b0fb88408"
  ],
  "900": [
    "cl_mainline_coord_resume_20261226\\takeover\\DECIDE_G_WF_PLAN_HEADER_28G.md",
    "7ae9c7028575ba9834840f921c0c7203f6d762062031cf68cc597c7dfadc6570"
  ],
  "901": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DECIDE_G_WF_PLAN_HEADER_28G.txt",
    "fd5405b853eb91b506d7550a95da9cf98b16d1f92c38e4d85ae0572d5a0d0aa9"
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


pair(881)
pair(900)
check('P line',v[897].splitlines()[17],'|性质及来源|必须通过的自造例或静核|单项变化与预期|')
check('flags',v[898].splitlines()[-3:],['flags: 1','line 18: expectation without claim tag: '+v[897].splitlines()[17],'RESULT: REFUSE'])
check('old score S0 column', "g('S0_ADE_mm')" in v[846] and "r['S0_ADE_mm']" in v[854], True)
import io,zipfile,base64
pkg=Path(pins['896'][0]).read_bytes()
blob=base64.b64decode(pkg.split(b"<<'STAGE24'")[1].splitlines()[1],validate=True)
z=zipfile.ZipFile(io.BytesIO(blob))
code=json.loads(z.read('wf24/WF21.json'))['code']
inner=zipfile.ZipFile(io.BytesIO(z.read('wf24/WF21_tree.zip')))
for name in ('wf16/output.py','wf16/parent.py','wf16/reduced.py','wf16/readers39/independent.py'):
    b=inner.read(name)
    check(name,sha(b),code[name])

    lines=b.decode().splitlines()
    if name=='wf16/output.py': check('binding',lines[26].strip(),'self.draw16=(roster_pin(r),version,full,first)')
    if name=='wf16/parent.py':
        check('index proof', all(x in '\n'.join(lines[13:21]) for x in ['PCG64(20261115)','digest(draws),digest(draws[:2000])',"sha256(memoryview(v).cast('B')).hexdigest()","dtype('<i8')"]),True)
    if name=='wf16/reduced.py': check('seed and draw','dump((s,draw,prelog,' in lines[74],True)
a,b=[v[i].splitlines() for i in (868,889)]
check('shell length',len(b),len(a))
check('delta',[i+1 for i,(x,y) in enumerate(zip(a,b)) if x!=y],[21,36])
check('request encoding',Path(pins['889'][0]).read_bytes()==v[889].encode('ascii'),True)
check('exact worker',sha(('\n'.join(b[20:34])+'\n').encode('ascii')) in b[35],True)
mods=ast.literal_eval(ast.parse(b[20]).body[0].value)
check('only expected imports',[x[0] for x in mods],['table2','extensions','old_g','cells_g','additions_g','job_g'])
for (name,buf,h),i in zip(mods,[759,795,853,854,855,888]):
    check('embedded '+name,sha(buf)==pins[str(i)][1]==h,True)
    compile(buf,name,'exec')
check('job wf only additions',[i for i,x in enumerate(v[888].splitlines(),1) if x not in v[856].splitlines()],[77,81,82,83,84,85,86,87,97,98])
check('old subsequence', [x for x in v[888].splitlines() if x in v[856].splitlines()]==v[856].splitlines(),True)
for k in ['type(z[0]) is int and z[0]==int(s)','if not cells.raw_gate(z[3])','b.wf_draws.append((draw[2],draw[3]))','else old.PREFIX_ROWS','pair==(pin,prefix)']:
    check('wf '+k,k in v[888],True)
check('rx only filename + request',v[879].replace('request28g.sh','request28g_wf.sh').replace(pins['868'][1],pins['889'][1])==v[892],True)
check('recorded worker',pins['889'][1] in v[894] and 'RESULT: PASS' in v[894],True)
check('post',sha(script.read_bytes()),sys.argv[1])
