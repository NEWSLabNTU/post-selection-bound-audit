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
 "3232": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "3233": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 "3239": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 "3248": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "3286": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "3288": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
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
 "3552": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/one_block.py",
  "384bdf89c4306c8112ba58ff793ce78d7781b8244c3a18d76a80c2368855a472"
 ],
 "3553": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/cap_cost.py",
  "12fa1c3b84005c4cf4911ccfd2c7cf22cb77eda536ad5adc41d39f64cc8ac341"
 ],
 "3558": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/cost_2.txt",
  "abd2ceb9a9f61a1cba06ed00dcc752e4e88c2c32cd4197b61e95bbec4aff91a3"
 ],
 "3559": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/cost_4.txt",
  "08a0832fb4f4ee44aa6b6385cd847d33bc90f7e5bc2f909385783b7454eae0d3"
 ],
 "3560": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/cost_8.txt",
  "bb6873c7647115513363ab731a70f359e3053fea09c3a563f9634f344eb36831"
 ],
 "3567": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/HANDOFF_COST_29K.md",
  "eea8174b9a155a9f5753aa18a5344b0339b35cd4f9ed2f662199fcc8af333045"
 ],
 "3568": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/CLAIMS_HANDOFF_COST_29K.txt",
  "39364c474b32933a4ffb87c829b02a98986fcfd58587143858ef0c69b60454b2"
 ],
 "3570": [
  "cl_mainline_coord_resume_20261226/takeover/P12_PC_INNER_BAND_29K.md",
  "2d912b598e68321797555535956938e4fd3d0c2a7dfbf943b87f6abed91082a1"
 ],
 "3571": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_PC_INNER_BAND_29K.txt",
  "47d887a77f38d7aa14242d302ea27fed1c30ad01f4189c3320d5f9d8e69a0f28"
 ],
 "3572": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/plane_29d.py",
  "9a614677395284455cf1055c61ae5ee19bb7f4311483b481740fbb0e2353bacb"
 ],
 "3573": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_band_k/band_k.py",
  "b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659"
 ],
 "3574": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/zero_inner_band.py",
  "cbcc0ff57c491c5a90053c4b6c1097c92d0ad162f5b146bae5c46ec745399ffd"
 ],
 "3575": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/zero_inner_band.txt",
  "01ae8a98e4a2d57cbad94a64e36c96f1d6b3350863f2ac7e12d7d82be5353023"
 ],
 "3576": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/build_join.py",
  "3ed2acf01fdcb9afa479664762669f1a00f0f448b4ddacc2ee577c4caee4283d"
 ],
 "3577": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/records/build_join.txt",
  "6fb10029594959715b694148e7d795a72f10bb659d7088fafa1794ea1e355d4f"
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
 "3581": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/compare_join.py",
  "807b040f15c491010ece8602b4c7f9265571d0afdc09b72e08108624c7a10247"
 ],
 "3582": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/cap_join.py",
  "720d8d71b70da2a6f9d4a5dcc06d810996033fdd1f2f6c1afa36c988e6a7d3ed"
 ],
 "3583": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/gate_join.py",
  "2fe436de7dfc992158ec960021830ce28fcb53cc73cc80a092533d5ec27c5382"
 ],
 "3584": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/PLAN_JOIN_29K.md",
  "810ceff989249392925b706547d3969ecdcecf10c765acc5c2e940af5a832452"
 ],
 "3585": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/CLAIMS_PLAN_JOIN_29K.txt",
  "31f21b5d4184e9f70ce923b2d6ff6c9c190fba02395c1fa30f1cff9b0438e15a"
 ],
 "3586": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/records/gate_plan_join.txt",
  "a83acb1d97408b7be73f3b75bba8ef607896294a0a5384a149b4e7f0cdcdfba1"
 ],
 "3587": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/records/join_2.txt",
  "34a5d557060da45e82e9fab12c9277b74812738835452c532a5c95ea34f61d1f"
 ],
 "3588": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/records/join_4.txt",
  "70c93e2777a1ca742f0f5d32c42fee40fcdac2fc916a43fc441dbf240c0bb53b"
 ],
 "3589": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/records/join_8.txt",
  "7b7c6388b62c0dc7fb8a052e0fe4cc6768b033ee661b98d9a32eb9a82c867cc4"
 ],
 "3590": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/records/join_base.txt",
  "7f3edfc9833fd9445729f9afb8e4b0f33eb251e2edc6915bb4307b506e5a3811"
 ],
 "3591": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/records/join_joined.txt",
  "6f9f502b33f44361a0b85f787bb4e6f764da080191c4465401c8b7d6b0d43030"
 ],
 "3592": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/records/session_join.json",
  "01cf2efe4043b78a8cbb8cd01b909b39e213a70da1a82aacdc82d646fe7f3030"
 ],
 "4927": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/doc_r2/HANDOFF_P12_INNER_PC_R2.md",
  "37fe3b946da1dc273295b46afb510de1fe4e01bd2e61e19b5d6654c69cba15aa"
 ],
 "4928": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/doc_r2/CLAIMS_HANDOFF_P12_INNER_PC_R2.txt",
  "28c08fed7e17c2bfb742addebd1f619c06acc71311eaa377346e59e0f53178b1"
 ],
 "4934": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_band_k/NOTES.txt",
  "1f481640574b7532a52223828e30575a1ccc967d9418b154952e390dd918e322"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
