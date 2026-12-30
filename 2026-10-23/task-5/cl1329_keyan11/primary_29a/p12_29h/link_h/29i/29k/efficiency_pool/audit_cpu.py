from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import json,re
ref={
 "3202": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3233": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 "3248": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "3286": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "3295": [
  "cl958_reviewer_tools_v6/r3/commit_gate.py",
  "784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"
 ],
 "3296": [
  "cl958_reviewer_tools_v6/r3/review_rules.py",
  "1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"
 ],
 "3479": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/pages_j.js",
  "ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d"
 ],
 "3519": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "3573": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_band_k/band_k.py",
  "b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659"
 ],
 "3578": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/plane_29d.py",
  "686508b0dd134109879aadfaa65a8340c3c07321d6c885f622d3f36855464bd2"
 ],
 "3579": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/reduce_29g.py",
  "b283eaf49b70d0a3200b73e97508e983181b5f8fad5af0b8c96e55ab1beea85f"
 ],
 "3580": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/paired_h.py",
  "eadb285d49669a17c8a59525f114bc458cab9937674955bfce19b7a2f34423e2"
 ],
 "3600": [
  "cl_mainline_coord_resume_20261226/takeover/P12_CPU_PLAN_29K.md",
  "e8f50769d2b4f58bc16b031744bf06cb81ddfdd509961aa2f3edfeb50b8dcad8"
 ],
 "3601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_CPU_PLAN_29K.txt",
  "5651a9afc4cceac10e68cb2e8c9c0a55cf4771abaf111261297f71ed891d1f43"
 ],
 "3602": [
  "cl_mainline_coord_resume_20261226/takeover/p12_projection_k/plane_29d.py",
  "a8791fe865c4a3e27586d922af867e190723dbda6f94809a855957a72baf4c24"
 ],
 "3603": [
  "cl_mainline_coord_resume_20261226/takeover/p12_projection_k/HANDOFF_P12_PROJECTION_PC.md",
  "b99c09fe25ac955f831fdf9f1d80b8921e74bd6d18520dee071dd70ff57478b7"
 ],
 "3604": [
  "cl_mainline_coord_resume_20261226/takeover/p12_projection_k/CLAIMS_HANDOFF_P12_PROJECTION_PC.txt",
  "153f5e628cabf16bfb1d659d799f9660524c5692d2d45e0f683d1687ad01de5c"
 ],
 "3605": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/HANDOFF_JOIN_29K.md",
  "608376765ba165d097819e1a2f77039141b39a97b52ae65b0ba82dce69756710"
 ],
 "3606": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/CLAIMS_HANDOFF_JOIN_29K.txt",
  "058180febe7525ae1d716c95bb6f41d837d2d61764b801670d256169bb59f0c6"
 ],
 "3607": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/zero_cpu_k.py",
  "63d2800c961ea60b1fa4c0c6ec22406be657179a4bc3db946ab11064fc2a3e3a"
 ],
 "3608": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/records/zero_cpu_k.txt",
  "ceb91eae69b962786296c66cc13357ee776fb67403d7c672fda6b51eee2988aa"
 ],
 "3609": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/build_pool.py",
  "35945ef055ec359c92c5397374e5cc5eca9f989ae4d780e84a0abeb9ac7460de"
 ],
 "3610": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/records/build_pool.txt",
  "08506d83fe1684e7d7a9e0b1c7e06ef51cdf0616b3567f572bf4623caed04d5a"
 ],
 "3611": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/plane_29d.py",
  "76d30b76a7593dbb38bc03bac84b554d1e018d870929d15250cad2ccfc352555"
 ],
 "3612": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/paired_pool.py",
  "bb97fbd8f32572d2bc785a7bc6027c6ce909dba6cc8e911c00e06c3a01523dd1"
 ],
 "3613": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/pool_parts.py",
  "f684b3a5b383d44fd2d9b5baa319b4e7adc4232f4d13b2f46ca0ced004f701e2"
 ],
 "3614": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/verify_cpu.py",
  "81cc73f75b694c3ae9838be8600afc09a7cb8825b87ccfaf722850f920fb7a0f"
 ],
 "3615": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/cap_cpu.py",
  "9112adfe1349e4879f3fda6da52d8298b696ed66374f3739dd2586024bb53c64"
 ],
 "3616": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/gate_cpu.py",
  "2fe436de7dfc992158ec960021830ce28fcb53cc73cc80a092533d5ec27c5382"
 ],
 "3617": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/PLAN_CPU_29K.md",
  "6c9c052c733fe79e395f37be5e9cd8690b3a15236fac5ec91400a40b916e7915"
 ],
 "3618": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/CLAIMS_PLAN_CPU_29K.txt",
  "49a50a84576faf0b09441381bb5a988338d197b8d8895d5d0eb471d59a4c56be"
 ],
 "3619": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/records/gate_plan_cpu.txt",
  "354c9c84f55a57a84ceabf09fdb0f2ff76cf63d6a9eca0407a1d147752cf585e"
 ],
 "3620": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/records/cpu_proof.txt",
  "28fc9bd41f1006401c9abff8277ec47710d67adadfe7e077c8535c57142d1536"
 ],
 "3621": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/records/cpu_defined.txt",
  "fbd3feed638bcf432195d47a8af9fb27ba7be9c6fe0d2f87c1ec1cbaaf2f56b1"
 ],
 "3622": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/records/cpu_empty.txt",
  "46e559f61976f23f304d993efeaf59203cc0a32a56ad029f9799fd0876be3953"
 ],
 "3623": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/records/session_cpu.json",
  "b175c00366a0caffcb303bef864e4d4d2adbd09c49905717584b9f061c307d5b"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
