from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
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
ref={
 "13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1611": [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 "1617": [
  "cl1329_keyan11/b2_1226/pc_handover_1226_01/B3_CROSSWALK_20261226.md",
  "e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0"
 ],
 "1619": [
  "cl1329_keyan11/b2_1226/b2_item4_03.py",
  "890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"
 ],
 "1624": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "1626": [
  "cl1329_keyan11/four_tables_28g/old_g.py",
  "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
 ],
 "1630": [
  "cl1329_keyan11/b2_1226/null_core.py",
  "0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6"
 ],
 "1641": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "1714": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1909": [
  "cl1329_keyan11/aux_28i/HANDOFF_AUX_I.md",
  "5afef24b5a29abb6bb25f7730c3203d7fab1f8c1a0ac986c2a71339dc10a6479"
 ],
 "1937": [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 "1938": [
  "cl1329_keyan11/aux_nd_28j/menu_j.py",
  "17f9857c05ecc3365e583967a4f02e6e919bfa9dcd122ca3079189fb4b6f9245"
 ],
 "1939": [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 "1943": [
  "cl1329_keyan11/aux_nd_28j/verify_j.py",
  "1dcb30894b6dbbb07a46c79a4f59f94ce128cad4578fd01646ad96942cfdff1f"
 ],
 "1944": [
  "cl1329_keyan11/aux_nd_28j/PLAN_J.md",
  "3531bdaa54d6d9f16676895649eaae41fc743bfb797928aaa0c27a7f0cb060ef"
 ],
 "1947": [
  "cl1329_keyan11/aux_nd_28j/records/A24_j.txt",
  "778395337e7747e267116dbcdde054c668f951039a17c15b3da11c9251f72b65"
 ],
 "1951": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_REGISTER_20261228_r3.md",
  "7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001"
 ],
 "2060": [
  "cl1329_keyan11/deep_1225/sec4/deep_sec4_01.py",
  "e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0"
 ],
 "2062": [
  "cl1329_keyan11/b2_1226/pc_fields_four_1227/HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md",
  "23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358"
 ],
 "2071": [
  "cl1329_keyan11/b2_1226/null_table_01.py",
  "44b3b87b8cd0a2b23680a710fb2ebbfee2d09cadc15e4ec1e389c6af76b736f2"
 ],
 "2402": [
  "cl1329_keyan11/aux_nd_28j/HANDOFF_AUX_J.md",
  "e6d922ce71adf87c66e7320abb1881dc3cd505bc5895b4001591611b5491161f"
 ],
 "2403": [
  "cl1329_keyan11/aux_nd_28j/CLAIMS_HANDOFF_AUX_J.txt",
  "3b75710c68dfb4638399eb5953ee19fea52725a2b6336638166e8a88d181b52f"
 ],
 "2441": [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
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
 "3725": [
  "cl1329_keyan11/aux_29l/HANDOFF_AUX_29L.md",
  "c1292364f0785df010202dbb9020ab2b2493ced033ed74c9f234f32a01195cbd"
 ],
 "3726": [
  "cl1329_keyan11/aux_29l/CLAIMS_HANDOFF_AUX_29L.txt",
  "701ddb8f9a5e09a2a745e4e4c368ecc947928c30c7cd2172d29586fc5060bde0"
 ],
 "3800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "3980": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A24_29M.md",
  "2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27"
 ],
 "3981": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A24_29M.txt",
  "48fbedf4fba0b85f6bf272e79822a31501813c034225a775cea36aa6e22ad7d4"
 ],
 "3982": [
  "cl1329_keyan11/aux_29l_site/zero_a24_m.py",
  "d2f50789c2dfcebb2f020fe611dd141aaa71a4c1e1450c2bfaf8a7094d28aa8d"
 ],
 "3983": [
  "cl1329_keyan11/aux_29l_site/records/zero_a24_m.txt",
  "f3d751ad77f87eb258d4fa862906a2aa288a73c2bedf681beb90e2393cd839f2"
 ],
 "3984": [
  "cl1329_keyan11/aux_29m_a24/basis_a24_m.py",
  "be9cf64ff7526e6f755fd36205714189c2dc07e7bdf4a3799dc4b80b884fe5ae"
 ],
 "3985": [
  "cl1329_keyan11/aux_29m_a24/records/basis_a24_m.txt",
  "b922a53b78fe7948c8076bcbecf1cae7821c4d19a35808cad82b23e0ead18232"
 ],
 "3986": [
  "cl1329_keyan11/aux_29m_a24/sources_a24_m.py",
  "67fce571086669f19fb2a7d0134674499cf677b6a16de8408019e4c81f1ee7ff"
 ],
 "3987": [
  "cl1329_keyan11/aux_29m_a24/records/sources_a24_m.txt",
  "c8e8416b6a558a6b04f946d38be673f64a4ffc257cb21584678cea7545304ec8"
 ],
 "3988": [
  "cl1329_keyan11/aux_29m_a24/a24_m.py",
  "ad0811a118e97030bc5a90d8bb6abd40abd9934eb6346adf2031dc7cf48e7702"
 ],
 "3989": [
  "cl1329_keyan11/aux_29m_a24/verify_a24_m.py",
  "1ce7bf963fd833ed49b458135ce92aa1d202801fd37a8d11ac4865082644f601"
 ],
 "3990": [
  "cl1329_keyan11/aux_29m_a24/gate_a24_m.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "3991": [
  "cl1329_keyan11/aux_29m_a24/PLAN_A24_M.md",
  "c41e2b7025b3c2ba7159319145f4680ec43243cf9961d42c8cf69901faa9bee6"
 ],
 "3992": [
  "cl1329_keyan11/aux_29m_a24/CLAIMS_PLAN_A24_M.txt",
  "54544134bf265949a3369c9203c1dd5ad30cce49293942814752dd04c45591c6"
 ],
 "3993": [
  "cl1329_keyan11/aux_29m_a24/records/gate_plan_a24_m.txt",
  "bfb148f17f415b5b679f16c64289e065478a7411d2f40bd01c18badc8efb3557"
 ],
 "3994": [
  "cl1329_keyan11/aux_29m_a24/records/verify_a24_m.txt",
  "4eac2743e023fef5c2193e61d9b2b03dd64b252b8d03cbce0cacc6337cfa81a7"
 ],
 "3995": [
  "cl1329_keyan11/aux_29m_a24/records/session_a24.json",
  "6c70aef5f4efa41bdef43529b16c65ac1b3a9bc9df971f2f4c7e21cbef9f9cba"
 ],
 "5100": [
  "cl_mainline_coord_resume_20261226/takeover/ORDER_SEPARATE_CELLS_29C.md",
  "017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0"
 ],
 "5117": [
  "cl1329_keyan11/aux_nd_28k_pass/HANDOFF_ONE_PASS_K.md",
  "174de5cf03d9abcbec5c83a5b077b5554be10ee0222b1678413ad44925d6f483"
 ],
 "5119": [
  "cl1329_keyan11/aux_nd_28k/HANDOFF_AUX_K.md",
  "bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec"
 ],
 "5123": [
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 "5160": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "5251": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "5307": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/autobot_projection_29l.py",
  "2f72545e64663eeb69f93cd0dd532649835b7266d2ccf6fa6cc3416862384853"
 ],
 "5410": [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ],
 "5411": [
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ],
 "5415": [
  "cl1329_keyan11/aux_29l_site/old_draw.py",
  "019c2de0b15346aac955d8850ade533d8d8c44fb93b6f2c3577f4485adca927f"
 ],
 "5517": [
  "cl_mainline_coord_resume_20261226/takeover/records/check_ND_29L.txt",
  "3dca6548693a383616660e2799b7b62a6fa5e9d13f217bbff46e2a5ebb628a7c"
 ],
 "5607": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/site_ab.py",
  "22e603e4e037ad7ee98e054d83aaa9bd96abce74a4f86d695a3da1e8cd006f50"
 ],
 "5611": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/remaining/bridge_ab29l.py",
  "d2fc05134905bbe498e3085dd8f3040d41c380be3956012a76ad52935d500367"
 ],
 "5635": [
  "cl1328_wf_origin/aux_29l_envelope/site_wf01.py",
  "1de067d9a45b60fc680cc9f8c3720bbba7daa48ebabab7f7681f1812287f0303"
 ],
 "5639": [
  "cl1328_wf_origin/aux_29l/site_only/wf_site_l.py",
  "5ba2a6f2fe33ebab2c5c97909bfec1ff220b8709ab43d94fa259f96c66843008"
 ],
 "5666": [
  "cl_mainline_coord_resume_20261226/takeover/records/review_dev08_and_AB_29m.txt",
  "482db70c123eeaccd7a3b7709769ce527875b9572ef6a5fe2c336a8d6908575c"
 ],
 "5697": [
  "cl_mainline_coord_resume_20261226/takeover/records/check_wf_store_29m.txt",
  "680ed58314c52ebbf3880d8006e53a26812fb2b80c806525506906e512f4af2d"
 ],
 "5716": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_35_ASSIGNMENTS_28K_r2.md",
  "5fdbcc2c990d30cce114ba1006cef88a6573d3bf27b53888c217cb27a3af9b5a"
 ],
 "5717": [
  "cl_mainline_coord_resume_20261226/takeover/records/pending_owner_28k.json",
  "1f53cae4ea945fb06bc9c6abdf1c7b45231a1005338c7403da5c5e0545192172"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,json,re
rec=json.loads('\n'.join(raw(3995)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c015-e40d-7282-b469-f53b7c7a4e0b'])
ck('collector',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
p=rec['pages']
ck('oldest',p[-1]['more'],None)
ck('joins',all(x['more']==y['q']['itemCursor'] for x,y in zip(p,p[1:])),True)
ck('turn binding',all(x['tid']==rec['turns'][0] for x in p),True)
all_items=[it for page in p[::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('unique events',len(set(x['id'] for x in all_items)),len(all_items))
ranges=[[122,176],[376,0]]
print('source',rec['source'],'pages',len(p),'scope (1-based inclusive)',ranges)
rx=r'(?i)(?<![\w.-])(?:rm|unlink|del|erase|rmdir|rd|mv|ren|kill|format|scp|sftp|ssh|netsh|ssh_log\.py|sudo|curl|wget|rsync|robocopy|taskkill|wsl|Start-Job|Copy-Item|Set-Acl|Set-Item|Stop-Job|Clear-Item|Remove-ItemProperty|Remove-Item|Rename-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Start-Process|Invoke-WebRequest|Invoke-RestMethod|Invoke-Command|git\s+(?:clean|reset|push|checkout|restore))(?![\w.-])'
opened=set()
rc=[]; other=[]; bad=[]; edits=cmds=0
for i,it in enumerate(all_items,1):
    if not any(start<=i<=(stop or len(all_items)) for start,stop in ranges):continue
    if it['type']=='fileChange':
        for change in it['changes']:
            edits+=1
            name=Path(change['path'])
            kind=change['kind']['type']
            if kind!='add' or it['status']!='completed' or not any(name==T/path for path,_ in ref.values()):other.append((i,kind))
            print('patch',i,it['id'],kind,it['status'],name.relative_to(T))
            opened.add(name.name)
        continue
    cmds+=1
    cmd=it['command'].split(' -Command ',1)[-1]
    matches=re.findall(rx,cmd)
    if matches:bad.append((i,matches))
    if it['exitCode']!=0 or it['status']!='completed':rc.append([i,it['exitCode']])
    if 'Out-File' in cmd and ('-NoClobber' not in cmd or 'records/' not in cmd):other.append((i,'output'))
    hits=sorted(set(re.findall(r'[\w./-]+\.(?:txt|py|md|js|json|sh|tsv|diff)\b',cmd)))
    opened.update(Path(z).name for z in hits)
    print('cmd',i,it['id'],it['exitCode'],hits,matches)
print('scanner totals',cmds,'commands',edits,'additions','expected local only')
ck('observed prior raw nonzero commands by index',rc,[])
ck('destructive or external matches',bad,[])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))
for k,(path,h) in ref.items():
    i=int(k)
    if i in (13,27,1800,3800,5100,5117,5119,5160,5517,5666,5697,5716,5717,3980,3981,3983,3985):role='前提 A1'
    elif i in (3479,3295,3296,3982,3984,3986,3990):role='工具'
    elif i in (1943,1947,3989,3991,3992,3993,3994):role='前提 A3'
    elif i==3995:role='前提 A4'
    elif i in (1951,1944,1909,2062,1714):role='背景' if i!=1714 else '前提 A2'
    else:role='前提 A2'
    put(k,role,'event or patch' if Path(path).name in opened else 'bound dependency or basis',path,h)
for line in raw(27):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 A1','release','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
q=raw(3994)
ck('route count',sum(' direct observed ' in l for l in q),6)
ck('cross-route count',sum('same two routes observed' in l for l in q),3)
ck('single-field rejects',sum(l.startswith('single edit ') for l in q),23)
ck('lock winner',sum(l.startswith('locked row changes both sides observed') for l in q),1)
print('Local only. Separate 29N scope not included in A24. No wrapper, remote reads or other sessions.')
for name,kind in [(Path(__file__).name,'工具'),('records/audit_a24.txt','前提 A4'),('records/premises_audit_a24.tsv','前提 A4'),('HANDOFF_A24_M.md','背景'),('CLAIMS_HANDOFF_A24_M.txt','工具'),('records/gate_audit_a24.txt','工具')]:
    put('tail',kind,'local only after capture',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises_audit_a24.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('RESULT: PASS')
