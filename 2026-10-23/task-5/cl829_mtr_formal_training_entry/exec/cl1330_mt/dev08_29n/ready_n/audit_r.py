"""Codex supplemental fixed-list command record and explicit tool dependencies."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone, timedelta
import ast,json,sys,re
from collections import defaultdict
refs={
1: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRIMARY_29N.md","c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"],
2: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRIMARY_29N.txt","e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"],
3: ["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
4: ["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
5: ["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
6: ["cl_mainline_mtr_nuplan_heldout_20261225\\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md","730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"],
15: ["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt","2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"],
54: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\GAPS_08.tsv","bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99"],
60: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\HANDOFF_DEV08_PC_29N.md","42f7ad448300b2fb2fa756a90bcc88c20a159f94350a5d5a6aa43df41dd35c38"],
61: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\CLAIMS_HANDOFF_DEV08_PC_29N.txt","d03d8af699aca6e3deae1e0196cb7d963cc3f46a484089fc47e968af6372adc1"],
62: ["cl_mainline_coord_resume_20261226\\takeover\\P12_AND_DEV08_EXECUTORS_29N.md","37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"],
63: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt","f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0"],
75: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\joint08.py","030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850"],
78: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\PLAN_C125.md","aea1dc5148ebb6c6d5b422a1a99fd8c78d31d3521ae75af57139eaeed8ffee05"],
79: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\CLAIMS_PLAN_C125.txt","b934ce6deca1d47f96b9ce4582a07bbb5ccdd93eb03f5278f6136aafa0826d36"],
81: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_ADMIN.json","48dd8312b5c5d094d338300d82ff929837bdcec9ab76f02251a359aa31ce03e3"],
82: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_REQUEST.tsv","af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba"],
83: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\records\\accept_j.txt","9e6ac7a08599b7fd42363f6d89777a387281f2a66c97a876b66e65a1bd83c0dc"],
88: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\HANDOFF_C125.md","4d3729d388004e40eebc3ec430c082c57fb1dda9eacb87c8e85380988b5ec02d"],
89: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\CLAIMS_HANDOFF_C125.txt","d64736c91a6116cc329f505d140b24b436ccc41bfe14680003c638bd57ec133c"],
90: ["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_ORIGIN_AND_SETUP_29N.md","30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be"],
91: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt","f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df"],
92: ["cl_mainline_coord_resume_20261226\\takeover\\P12_FIT_AND_DEV08_ISSUER_29N.md","2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853"],
93: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\intake_r.py","cf69543c134f77456a7852d30a406284664e905c6d56e85a7de8de363cb7b66e"],
94: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\records\\intake_r.txt","3fcbcb52e64e47808d9429486e77780d6309adab68c343ca604548c11c1bc305"],
95: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\ready08.py","127b0dc2a276547db8234788700e03a36289d4bcbce7c1a943f025f9886de01e"],
96: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\paper_r.py","d980a50ef24a4a3249eae6e1e834927c0c715356306ec9d61d1f40a5acfbaf24"],
97: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\check_r.py","0efbc5ba676dcfee74b459f58bb26d63294be7a485fb41a626b739bb9d8d5d2d"],
98: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\PLAN_READY_08.md","77015ead3ca5de3d6b57ce975af885cc434609f6740e2e321401750a300fd18b"],
99: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\CLAIMS_PLAN_READY_08.txt","d67d6f8638959846819050ceb5a5fdad272d2dd32689365f0211a85f23e3ff0f"],
100: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\records\\gate_plan_r.txt","7b9b5cb3f08a0cd26da7e14a9b3ebc3aa8e87d103b27dc64732e96e0cbfea92b"],
101: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\records\\status_r.json","730dd44af3b88c3ad28e4cc8598e99c2d6423084642565644c79f464bac439cd"],
102: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\records\\check_r.txt","6c3684716bc6b048fbf9a4fea03ca9d5ef6669e5fce93d62db43ffe4ad76b254"],
}
here=Path(__file__).resolve().parent
root=here.parents[4]
me,expected=sys.argv[1:]
log=here/'records'/'codex_r.json'
def eq(k,a,b):
    print(k,'observed=',a,'expected=',b,flush=True)
    if a!=b:raise SystemExit(1)
def check(p,h):
    eq(p.name,sha256(p.read_bytes()).hexdigest(),h)
check(Path(__file__),me)
check(log,expected)
events=json.loads(log.read_bytes())
eq('first to last',[events[0]['tag'],events[-1]['tag']],['firstC','lastC'])
print('Codex command wrapper entries, shell commands verbatim and new patch paths, 29N ready_n only.')
seen=defaultdict(set)
paths={str(Path(p)):i for i,(p,h) in refs.items()}
other=[]
flag=[]
def add(p,s):
    if str(Path(p)) in paths:seen[paths[str(Path(p))]].add(s)
    else:other.append((p,s))
token=re.compile(r'(?i)(?:^|[;&|{}\s])(?:rm|rmdir|del|mv|rd|ren|erase|kill|move|ssh|scp|sftp|rsync|sudo|pkill|taskkill|chmod|dd|delete|curl|remove-item|set-content|move-item|start-job|stop-process|start-process|out-file|clear-content|rename-item|invoke-command|invoke-webrequest|invoke-expression)(?=\s|$)')
for j,e in enumerate(events,1):
    key='R%02d'%j
    if 'add' in e:
        print(key,'new files',e['add'])
        for f in e['add']:add(str((here/f).relative_to(root)),key+' new')
        continue
    eq(key+' '+e['tag']+' exit',e['exit'],0)
    cmd=e['cmd']
    for n,row in enumerate(cmd.splitlines(),1):
        plain=re.sub(r"'[^']*'","''",row).replace('2>&1','')
        if token.search(plain) or '>' in plain:flag.append((key,n))
    if cmd.startswith('Write-Output'):
        for p in re.findall(r"Get-Content -LiteralPath '([^']+)'",cmd):add(p,key+' open')
    elif cmd.startswith('Get-FileHash'):
        for p in re.findall(r"'([^']+)'",cmd.split(' | ForEach-Object')[0]):add(p,key+' digest')
    elif cmd.startswith('New-Item'):
        print(key,'new records directory')
    elif cmd.startswith('python '):
        prog,out=re.findall(r"'([^']+)'",cmd)
        add(prog,key+' execute')
        add(out,key+' write')
        if prog.endswith('intake_r.py'):
            touched=[90,91,1,2,3,4,5,6,15,54,60,61,62,63,75,78,79,81,82,83,88,89,92]
        elif prog.endswith('paper_r.py'):
            touched=[1,2,3,4,5,6,15,54,60,61,62,63,75,78,79,81,82,83,88,89,90,91,92,93,94,95,96,97]+[98,99]
            seen[5].add(key+' v6 tool')
            seen[99].add(key+' v6 generated receipt')
        elif prog.endswith('check_r.py'):
            touched=[75,81,82,88,89,90,91,93,95,97,98,99,101]
            seen[75].add(key+' digest-bound original comparator executed')
            seen[95].add(key+' isolated PC subprocess')
            seen[101].add(key+' captured output')
        else:other.append(key);touched=[]
        for i in touched:seen[i].add(key+' bound')
    else:other.append(key)
print('Total commands and patches',len(events))
print('Destructive or remote shell tokens',flag,'expected []')
print('Unclassified paths',other,'expected [] or manual supplement')
print('Unmapped files',sorted(set(refs)-set(seen)),'expected [] or manual supplement')
for i in (75,93,95,96,97):
    p,h=refs[i]
    check(root/p,h)
    for n in ast.walk(ast.parse((root/p).read_bytes())):
        if not isinstance(n,ast.Call): continue
        name=ast.unparse(n.func)
        if name in ('exec','eval','compile','open','os.kill','os.system') or name.endswith(('.write','.open','.run','.mkdir','.rename','.remove','.move','.unlink','.replace','.send','.connect','.kill','.rmdir','.write_bytes','.write_text','.Popen')):
            print('inspect',i,n.lineno,ast.unparse(n)[:142])
print('Coverage excludes library/OS internals, bound gate internals, scanner self-generation and final closure. No remote or SSH line ranges.')
print('No expected local file missing. Unprovided field receipts are outside the input list and untested.')
rows=['role\tstatement\tclaim\tname\tSHA256\toperations']
for i,(p,h) in refs.items():
    role,claim='前提','0,1'
    if i in (5,93,96):role,claim='工具','-'
    if i in (78,79,83):role,claim='背景','-'
    if i in (75,81,82,88,89,95,97,101,102):claim='1,2'
    if i in (98,99,100):claim='2'
    rows.append('\t'.join([role,claim,'C%02d'%i,p,h,', '.join(sorted(seen[i]))]))
for name in ('research-core','research-analysis'):
    rows.append('\t'.join(['前提','0','C04+C94',str(Path.home()/'.codex'/'skills'/name/'SKILL.md'),'07','R08 version check']))
for i in [94,100,101,102]:
    p,h=refs[i]
    check(root/p,h)
    print('Taipei PC mtime',i,datetime.fromtimestamp((root/p).stat().st_mtime,timezone(timedelta(hours=8))).isoformat())
data=('\n'.join(rows)+'\n').encode('utf-8')
out=here/'records'/'premises_r.tsv'
with out.open('xb') as f: f.write(data)
eq('rows',len(out.read_bytes().splitlines())-1,len(refs)+2)
eq('table readback',out.read_bytes()==data,True)
check(Path(__file__),me)
check(log,expected)
print('End of original scan.')
