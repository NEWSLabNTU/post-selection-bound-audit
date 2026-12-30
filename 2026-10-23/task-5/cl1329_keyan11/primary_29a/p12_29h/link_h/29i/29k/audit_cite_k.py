from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[5]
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
 "3203": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "3231": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "3232": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "3239": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 "3250": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py",
  "86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a"
 ],
 "3259": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/weights_i.py",
  "08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906"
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
 "3307": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/custody_i.py",
  "771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6"
 ],
 "3319": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "3325": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/wait_next.txt",
  "2da2667fa770a68cb64ba37633ee81a58e2487d2d55da07d52d480dba31e9322"
 ],
 "3352": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/ab_collect_r2.py",
  "9cc86888907f7f932c53e1bd7b12ddb9089edbd0697d79c97c0c2ae425de2e33"
 ],
 "3353": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/autobot_next_r2.py",
  "241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c"
 ],
 "3361": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/records/verify_packets_r2.txt",
  "039ff2b0283b18128ef98d1b0b4790028f14d98e6011c5cb9582de5d3faabd30"
 ],
 "3404": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next_r2.py",
  "c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8"
 ],
 "3420": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "3426": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/runtime_open.tsv",
  "bf3f4c1e7d95d035240cabd4998026e9c778f14c0bf745070f7510ca14e5af33"
 ],
 "3431": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/check_sup.txt",
  "702da5bd4c0b9758609b5180c04ba7e01bd91421446fef4a53cd783e79dfe7cc"
 ],
 "3437": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/HANDOFF_SUP_OPEN.md",
  "9a5c8e4998f2eaf6c33c9c48241c20c6a5525538bfaaf92ffd5b957a7ba2a473"
 ],
 "3478": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/gate_j.py",
  "2d14abf45f9c076c2be93a2bf0c83c5e59e962bb02113cdf42039a28fbcfbf16"
 ],
 "3479": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/pages_j.js",
  "ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d"
 ],
 "3492": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/session_j.json",
  "0321575d709a0026c1c5796f493047153726f9c4742d7d418798d114d5a651ff"
 ],
 "3493": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/audit_jk.py",
  "bca4ccdfd7cab9acea7b4765451a495ef1b9c624d19d13108078ff8638ce6a72"
 ],
 "3494": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/audit_jk.txt",
  "5e369b007701bee7f7a1559da8838271c00542256cda7e01d63f4f2b2a9ad4ce"
 ],
 "3495": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/premises_jk.tsv",
  "98ce810a9ef527d394b9777ee314d3cdc91dd75d6d518f40ad8ac61f6f0f34ed"
 ],
 "3500": [
  "cl_mainline_coord_resume_20261226/takeover/P12_METER_FIRST_29K.md",
  "2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f"
 ],
 "3501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_METER_FIRST_29K.txt",
  "6f541b36c76c5953641397975a030a6af2b72811266b241cbe7fa126c7277362"
 ],
 "3502": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_29k.json",
  "d71214c20a86139a0b73eda26b78e827433fad3a6558225b796c2f2967587d9f"
 ],
 "3503": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/HANDOFF_AB_FIXED_29J.md",
  "36ed61218e2ae4b8881c80e39a3a42c8aa2c65b9afea10ad2230e21ea6409c64"
 ],
 "3504": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/AB_29J_STAGE.tsv",
  "3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776"
 ],
 "3505": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/zero_k.py",
  "87d5446c01db4b1d9d7aa82d06eed707661b50c5e8a721545e7ad6998139801f"
 ],
 "3506": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/zero_k.txt",
  "dcbd5e64114bff82e4257a0e7b210b79411e04b74911039146157fae3dde6c91"
 ],
 "3507": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/autobot_i.py",
  "a6b853f4e3b3030055d6302f7638fe6a9cca3e8e608aa96d6511f68ab1d6682f"
 ],
 "3508": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/deps_next.tsv",
  "4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01"
 ],
 "3509": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/worker_ab_29j.py",
  "92250e76597923fbf8649d81b53c5066b4c2315b2d21dae6d1fef65bf0a84ff3"
 ],
 "3510": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/autobot_actions_29i.py",
  "96b31e4d3e78b380c98e68c8386c9c937c91ac057f3bd6ab97263b5f962af2b0"
 ],
 "3511": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_c436_owner_r2.py",
  "3ccc6ddeeadb747d71d5ba6b535a7b470cb40fac82cd10ec8280fa43f99e26c3"
 ],
 "3512": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_source_29i_r2.py",
  "d1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065"
 ],
 "3514": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/linux_k.py",
  "4d1327866180ab46d66f66fb320d752054b31e6cbb6c22ac7d33bb81d46cb23e"
 ],
 "3515": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/linux_k.txt",
  "145f2bed94107f693c17b6629a818b6a7c7c892f5d9dec85dec077a4a62ecf03"
 ],
 "3516": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/closure_k.py",
  "97e3231cb97909ebbb286f6f411f772f2a101750e81c1cbedc948846e7411317"
 ],
 "3517": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/closure_k.txt",
  "5881db6d02fe29ca02908a0809f933ea8f665540a8224635e966573760484efe"
 ],
 "3518": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/gate_meter_k.txt",
  "a5af0682b95b1d7d5736f9f7d896bfc404c044b793b003d889d791563c47afc2"
 ],
 "3519": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "3520": [
  "cl_mainline_coord_resume_20261226/takeover/ab_evidence29k/records/first.txt",
  "3e177851e9ba18b6ed323996f39c0c97c15369270e757252c956a4ef64675051"
 ],
 "3521": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/HANDOFF_METER_29K.md",
  "6ab4b75c25e48d3c0ab222e8e9c9112fb79ed36abae35398ee610a074c85a0db"
 ],
 "3522": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/CLAIMS_HANDOFF_METER_29K.txt",
  "cbfcec855ecb2efcab7eb6ded42ad38f551ec572fbe9457631f2e616c5eb607e"
 ],
 "3523": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/zero_cite_k.txt",
  "af5fbf01e23bc371f7fea7f355976355cc00fe43fe6c70c890acdbaf004791b2"
 ],
 "3524": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/zero_cite_k.py",
  "2e40ffff1df3b984a95db9e786876b7ef6f01556daa6dec2f48c57c9a0ceca68"
 ],
 "3525": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/citation_scope_k.txt",
  "1eda28f048fa5431e5618c6dd2584116451cfae52018368b40cd8ccf60a9976e"
 ],
 "3526": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/HANDOFF_METER_29K_r2.md",
  "50ca4b371fc85ae4cf8ce9a72a21f8c95896c55fc458df88db5589a28cbddb6c"
 ],
 "3527": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/diff_cite_k.py",
  "d800f3e7379cf86467840f7c59105b1a9bac19d818b1a7b4c896293f3578cb4a"
 ],
 "3528": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/diff_cite_k.txt",
  "b3d3cf5a1d44d066ffed994d4ddd0e8ebd5cf2b734fa699d9245d6af3921c7cc"
 ],
 "3529": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/CLAIMS_HANDOFF_METER_29K_r2.txt",
  "f5e54b36a8db40f6cc30e1e5565b4dfc73a45c2bab3d435479ede8f552686a7a"
 ],
 "3530": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/gate_cite_k.txt",
  "b51911e4c8fe46784515c6b94adc6d3e951b7ff846883bc7c551e156b0712376"
 ],
 "3531": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/session_cite_k.json",
  "424e1b4fe2a6bb345815f47e57f414b31858fef6e50c76d4224c62ced5c43081"
 ],
 "3532": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/gate_j.py",
  "2d14abf45f9c076c2be93a2bf0c83c5e59e962bb02113cdf42039a28fbcfbf16"
 ]
}
def raw(i):
    f,h=ref[str(i)]
    return read(T/f,h)