rec=json.loads('\n'.join(raw(3592)))
ck('Codex own thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('revision turn',rec['turns'],['01a2bfd4-1a05-77e0-86be-86e90e61794b'])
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
            if not (path.is_relative_to(D) or path==D.parent/'efficiency'/'zero_inner_band.py' ) or kind not in ('add','update'):outside.append(i)
            edits+=1
            print('file',i,it['id'],kind,path.relative_to(T))
ck('nonzero or incomplete shell commands',other,[])
ck('no draft edits',changes,[])
ck('destructive or remote matches',bad,[])
ck('other patch or unguarded output',outside,[])
print('events',len(items),'commands',cmds,'additions',edits-len(changes),'draft edits',len(changes))



print('unmatched tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}))
print('not covered: V8, runtime internals and nested processes, events after capture, other sessions')
# Remaining planned single-field challenges on copies of the saved observations.
# No import of either implementation and no replay.
def events(lines,tag):
    return [json.loads(x.split(' ',1)[1]) for x in lines if x.startswith(tag+' ')]
eight=raw(3589)
old=events(raw(3560),'setup')[0]['first']
draw=json.loads(next(x for x in eight if x.startswith('same first draw observed ')).split(' observed ')[1].split(' expected ')[0])
def challenge(k,v,w,e):
    ck(k+' original',v,e)
    print(k,'altered value',w,'unchanged reference',e)
    ck(k+' altered equality',w==e,False)
challenge('first draw',draw,[draw[0]+1]+draw[1:],old)
rows=events(eight,'measurement')
acc=rows[0]['counts']['accept']
challenge('one less accept',acc,acc-1,2)
steps=[x['step'] for x in rows]
challenge('missing phase',steps,steps[:-1],['point','first'])
def count(i):return next(x['undefined'] for x in events(raw(i),'equiv') if not x['defined'])
u=count(3591)
challenge('undefined count',u,u+1,count(3590))
out=['id\trole\tsource\tpath\tsha256']
for key,(p,h) in ref.items():
    i=int(key)
    if i in (3295,3296,3479,3574,3576,3581,3582,3583):role='工具'
    elif i in (3202,3519,3553,3567,3568,4927,4928,4934):role='背景'
    elif i in (3570,3571,3575,3577,3584,3585,3586):role='前提 J1'
    elif i in (3552,3558,3559,3560,3587,3588,3589):role='前提 J2'
    elif i in (3590,3591):role='前提 J3'
    elif i==3592:role='前提 J4'
    else:role='前提 J1–3 原程序及联调接入'
    origin='event' if Path(p).name in opened else 'bound/internal'
    out.append('\t'.join([key,role,origin,p,h]))
for p,role in [(Path(__file__),'工具'),(R/'audit_join.txt','前提 J4'),(R/'premises_join.tsv','前提 J4'),
               (D/'HANDOFF_JOIN_29K.md','交付'),(D/'CLAIMS_HANDOFF_JOIN_29K.txt','工具'),(R/'gate_end_join.txt','工具')]:
    out.append('\t'.join(['tail',role,'after capture, administrative only',str(p.relative_to(T)),'see receipt']))
p=R/'premises_join.tsv'
with p.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')
