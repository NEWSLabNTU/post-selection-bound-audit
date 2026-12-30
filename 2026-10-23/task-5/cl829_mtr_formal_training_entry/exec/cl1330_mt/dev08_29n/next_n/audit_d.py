"""This Codex turn, command journal, local scripts and pinned source dependencies."""
from collections import defaultdict
from hashlib import sha256
import ast,json,re,sys
from pathlib import Path
refs={
1: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRIMARY_29N.md","c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"],
2: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRIMARY_29N.txt","e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"],
3: ["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
4: ["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
5: ["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
7: ["cl1332_mtr_nuplan_118\\dev08_29m\\HANDOFF_DEV08_29M.md","41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705"],
8: ["cl1332_mtr_nuplan_118\\dev08_29m\\REQUEST_DEV08_F3_29M.md","fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"],
10: ["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\HANDOFF_ADAPTER_29M.md","18d487588a7a6b53ca9ad5ceb9e30c7b425cbb8d058a02a330512ef157f5e199"],
15: ["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt","2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"],
16: ["cl1346_mtr_nuplan08_release_20261225\\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md","eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616"],
17: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],
18: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],
19: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\preconditions.py","f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"],
20: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\packing_gate.py","9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45"],
21: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\order_gate.py","1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed"],
22: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\f3_inputs.py","8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"],
26: ["cl1332_mtr_nuplan_118\\dev08_29m\\CLAIMS_HANDOFF_DEV08_29M.txt","69ca7b1e8818c1cc73cf354492cab3c2e957efbd0f7e47ea22d6843a11fb73d1"],
27: ["cl1332_mtr_nuplan_118\\dev08_29m\\CLAIMS_REQUEST_DEV08_F3_29M.txt","53326196a96e97a4aff6481115d892727adf986ddd8342e191bdbf7c72695cbd"],
31: ["cl1332_mtr_nuplan_118\\exec\\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md","32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4"],
36: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\REPORT_DEV08_PREP.md","b44f4e43bf216db6b45135d9ec2b57c0444471b706bc015a8d6b4f74ad92b810"],
37: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\REPORT_DEV08_I01_r2.md","25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77"],
40: ["cl1332_mtr_nuplan_118\\exec\\CLAIMS_PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.txt","ae724b3b11944c469bf0303c8b1fa46de95a80c96787ddbf07fcc97abe62c44f"],
43: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\CLAIMS_REPORT_DEV08_PREP.txt","c936168daf2c504d70837db294fcd42743f742f7d4b4f8ee83318c318be3bd80"],
44: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\CLAIMS_REPORT_DEV08_I01_r2.txt","e42c0baa2dfa2fb86ee7939c1b03c017191d8c37c681b7955c2d35e73fb37e00"],
54: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\GAPS_08.tsv","bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99"],
62: ["cl_mainline_coord_resume_20261226\\takeover\\P12_AND_DEV08_EXECUTORS_29N.md","37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"],
63: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt","f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0"],
66: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\index_mtr_ledger.py","f81198cc1dc11c0f6db8e229508e2a2c2e6be9c2757b30cc5cb2364d68eb379e"],
67: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\wfledger\\history.py","14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"],
68: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\wfledger\\ledger.py","feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567"],
69: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\wfledger\\storage.py","3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"],
70: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\cl807_forward.py","2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d"],
71: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\gate08.py","100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0"],
72: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\pack08.py","78e11c91f78db2afc7c614bc824f5aaf055b21990cd2c0dc3670e556eb1234fd"],
74: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\basis_j.py","96656467878a1c7a9a61c6d1bbbcfa3928e29ab263002919a00d2992436a70b8"],
75: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\joint08.py","030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850"],
81: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_ADMIN.json","48dd8312b5c5d094d338300d82ff929837bdcec9ab76f02251a359aa31ce03e3"],
82: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_REQUEST.tsv","af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba"],
88: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\HANDOFF_C125.md","4d3729d388004e40eebc3ec430c082c57fb1dda9eacb87c8e85380988b5ec02d"],
89: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\CLAIMS_HANDOFF_C125.txt","d64736c91a6116cc329f505d140b24b436ccc41bfe14680003c638bd57ec133c"],
90: ["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_ORIGIN_AND_SETUP_29N.md","30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be"],
91: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt","f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df"],
103: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\audit_r.py","1e7130afeda2f46dff9c9fdf7e12d7089f7adc754e14be2b7f01ab45622056ff"],
107: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\HANDOFF_READY_08.md","6c6649692f5ec5f573de232d1b836cdf259bd8236e5409cbc8ba40eb77fec91e"],
108: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\CLAIMS_HANDOFF_READY_08.txt","c34f499ee152464c37889e8450898c445cbd79c767a6680fa90a75c7ed8060ee"],
109: ["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_SIGN_AND_ENGINE_29N.md","201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"],
110: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt","84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"],
111: ["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_primary29h.json","e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"],
112: ["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_primary_29n.json","4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"],
113: ["cl_mainline_coord_resume_20261226\\takeover\\records\\signed_heldout_29n.json","30f1d64fdc49ebc26f069d52fff8b696c4ff44b597236743c2daf1d65eb3de8a"],
114: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\intake_d.py","bad643648615067a5dbead219862a77e966f64891e985c7b687b9b5c183270f0"],
115: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\records\\display_first.json","8356e26a20f068a8621e397218d287c6bec69380def05bd3d8ae149a55ebd97f"],
116: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\records\\display_first.ps1","674e77ae3d50d0ec3b8e0fbdf0014149e13b690ed60f73046e78a7dc6f01dd11"],
117: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\records\\display_arguments.ps1","0b08f8cd4e1cc401a1914de4282060cb5f8f8309612a0bc96707986cd593199f"],
118: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\records\\intake_d.txt","d1ff776d369bddc4b26600f065a3b6c145d075dc8c340617babe6d2afa402e0a"],
119: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\records\\display_arguments.txt","41f37a806ebd7e77e7e972784615c85fdac13201e5233e8ef7a1914b7789e9ec"],
120: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\records\\display_note.txt","9734f7ec2275d0409d810214d3b059838835545480f0428bcbdc9513c9092e03"],
121: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\records\\display_quoted.ps1","59eff59ab99de9635e62cdda5160e2a204b557a561ba134a4535c4d6386a6f4a"],
122: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\records\\display.diff","514632ac6dc30b12be285a529417a88111ab786fad0e6f0955fe25ab8776e94b"],
123: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\records\\display_quoted.txt","b1dbcefa7b05f2a15f281a14965338df1bf614d55aba14f3eea57484cea4adf6"],
124: ["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],
125: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\paper_d.py","f4c241ed16b86c2411946d6e5001774dc0d2930bdaf0165f871b8e147d496015"],
126: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\front_d.py","b90fd0c3b557eae03de7066419fa5a382f035225332058bf8748da7db3138b8b"],
127: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\build_d.py","d1a1948293eb23c8e9ddbb2bc707bc8f5c6fd7f17dc4e35100d7e304ec34ea37"],
128: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\verify_d.py","57936a0fcb1e8461b4e64cbe614d7fa16361b65a01ad8fdfea7ab4ea7e7f942c"],
129: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\PLAN_NEXT_08.md","93461af85ca34191d208ba237a341a9100df5da951aab2aa20fbf6065e22e86f"],
130: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\CLAIMS_PLAN_NEXT_08.txt","4596da1ca658f91c3a5e0098f4a18b0ee8a877110059dfa471453f5c793397f5"],
131: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\records\\gate_plan_d.txt","ccf663e4d9cffa7320ee080946bfd04a611894c64aac72696d5312cf85be4211"],
132: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\overlay08\\mtr_binding.py","d1cadda161afa137e3983e1ce518165851b78a266d387dc9187de0d71713326f"],
133: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\overlay08\\dev08_entry.py","971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c"],
134: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\overlay08\\observer.diff","585f3970f68e572bfe145fcb7cc7eae55213512e88c6460ed6785fc2bb2a93fb"],
135: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\overlay08\\BINDINGS_08.json","00a673de5aef6d88e0a6b165556f3588329c3b5c9d35becd4b036e3f5141d7c4"],
136: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\DEV08_PC.zip","816f3bef99e2e04dcb0ff765387bc6225417c1f4d72d64704bdeb561a80028ef"],
137: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\VERSIONS_08.json","7d928ac3b4606ae1efc44f5d0bdebc3c7078c93edb74ecd5716e2bb4ad59a34c"],
138: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\records\\build_d.txt","1a73fc9b8b5ba2f9b86361a7ab16593d8e77c34f805381b2d8491f6dc43a8582"],
139: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\records\\verify_d.txt","8dd37ecd6ddeb3d0cbab47661711a590b208dfd2cfdaf9ec6d24404234ef7075"],
}
order=[109,110,90,91,107,108,3,4,5,1,2,15,54,82,88,89,81,75,62,63,111,112,113]
extra=[7,8,10,16,17,18,19,20,21,22,26,27,31,36,37,40,43,44,66,67,68,69,70,71,72,74,124,126]

here=Path(__file__).resolve().parent
root=here.parents[4]
self_hash,journal_hash=sys.argv[1:]
log=here/'records'/'codex_d.json'
def eq(label,actual,expected):
    print(label,'observed=',actual,'expected=',expected,flush=True)
    if actual!=expected:raise SystemExit(1)
def confirm(file,h):
    eq(file.name,sha256(file.read_bytes()).hexdigest(),h)
confirm(Path(__file__),self_hash)
confirm(log,journal_hash)
events=json.loads(log.read_bytes())
eq('range',[events[0]['tag'],events[-1]['tag']],['firstD','observationsD'])
print('SOURCE Codex in-turn shell requests plus apply_patch target lists from next_n only; no SSH history. Full exact cmd and reported exit in codex_d.json.')
print('Tool return extraD was truncated by display cap; nonterminating parameter error despite process exit zero. The original returned text is stored in display_first.json.')
files=defaultdict(set)
shell_risk=[]
power=re.compile(r'(?i)(?:^|[\s|;(){}&])(?:rm|rmdir|mv|del|rd|ren|erase|kill|move|remove-item|clear-content|set-content|out-file|move-item|rename-item|stop-process|start-process|start-job|invoke-command|invoke-expression|invoke-webrequest|start-service|stop-service|ssh|scp|rsync|sudo|sftp|chmod|curl|taskkill|pkill|dd)(?=\s|$)')
def shell(label,cmd):
    for n,line in enumerate(cmd.splitlines(),1):
        stripped=re.sub(r"""'[^']*'|"[^"]*" """.strip(),' ',line)
        stripped=stripped.replace('2>&1','').replace('*>&1','')
        if power.search(stripped) or '>' in stripped:
            shell_risk.append((label,n,stripped))
    for i,(path,h) in refs.items():
        if path in cmd:
            files[i].add(label+' direct')
for j,e in enumerate(events,1):
    tag='D%02d'%j
    if 'add' in e:
        print(tag,'add only',e['add'])
        for file in e['add']:
            p=str((here/file).relative_to(root))
            for i,(path,h) in refs.items():
                if path==p:files[i].add(tag+' add')
        continue
    eq(tag+' '+e['tag']+' process exit',e['exit'],0)
    shell(tag,e['cmd'])
    if e['tag']=='extraD':print(tag,'display formatter parameter error, see separate evidence')
    if e['tag']=='intake_d.txt':
        for i in order:files[i].add(tag+' intake')
    elif e['tag']=='gate_plan_d.txt':
        for i in refs:
            if i<=128 and i!=103:files[i].add(tag+' document pins')
        files[129].add(tag+' read')
        files[130].add(tag+' receipt')
    elif e['tag'] in ('build_d.txt','verify_d.txt'):
        for i in extra+[81,114,127,129,130]:
            files[i].add(tag+' bound')
        for i in range(132,138):
            files[i].add(tag+(' create' if e['tag']=='build_d.txt' else ' read'))
        if e['tag']=='verify_d.txt':files[75].add(tag+' comparison')
    elif e['tag']=='display_arguments':files[115].add(tag+' diagnose')
    elif e['tag']=='display_quoted':
        for i in (7,8,31,16,10,19,67,68):files[i].add(tag+' view')
for i in (116,117,121):
    shell('PS'+str(i),(root/refs[i][0]).read_text(encoding='utf-8-sig'))
print('shell deletion/signal/remote/overwrite candidates',shell_risk)
dangerous=[]
for i in (114,125,126,127,128,132,133):
    p=root/refs[i][0]
    tree=ast.parse(p.read_bytes())
    for node in ast.walk(tree):
        if isinstance(node,ast.Call):
            name=ast.unparse(node.func)
            leaf=name.split('.')[-1]
            if leaf in {'open','mkdir','ZipFile','writestr','write','compile','exec','run'}:
                print('python review C%d:%d'%(i,node.lineno),name)
            if leaf in {'unlink','move','replace','delete','rmtree','rmdir','rename','remove','kill','signal','system','popen','Popen','connect','write_bytes','write_text','chmod','truncate'}:
                dangerous.append((i,node.lineno,name))
print('Python candidates for manual classification',dangerous)
print('Excluded internals: Python/PowerShell runtimes, system modules, original v6 checker dependencies and its internal reads. No expansion beyond named ordinary sources. No server calls.')
print('Manual completion: operation after observationsD incl journal/scan, receipt generation and final delivery are outside the frozen range. No fresh state check is inferred.')
print('Actual number of observation/expected lines from retained logs:')
for i in (118,131,138,139):
    xs=(root/refs[i][0]).read_text(encoding='utf-8-sig').splitlines()
    print(i,'lines',len(xs),'pairs',sum('observed=' in v and 'expected=' in v for v in xs))
premises={0: [1,2,3,4,15,54,62,63,82,88,89,90,91,107,108,109,110,111,112,113,118,124],
          1: [7,8,17,18,19,20,21,22,26,27,31,36,37,40,43,44,54,66,67,68,69,70,71,72,75,81,82,88,107,109,126,127,132,133,134,135,136,137,138],
          2: [3,8,17,18,19,22,37,66,67,68,69,70,75,81,109,126,127,128,129,130,131,132,133,134,135,136,137,138,139],
          3: [3,115,116,117,119,120,121,122,123]}
bg={10,16,74}
tab=here/'records'/'premises_d.tsv'
with tab.open('x',encoding='utf-8',newline='') as t:
    print('ref\trole\tclaim\tpath\tsha256\tevidence_source',file=t)
    for i,(p,h) in sorted(refs.items()):
        links=[str(j) for j,members in premises.items() if i in members]
        role='前提' if links else '背景' if i in bg else '工具'
        print('C%02d'%i,role,','.join(links) or '-',p,h,','.join(sorted(files[i])) or 'supplement',sep='\t',file=t)
    for row in (root/refs[4][0]).read_text(encoding='utf-8-sig').splitlines():
        name,h=row.split()
        if name in ('research-core','research-analysis'):
            print('07','前提','0',Path.home()/'.codex'/'skills'/name/'SKILL.md',h,'intake bound version',sep='\t',file=t)
    print('DIR','工具','-',here/'records','-','D04 mkdir',sep='\t',file=t)
    for key,path,h in [('J',log,journal_hash),('A',Path(__file__),self_hash),('T',tab,'-'),('OUT',here/'records'/'audit_d.txt','-')]:
        print(key,'工具' if key=='A' else '前提','-' if key=='A' else '3',path,h,'journal and scanner',sep='\t',file=t)
print('Unlinked refs',sorted(set(refs)-set(files)))
print('Premises table',tab.name,sha256(tab.read_bytes()).hexdigest())
print('No SSH log ranges. Absent evidence is unverified within the stated sources only.')
confirm(log,journal_hash)
confirm(Path(__file__),self_hash)