rec=json.loads('\n'.join(raw(3531)))
ck('Codex own thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('revision turn',rec['turns'],['01a2bfc6-2302-76a3-a45c-738327f7efb2'])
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
            if not (path.is_relative_to(D) or path.is_relative_to(D.parent/'29k')) or kind not in ('add','update'):outside.append(i)
            edits+=1
            print('file',i,it['id'],kind,path.relative_to(T))
ck('nonzero or incomplete shell commands',other,[])
ck('no draft edits',changes,[])
ck('destructive or remote matches',bad,[])
ck('other patch or unguarded output',outside,[])
print('events',len(items),'commands',cmds,'additions',edits-len(changes),'draft edits',len(changes))



bindings=set(re.findall(r'^C(\d+) \| sha \| ', '\n'.join(raw(3526)),re.M))
ck('count of bound sources',len(bindings),44)
ck('new gate record',raw(3529)[-1],'RESULT: PASS')
print('coverage: this one Codex turn to session snapshot, actual shell and file events; original signed dependency list for gate internals')
print('unmatched tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}))
print('not covered: other threads, runtime internals, V8 and commands after snapshot')
out=['id\trole\tsource\tpath\tsha256']
for key,(p,h) in ref.items():
    i=int(key)
    if i in (3295,3296,3478,3479,3493,3505,3514,3516,3524,3527,3532):role='工具'
    elif i in (3518,3521,3522,3525):role='前提 K1 首次拒件与修订范围'
    elif i in (3523,3519,3500,3501,3506,3526,3528,3529,3530):role='前提 K1 引证及本次交付'
    elif i==3520:role='前提 K2 限索引静态来源'
    elif i in (3492,3494,3495,3531):role='前提 K4 扫描'
    elif i in (3202,3203,3502):role='背景'
    else:role='前提 K1–3 沿原件'
    origin='event' if Path(p).name in opened else 'script/binding'
    out.append('\t'.join([key,role,origin,p,h]))
for p,role in [(Path(__file__),'工具'),(R/'audit_cite_k.txt','前提 K4'),(R/'premises_cite_k.tsv','前提 K4')]:
    out.append('\t'.join(['tail',role,'after snapshot, local scan and outputs',str(p.relative_to(T)),'see scan receipt']))
p=R/'premises_cite_k.tsv'
with p.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')
