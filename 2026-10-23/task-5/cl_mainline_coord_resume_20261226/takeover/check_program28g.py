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
  "831": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_THREE_WOMD_ORIGINAL_28G.md",
    "d0239b3a233f16962b1505a4d6035143b35b32855ab4ac0f1add960673192336"
  ],
  "832": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_THREE_WOMD_ORIGINAL_28G.txt",
    "19649cbf857e16f1502e340349500e5988f854fb8a150f7b75cbbd89f2c79001"
  ],
  "833": [
    "cl1329_keyan11\\deep_1225\\deep_02.py",
    "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
  ],
  "846": [
    "cl1329_keyan11\\deep_1225\\sec4\\deep_sec4_01.py",
    "e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0"
  ],
  "847": [
    "cl1329_keyan11\\four_tables_28g\\index_g.py",
    "dabd9fc301d0b344a0d750245d4b9e83e8422d8e37982790420437249989eeed"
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
  "859": [
    "cl1329_keyan11\\four_tables_28g\\pack_g.py",
    "1cf7dae85c5832c219b6dc7fc513cad1dffd7fd5a4ddf9d25c8b023d5e128905"
  ],
  "863": [
    "cl131_post_seed2_tools\\phase_b\\ssh_log.py",
    "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
  ],
  "864": [
    "cl1329_keyan11\\four_tables_28g\\records\\pack_g.txt",
    "adbd01c4d9ee8a373c687234a9a44200b3aeb35ac1dd3c4672b8b47102d581ba"
  ],
  "865": [
    "cl_mainline_coord_resume_20261226\\takeover\\REPAIR_PACK_COUNT_28G.md",
    "04ec91c78812e9cc259588273e43c4b1279cc2b0a03daa43e665197e3c723143"
  ],
  "866": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_REPAIR_PACK_COUNT_28G.txt",
    "567b5f6706de33d3269af5cf5c56dac56be13f47dbdd7a57ffad1339af279fe1"
  ],
  "868": [
    "cl1329_keyan11\\four_tables_28g\\request28g.sh",
    "1ba8f453f6fe57eba8bf329c4e786f0151756bcd76e52b51280f967fb8df3927"
  ],
  "869": [
    "cl1329_keyan11\\four_tables_28g\\pack_g_r2.py",
    "df52972dad9c5ca137992b4b9c5208797e799c66acd54e48736fbfeb071139c4"
  ],
  "870": [
    "cl1329_keyan11\\four_tables_28g\\records\\marker_observation_g.txt",
    "c3566d874ff15d296a2c4fed6e2cb4359210a761f972c6f88e3be97f6e676e73"
  ],
  "871": [
    "cl1329_keyan11\\four_tables_28g\\records\\marker_change.diff",
    "4c5373ee2aa1933be388e482bde3cc4c01c1f1dcbc910b23b600eebc6b422f2e"
  ],
  "872": [
    "cl1329_keyan11\\four_tables_28g\\records\\pack_g_r2.txt",
    "29c27af99e5c3d454d22f07e9479bed5e2a42a19b1ce558db076c52593210ac2"
  ],
  "873": [
    "cl1329_keyan11\\four_tables_28g\\marker_observation_g.py",
    "d68edda03c27044126176fed8208d37cc9e86053a42b6e17174ed18bd420f7dd"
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


import subprocess
pair(831)
pair(865)
check('first exit preserved',v[864].strip().splitlines()[-1],'exit observed 1 expected 0')
check('observed one marker before correction','lines 51 marker_count 1 positions [35]' in v[870],True)
check('same builder except non-matching-count expression',v[859].replace("len(sh.splitlines())-len([l", "len([l")==v[869],True)
check('changes',len([x for x in v[871].splitlines() if x.startswith(('+ck','-ck'))]),2)
check('success in r2',v[872].strip().splitlines()[-1],'exit observed 0 expected 0')
check('r2 request binding','request SHA256 '+pins['868'][1] in v[872],True)
check('r2 ascii/no CR',v[868].encode('ascii')==Path(pins['868'][0]).read_bytes(),True)
lines=v[868].splitlines()
check('one terminator',[j+1 for j,line in enumerate(lines) if line=='END_28G_PY'],[35])
check('isolated foreground',lines[1:4],['nvidia-smi --help >/dev/null','umask 077','ulimit -c 0'])
test=subprocess.run([r'C:\Program Files\Git\bin\bash.exe','--noprofile','--norc','-n'],input=v[868].encode('ascii'),capture_output=True)
check('Git Bash syntax only',(test.returncode,test.stdout,test.stderr),(0,b'',b''))
worker=v[868].split("<<'END_28G_PY'\n")[1].split('\nEND_28G_PY\n')[0]+'\n'
check('worker pinned twice',sha(worker.encode('ascii')) in lines[35] and sha(worker.encode('ascii')) in v[872],True)
modules=ast.literal_eval(ast.parse(worker).body[0].value)
keys=['table2','extensions','old_g','cells_g','additions_g','job_g']
check('module order',[x[0] for x in modules],keys)
for (name,b,h),i in zip(modules,(759,795,853,854,855,856)):
    check(name+' pinned',sha(b)==h and h==pins[str(i)][1],True)
    check(name+' program',b==Path(pins[str(i)][0]).read_bytes(),True)
def ast_f(i,name):
    return ast.dump(next(f for f in ast.parse(v[i]).body if isinstance(f,ast.FunctionDef) and f.name==name))
for a,b,names in [(833,853,'build_matrix matrix_digest draw_means strict_band'),
    (730,853,'fmt terciles'),(730,759,'rand_m'),(833,854,'wf_expected reduced_load'),
    (846,854,'fold_of oid'),(833,856,'ab_files wf_path'),(847,853,'required key commitment')]:
    for name in names.split():check('AST '+str(a)+'->'+str(b)+' '+name,ast_f(a,name)==ast_f(b,name),True)
def const(i,k):
    return ast.literal_eval(next(q.value for q in ast.parse(v[i]).body if isinstance(q,ast.Assign) and
        isinstance(q.targets[0],ast.Name) and q.targets[0].id==k))
for k in ('NDP_ROOT','AB_ROOT','WF_ROOT'):
    check(k+' only exact 12/26 root',const(856,k)==const(833,k),True)
check('history name + pin',all(const(856,k)==const(730,k) for k in ('K31','K31_SHA')),True)
check('bound source for identities',const(856,'SOURCE_SHA')==pins['833'][1],True)
check('no fourth or prediction / label reader',all(x not in v[868] for x in ['DenseTNT','heldout','converted','/truth','/label','/stream','AB_HIST','AB_PROFILE','cl279_port','predictor']),True)
check('store first',v[856].index("store.save('overall',payload)")<v[856].index('if not same_pool(')<v[856].index("data=store.get('history')"),True)
check('legacy seal before new panel',v[856].index('old.verify(rows,seal)')<v[856].index('t._panel('),True)
check('seed reorder','tuple(mapping[k] for k in self.ids)' in v[854],True)
check('arm increments','if m!=\'Wayformer\':' in v[855] and 'baseline[m][j][k]' in v[855],True)
check('same comparison used','compare(contrasts(v).reshape(len(n),6),paired)' in v[855],True)
check('post',sha(script.read_bytes()),sys.argv[1])
