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
  "863": [
    "cl131_post_seed2_tools\\phase_b\\ssh_log.py",
    "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
  ],
  "1022": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/owner_print_28g.json",
    "87c937edb797e35c94eaf926245f31388b5b29581f617ddda01a373734ea4f6b"
  ],
  "1025": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRINT_28G_PC_r2.md",
    "adbe99d81710bb97196f7c57f00fc2c86f3df8b47ed69a0d51bb05cb6b78134b"
  ],
  "1026": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRINT_28G_PC_r2.txt",
    "8dcea47e1896c99aa66beded085dd68d1b18c719295c98c5863bf7ce41c402ac"
  ],
  "1027": [
    "cl_mainline_coord_resume_20261226\\takeover\\Prepare-PrivatePrint28G.ps1",
    "108b29e9bebbb96425c851707f7336e329bb76280cfb655e281ba57807e163bd"
  ],
  "1028": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\protect_print28g.txt",
    "1945c17ca922a4ff3f50fcdb285b82c30c3d48f3b7e543d9b3b40d00e5ca930b"
  ],
  "1029": [
    "cl_mainline_coord_resume_20261226\\takeover\\private_print28g_01\\ssh_log.py",
    "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
  ],
  "1032": [
    "cl1329_keyan11\\four_tables_28g_print\\print_pair.sh",
    "346957f2738e13696f113991ba58f53bd2a8fd967df65986a4085541f71efc40"
  ],
  "1033": [
    "cl1329_keyan11\\four_tables_28g_print\\receive_pair.py",
    "9f1bebde8f573d33bff6a5434ded6ab257379f9336254efcab00f1d600da110f"
  ],
  "1036": [
    "cl1329_keyan11\\four_tables_28g_print\\PLAN_PRINT_PC.md",
    "3bedb8af6979cee5995cefb3867d827f1379c13ff79dac4ccc97032190afeb6e"
  ],
  "1037": [
    "cl1329_keyan11\\four_tables_28g_print\\CLAIMS_PLAN_PRINT_PC.txt",
    "bde5574b4fea062bd7695a67b362752236d9f215c5ca0453e9cdefb462e849ea"
  ],
  "1038": [
    "cl1329_keyan11\\four_tables_28g_print\\prove_print.py",
    "6509a691a949e8dc408c5dafad8982489c5bc26973201eae651f1cf8af547222"
  ],
  "1039": [
    "cl1329_keyan11\\four_tables_28g_print\\records\\prove_print.txt",
    "05cd9c577db6e7485c688839c656f167909bcccd6f110035a06d1870e9a4fbaf"
  ],
  "1047": [
    "cl_mainline_coord_resume_20261226\\takeover\\acl_native_module_print28g.py",
    "8e3167c9bfe413a51f3aaca12f0d204c53a87918f4c5716abb7b4752422899e3"
  ],
  "1048": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\acl_native_module_print28g.txt",
    "62ac5892ccbe7bbd40930abe9bf377168a0d05e24266dd21776ab14da12af517"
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


pair(1025)
pair(1036)
check('plan has acceptance',[n in v[1036] for n in ['一次与范围','两尺度边界及隐去','独占及保密']],[True]*3)
check('first request command',v[1032].splitlines()[1],'nvidia-smi --help >/dev/null')
sp=v[1032].split('\n')
check('filter and validator shared',('\n'.join(sp[5:187])+'\n')==v[1033].split('import datetime,hashlib')[0],True)
check('client pinned request',"PIN='"+pins['1032'][1]+"'" in v[1033],True)
check('client pinned wrapper',"WRAP='"+pins['1029'][1]+"'" in v[1033],True)
check('sender wrapper',pins['1029'][1],pins['863'][1])
tree=ast.parse('\n'.join(sp[5:-2]))
calls=[ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n,ast.Call)]
check('no alternate IO',sorted(s for s in calls if re.search(r'\b(?:open|read|write|fdopen|popen|system|run|remove|unlink|rmdir|listdir|scandir)$',s)),['f.read','os.fdopen','os.open','os.open','sys.stdout.buffer.write'])
check('root and allowlist',"ROOT='/home/thsxw/cl1329_b2_01/item28g01'" in v[1032] and "for name in ('overall.json','additional.json'):" in v[1032],True)
check('delivery precedes values',r"return b'\n'.join([encode(meta),ob,encode(extra)])+b'\n'" in v[1032],True)
check('privacy rule',"if min(r['low_n'],r['high_n'])<5" in v[1032] and "rows[str(k)]={n:rows[str(k)][n] for n in ('low_n','high_n')}" in v[1032],True)
check('client console', [s.strip() for s in v[1033].splitlines() if 'print(' in s],["print('PRINT28G HOLD')","print('PRINT28G OK')"])
check('no occupancy',sorted(a.name for a in Path(pins['1029'][0]).parent.iterdir()),['ssh_log.py'])
check('actual test output',('RESULT: PASS' in v[1039]) and 'post observed '+pins['1038'][1] in v[1039] and v[1039].strip().endswith('exit observed 0 expected 0'),True)
check('native security module', 'actual ACL return observed True expected True' in v[1048],True)
check('post',sha(script.read_bytes()),sys.argv[1])