rec=json.loads('\n'.join(raw(3623)))
ck('Codex own thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('revision turn',rec['turns'],['01a2bfe1-5a45-7f61-b627-a11459fbe3bd'])
ck('collector pre post',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
ck('oldest page',rec['pages'][-1]['more'],None)
print('SOURCE',rec['source'],'turns',rec['turns'],'pages',len(rec['pages']))
items=[it for page in rec['pages'][::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('nonduplicate event ids',len(set(it['id'] for it in items)),len(items))
cmds=edits=0;changes=[]
bad=[];other=[];outside=[];opened=set()
rx=r'(?i)(?<![\w.-])(?:rm|del|erase|rmdir|rd|mv|ren|kill|format|scp|sftp|ssh|netsh|ssh_log\.py|sudo|curl|wget|Remove-Item|Rename-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Start-Process|Invoke-WebRequest|Invoke-RestMethod|Invoke-Command|git\s+(?:clean|reset|push|checkout|restore))(?![\w.-])'
base=T/'cl1329_keyan11/primary_29a'
for i,it in enumerate(items,1):
    if it['type']=='commandExecution':
        cmds+=1
        cmd=it['command'].split(' -Command ',1)[-1]
        matches=re.findall(rx,cmd)
        if matches:bad.append((i,matches))
        if it['exitCode']!=0 or it['status']!='completed':other.append((re.findall(r'python -B -X utf8 ([a-z_]+\.py)',cmd),it['status'],it['exitCode']))
        if "Out-File" in cmd and ('-NoClobber' not in cmd or 'records/' not in cmd):outside.append(i)
        hits=re.findall(r"[\w./-]+\.(?:txt|py|md|js|json)\b",cmd)
        opened.update(Path(x).name for x in hits)
        print('command',i,it['id'],it['exitCode'],sorted(set(hits)),matches)
    else:
        for ch in it['changes']:
            path=Path(ch['path'])
            kind=ch['kind']['type']
            opened.add(path.name)
            if kind!='add':changes.append((kind,path.name,ch['kind'].get('move_path')))
            if not (path.is_relative_to(D) or path==D.parent/'efficiency_join'/'zero_cpu_k.py' ) or kind not in ('add','update'):outside.append(i)
            edits+=1
            print('file',i,it['id'],kind,path.relative_to(T))
ck('nonzero or incomplete shell commands',other,[])
ck('no draft edits',changes,[])
ck('destructive or remote matches',bad,[])
ck('other patch or unguarded output',outside,[])
print('events',len(items),'commands',cmds,'additions',edits-len(changes),'draft edits',len(changes))



print('unmatched tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}))
print('not covered: V8, runtime internals and nested processes, events after capture, other sessions')
out=['id\trole\tsource\tpath\tsha256']
for key,(p,h) in ref.items():
    i=int(key)
    if i in (3295,3296,3479,3607,3609,3614,3615,3616):role='工具'
    elif i in (3202,3519,3603,3604,3605,3606):role='背景'
    elif i in (3600,3601,3608,3610,3617,3618,3619):role='前提 P1'
    elif i in (3602,3578,3611,3620):role='前提 P2'
    elif i in (3580,3612,3613,3621,3622):role='前提 P3'
    elif i==3623:role='前提 P4'
    else:role='前提 P2 P3 原程序与依赖'
    origin='event' if Path(p).name in opened else 'bound/internal'
    out.append('\t'.join([key,role,origin,p,h]))
for p,role in [(Path(__file__),'工具'),(R/'audit_cpu.txt','前提 P4'),(R/'premises_cpu.tsv','前提 P4'),
               (D/'HANDOFF_CPU_29K.md','交付'),(D/'CLAIMS_HANDOFF_CPU_29K.txt','工具'),(R/'gate_end_cpu.txt','工具')]:
    out.append('\t'.join(['tail',role,'after capture, administrative only',str(p.relative_to(T)),'see receipt']))
p=R/'premises_cpu.tsv'
with p.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')
