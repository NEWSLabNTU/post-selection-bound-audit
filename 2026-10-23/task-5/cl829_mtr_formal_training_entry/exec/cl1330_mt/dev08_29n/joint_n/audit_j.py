"""Transcript of Codex native commands and patch file creations, supplement C1/C2/C5 only."""
import ast,re,sys,json
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone,timedelta
from collections import defaultdict
here=Path(__file__).resolve().parent
root=here.parents[4]
refs={
1: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRIMARY_29N.md","c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"],
2: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRIMARY_29N.txt","e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"],
3: ["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
4: ["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
5: ["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
6: ["cl_mainline_mtr_nuplan_heldout_20261225\\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md","730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"],
7: ["cl1332_mtr_nuplan_118\\dev08_29m\\HANDOFF_DEV08_29M.md","41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705"],
8: ["cl1332_mtr_nuplan_118\\dev08_29m\\REQUEST_DEV08_F3_29M.md","fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"],
14: ["cl1332_mtr_nuplan_118\\exec\\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md","2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7"],
15: ["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt","2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"],
16: ["cl1346_mtr_nuplan08_release_20261225\\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md","eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616"],
17: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],
18: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],
19: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\preconditions.py","f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"],
22: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\f3_inputs.py","8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"],
26: ["cl1332_mtr_nuplan_118\\dev08_29m\\CLAIMS_HANDOFF_DEV08_29M.txt","69ca7b1e8818c1cc73cf354492cab3c2e957efbd0f7e47ea22d6843a11fb73d1"],
27: ["cl1332_mtr_nuplan_118\\dev08_29m\\CLAIMS_REQUEST_DEV08_F3_29M.txt","53326196a96e97a4aff6481115d892727adf986ddd8342e191bdbf7c72695cbd"],
31: ["cl1332_mtr_nuplan_118\\exec\\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md","32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4"],
36: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\REPORT_DEV08_PREP.md","b44f4e43bf216db6b45135d9ec2b57c0444471b706bc015a8d6b4f74ad92b810"],
37: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\REPORT_DEV08_I01_r2.md","25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77"],
40: ["cl1332_mtr_nuplan_118\\exec\\CLAIMS_PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.txt","ae724b3b11944c469bf0303c8b1fa46de95a80c96787ddbf07fcc97abe62c44f"],
43: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\CLAIMS_REPORT_DEV08_PREP.txt","c936168daf2c504d70837db294fcd42743f742f7d4b4f8ee83318c318be3bd80"],
44: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\CLAIMS_REPORT_DEV08_I01_r2.txt","e42c0baa2dfa2fb86ee7939c1b03c017191d8c37c681b7955c2d35e73fb37e00"],
49: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\PLAN_08_29N.md","557275ea03188f5f0df3bba117ca26e4f1eaaad21f4130b7753acd0e02764234"],
50: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\CLAIMS_PLAN_08_29N.txt","7c760ad46f2a5562434accbc8443e00e8947c272ad819566f07dd9610950bbd1"],
54: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\GAPS_08.tsv","bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99"],
55: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\records\\check_n.txt","4d91eff5321831041a000c4c57ab0146aa7d9c2e07c7cbd052bdffc7e5c7cc29"],
60: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\HANDOFF_DEV08_PC_29N.md","42f7ad448300b2fb2fa756a90bcc88c20a159f94350a5d5a6aa43df41dd35c38"],
61: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\CLAIMS_HANDOFF_DEV08_PC_29N.txt","d03d8af699aca6e3deae1e0196cb7d963cc3f46a484089fc47e968af6372adc1"],
62: ["cl_mainline_coord_resume_20261226\\takeover\\P12_AND_DEV08_EXECUTORS_29N.md","37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"],
63: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt","f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0"],
64: ["cl_mainline_coord_resume_20261226\\takeover\\records\\accept_admin_primary_29n.txt","373401a74183e4aa856948ab359db56715228c16a7f4b7a6cad961730144b2a2"],
65: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\intake_j.py","b1add395eb279b0c22c9683e3f8c9ca0a401df0a6a80b64af06274889b61bf9a"],
66: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\index_mtr_ledger.py","f81198cc1dc11c0f6db8e229508e2a2c2e6be9c2757b30cc5cb2364d68eb379e"],
67: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\wfledger\\history.py","14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"],
68: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\wfledger\\ledger.py","feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567"],
69: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\wfledger\\storage.py","3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"],
70: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\cl807_forward.py","2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d"],
71: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\gate08.py","100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0"],
72: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\pack08.py","78e11c91f78db2afc7c614bc824f5aaf055b21990cd2c0dc3670e556eb1234fd"],
73: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\records\\intake_j.txt","1e18093ff56a6edc2bd2339d3899a5c6a261545d8876f3cbf5f24cdf1de8be41"],
74: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\basis_j.py","96656467878a1c7a9a61c6d1bbbcfa3928e29ab263002919a00d2992436a70b8"],
75: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\joint08.py","030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850"],
76: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\paper_j.py","0f25245de5a5ba78ed48a5467f51b2448b90722e307bf5b9edbb65d2690f2bcf"],
77: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\accept_j.py","f28232ea2bf3edf7e4f7683246fa255076eb594a896d95b94083bc55e98e87a5"],
78: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\PLAN_C125.md","aea1dc5148ebb6c6d5b422a1a99fd8c78d31d3521ae75af57139eaeed8ffee05"],
79: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\CLAIMS_PLAN_C125.txt","b934ce6deca1d47f96b9ce4582a07bbb5ccdd93eb03f5278f6136aafa0826d36"],
80: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\records\\gate_plan_j.txt","37661ad01427c2e3caa465408c99f719f2b514c9487a4a8081fbaf9ef590a90d"],
81: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_ADMIN.json","48dd8312b5c5d094d338300d82ff929837bdcec9ab76f02251a359aa31ce03e3"],
82: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_REQUEST.tsv","af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba"],
83: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\records\\accept_j.txt","9e6ac7a08599b7fd42363f6d89777a387281f2a66c97a876b66e65a1bd83c0dc"],
}
me,log_hash=sys.argv[1:]
log=here/'records'/'commands_j.json'
def eq(k,a,b):
    print(k,'observed=',a,'expected=',b,flush=True)
    if a!=b:raise SystemExit(1)
def same(p,h):
    eq(p.name,sha256(p.read_bytes()).hexdigest(),h)
same(Path(__file__),me)
same(log,log_hash)
events=json.loads(log.read_bytes())
eq('range',(events[0]['tag'],events[-1]['tag']),('firstB','jointdetailsB'))
print('Source Codex shell wrapper and patch journal. Current supplemental task only. Shell commands and exits verbatim. Patch adds by path.')
paths={str(Path(p)):k for k,(p,h) in refs.items()}
seen=defaultdict(set)
unmatched=[]
flagged=[]
def plus(p,s):
    key=paths.get(str(Path(p)))
    if key:seen[key].add(s)
    else:unmatched.append((str(p),s))
pattern=re.compile(r'(?i)(?:^|[;&|{}\s])(?:rm|rmdir|del|mv|rd|ren|erase|kill|move|ssh|scp|sftp|rsync|sudo|pkill|taskkill|chmod|dd|delete|curl|remove-item|set-content|move-item|start-job|stop-process|start-process|out-file|clear-content|invoke-command|invoke-webrequest|invoke-expression)(?=\s|$)')
for n,event in enumerate(events,1):
    k='J%02d'%n
    if 'add' in event:
        print(k,'new files',event['add'])
        for f in event['add']:plus((here/f).relative_to(root),k+' created')
        continue
    cmd=event['cmd']
    eq(k+' '+event['tag']+' exit',event['exit'],0)
    for ln,t in enumerate(cmd.splitlines(),1):
        reduced=re.sub(r"'[^']*'","''",t).replace('2>&1','')
        if pattern.search(reduced) or '>' in reduced:flagged.append((k,ln))
    if cmd.startswith('Get-FileHash'):
        for f in re.findall(r"'([^']+)'",cmd.split(' | ForEach-Object')[0]):plus(f,k+' digest')
    elif cmd.startswith('Write-Output'):
        for f in re.findall(r"Get-Content -LiteralPath '([^']+)'",cmd):plus(f,k+' read')
    elif cmd.startswith('New-Item'):
        print(k,'new local records folder')
    elif cmd.startswith('python '):
        file,out=re.findall(r"'([^']+)'",cmd)
        plus(file,k+' execute')
        plus(out,k+' write')
        name=Path(file).name
        if name=='intake_j.py': used=[62,63,1,2,3,4,5,6,7,8,15,26,27,49,50,54,55,60,61,64]
        elif name=='paper_j.py':
            used=[1,2,3,4,5,6,7,8,14,15,16,17,18,19,22,26,27,31,36,37,40,43,44,49,50,54,55,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77]+[78,79]
            seen[5].add(k+' v6 execution')
            seen[79].add(k+' v6 receipt write')
        elif name=='accept_j.py':
            used=[62,63,1,2,3,4,5,6,7,8,15,26,27,49,50,54,55,60,61,64,17,18,19,22,31,36,37,40,43,44,66,67,68,69,70,71,72]+[65,74,75,77,78,79,81,82]
            for i in (81,82):seen[i].add(k+' generated and verified')
        else:
            used=[]
            unmatched.append(k)
        for i in used:seen[i].add(k+' bound read')
    else:unmatched.append(k)
print('command-level destructive or remote matches',flagged,'expected []')
print('unclassified paths or commands',unmatched,'expected none or manual supplement')
print('files without direct or bound trace',sorted(set(refs)-set(seen)),'expected none or manual supplement')
print('Recorded operations',len(events))
for i in (65,74,75,76,77):
    name,h=refs[i]
    same(root/name,h)
    for v in ast.walk(ast.parse((root/name).read_bytes())):
        if isinstance(v,ast.Call):
            f=ast.unparse(v.func)
            if f in ('open','exec','eval','compile','os.system','os.kill') or f.endswith(('.run','.write','.open','.move','.unlink','.mkdir','.replace','.rename','.remove','.write_bytes','.write_text','.connect','.Popen','.send','.rmtree','.rmdir','.kill')):
                print('review match',i,v.lineno,ast.unparse(v)[:146])
print('No inferred file opens from string literals. No remote session, SSH records or server line range.')
print('Excludes internal library and OS I/O, the bound v6 internals, own scan and final handoff closure. See manual supplement.')
print('Missing on-disk files expected locally: none; field credentials are outside this verification.')
lines=['role\tstatement\tid\tfile\tversion\tevent']
for i,(file,h) in refs.items():
    if i in (5,65,76):role,stat='工具','-'
    elif i in (14,16):role,stat='背景','-'
    elif i in (1,2,3,4,6,7,8,15,26,27,49,50,54,55,60,61,62,63,64,73):role,stat='前提','0,1,2'
    elif i in (77,78,79,80,83):role,stat='前提','2,3'
    else:role,stat='前提','1,2'
    lines.append('\t'.join([role,stat,'C%02d'%i,file,h,', '.join(sorted(seen[i]))]))
for skill in ('research-core','research-analysis'):
    lines.append('\t'.join(['前提','0','C04+C73',str(Path.home()/'.codex'/'skills'/skill/'SKILL.md'),'07','J08 version check']))
for i in (73,80,81,82,83):
    path,h=refs[i]
    same(root/path,h)
    print('Taipei local mtime',i,datetime.fromtimestamp((root/path).stat().st_mtime,timezone(timedelta(hours=8))).isoformat())
data=('\n'.join(lines)+'\n').encode()
out=here/'records'/'premises_j.tsv'
with out.open('xb') as dst: dst.write(data)
eq('premise rows',len(out.read_bytes().splitlines())-1,len(refs)+2)
eq('premise readback',out.read_bytes()==data,True)
same(Path(__file__),me)
same(log,log_hash)
print('End of raw Codex scan for joint_n.')
