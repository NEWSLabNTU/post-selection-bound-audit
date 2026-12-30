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
 "3231": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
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
 "3260": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py",
  "91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949"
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
 "3319": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "3325": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/wait_next.txt",
  "2da2667fa770a68cb64ba37633ee81a58e2487d2d55da07d52d480dba31e9322"
 ],
 "3371": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/HANDOFF_FULL_NEXT.md",
  "a3ca0be1a7e206e6f5a2099b93bdd3ce397496d109dc1dca3320494c934fe29e"
 ],
 "3458": [
  "cl1329_keyan11/primary_29a/block_29g/HANDOFF_BLOCK_29G.md",
  "dfd95c5b685687520fe0f6b519698b055cf0a96a09073148fd8d162178f5a633"
 ],
 "3460": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/HANDOFF_PLANE_29D_r2.md",
  "5f204999c1a3d9725ae69f523d7a8bd05ac0fab0ffe19c3ff64ae968928ffcad"
 ],
 "3479": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/pages_j.js",
  "ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d"
 ],
 "3500": [
  "cl_mainline_coord_resume_20261226/takeover/P12_METER_FIRST_29K.md",
  "2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f"
 ],
 "3501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_METER_FIRST_29K.txt",
  "6f541b36c76c5953641397975a030a6af2b72811266b241cbe7fa126c7277362"
 ],
 "3519": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "3526": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/HANDOFF_METER_29K_r2.md",
  "50ca4b371fc85ae4cf8ce9a72a21f8c95896c55fc458df88db5589a28cbddb6c"
 ],
 "3529": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/CLAIMS_HANDOFF_METER_29K_r2.txt",
  "f5e54b36a8db40f6cc30e1e5565b4dfc73a45c2bab3d435479ede8f552686a7a"
 ],
 "3550": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/zero_cost.py",
  "4ebb926713af891b30840f3f5fd0ead875e1b0b01370e630e7a9a84e3824d175"
 ],
 "3551": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/zero_cost.txt",
  "f753fb0778340eed8cbbed45dd095ff04a794d133a2b8858777adb882ad18f2c"
 ],
 "3552": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/one_block.py",
  "384bdf89c4306c8112ba58ff793ce78d7781b8244c3a18d76a80c2368855a472"
 ],
 "3553": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/cap_cost.py",
  "12fa1c3b84005c4cf4911ccfd2c7cf22cb77eda536ad5adc41d39f64cc8ac341"
 ],
 "3554": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/gate_cost.py",
  "2fe436de7dfc992158ec960021830ce28fcb53cc73cc80a092533d5ec27c5382"
 ],
 "3555": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/PLAN_COST_29K.md",
  "384cb7eca94ef6d89acea0c3e5a040a7bdf436bb178880a06889478902e6745a"
 ],
 "3556": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/CLAIMS_PLAN_COST_29K.txt",
  "cd1c205f92c3b9b6807862baab458a83fdcd3c1fa829ca0d6799194716e3fc2f"
 ],
 "3557": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/gate_plan_cost.txt",
  "dcd818dd1ebaf2d51efb48798ba293a305e6e057e3edfe12369caa564d853d5f"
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
 "3561": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/report_cost.py",
  "02ac4507f12f6179c9db479b4f2b86b973ec59bab3918812ef8b851baea9d40c"
 ],
 "3562": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/report_cost.txt",
  "8642f7eb51cc3f23bdd8dc570d3fa433571931383e63296358bd9aaca86cbf8f"
 ],
 "3563": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/session_cost.json",
  "b664a0a4a51f648fef422977b88fedcb0c63c0469657198acf039901c9224db4"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
rec=json.loads('\n'.join(raw(3563)))
ck('Codex own thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('revision turn',rec['turns'],['01a2bfcc-af64-7e22-a2bd-e686e2431004'])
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
            if not (path.is_relative_to(D) ) or kind not in ('add','update'):outside.append(i)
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
    if i in (3295,3296,3479,3550,3554,3561):role='工具'
    elif i in (3202,3519,3458,3460,3231):role='背景'
    elif i in (3500,3501,3526,3529,3551,3555,3556,3557,3325,3371):role='前提 E1'
    elif i in (3552,3553,3558,3559,3560,3562):role='前提 E2 E3'
    elif i==3563:role='前提 E4'
    else:role='前提 E2 E3 依赖与调用'
    origin='event' if Path(p).name in opened else 'bound/internal'
    out.append('\t'.join([key,role,origin,p,h]))
for p,role in [(Path(__file__),'工具'),(R/'audit_cost.txt','前提 E4'),(R/'premises_cost.tsv','前提 E4'),
               (D/'HANDOFF_COST_29K.md','交付'),(D/'CLAIMS_HANDOFF_COST_29K.txt','工具'),(R/'gate_end_cost.txt','工具')]:
    out.append('\t'.join(['tail',role,'after capture, administrative only',str(p.relative_to(T)),'see receipt']))
p=R/'premises_cost.tsv'
with p.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')
