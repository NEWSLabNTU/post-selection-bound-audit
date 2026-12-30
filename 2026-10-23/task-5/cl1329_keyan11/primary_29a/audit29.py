from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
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
 "12": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/records/first16.txt",
  "6f04ac5ec8c1171bb91adaa6f825c3cbe0636665745acc9f4e77d5c6cab4978f"
 ],
 "16": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "17": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/account16.py",
  "0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde"
 ],
 "18": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/PLAN_R16.tsv",
  "bff20f9d4651d4e005b12690642d667ed84628bdc33cbb00be2cec1c590d9097"
 ],
 "26": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/readback16_28b.py",
  "5535412e5da8d36a86773f0a2a9f3f756e8baf85829f0c6a3072512eb52dc9a8"
 ],
 "181": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md",
  "7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"
 ],
 "182": [
  "cl_mainline_second_use_20261226/CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES_2.txt",
  "67e0d7dfcb7715bbca183bcd62c2c340880c590f858e6a301082b1884bff4d19"
 ],
 "183": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md",
  "5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"
 ],
 "184": [
  "cl_mainline_second_use_20261226/CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE_2.txt",
  "e4663a781b901d67d912201393b9bcbcae95a990be70c26bdead8edcd4a28d60"
 ],
 "185": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
  "437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"
 ],
 "186": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md",
  "a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6"
 ],
 "187": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md",
  "f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"
 ],
 "260": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/HANDOFF_R16_READBACK_28B.md",
  "86b3d938cb804694a9056680b9b2d4c5aa17379eceec990539fdf56c2db6f402"
 ],
 "261": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/CLAIMS_HANDOFF_R16_READBACK_28B.txt",
  "95889251ba879b5a09e03d12553b38524dd509b5a422d328935b8f57456bb3af"
 ],
 "500": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 "503": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/run28c.py",
  "3f9317482255ece0fb6b71f9e0860e4c5c5b529425bede9ceed924e30c28f7df"
 ],
 "520": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/HANDOFF_STUDENT_28C.md",
  "f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975"
 ],
 "521": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/CLAIMS_HANDOFF_STUDENT_28C.txt",
  "8aa1993f31c7694e78311f8883d9d9df994e6977994701e2bb19d064097b9c69"
 ],
 "1611": [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 "1624": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "2900": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29A_r2.md",
  "d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046"
 ],
 "2901": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29A_r2.txt",
  "1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c"
 ],
 "2902": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "2903": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md",
  "a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b"
 ],
 "2904": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md",
  "12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d"
 ],
 "2905": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_STUDENT_AND_AUX_28C.md",
  "a2d34fd0f0811bbeeb856e3ebdc9d4ab760c3852f95d787fa771aa0dbf172f73"
 ],
 "2906": [
  "cl1329_keyan11/primary_29a/zero_main.py",
  "dd72ce46f76a0994971b3d93816d59d60ed2c0adecb5fb5ff6ca94d16d835524"
 ],
 "2907": [
  "cl1329_keyan11/primary_29a/records/zero_main.txt",
  "de3baf350fce7b6ef128eb10a78ade35e1418a441df508eaaeb5ef0cfa1cc573"
 ],
 "2908": [
  "cl1329_keyan11/primary_29a/sources29.py",
  "8a8ea28dab3c5f49767e187cd4c3d322342652d8f439d2610639a307df717191"
 ],
 "2909": [
  "cl1329_keyan11/primary_29a/records/sources29.txt",
  "d7b54545f7569bc2982238d9f56c1f90286c661123f88ec60db5561341ce6315"
 ],
 "2910": [
  "cl1329_keyan11/primary_29a/entry29.py",
  "8c1dddf6395d78e0e123c45c42d57f4f5b51b52392ec366e82698d4394d8ea41"
 ],
 "2911": [
  "cl1329_keyan11/primary_29a/records/entry29.txt",
  "6a526663a3c72d413a58713eefd967dc6fb2bc6c9f0712c7c56040fbb4e902aa"
 ],
 "2912": [
  "cl1329_keyan11/primary_29a/ports29.py",
  "b1d882fd5fa8363d1e39993145a2f30e9f945868495686b04ee815eb6b55632d"
 ],
 "2913": [
  "cl1329_keyan11/primary_29a/records/ports29.txt",
  "58c7352ea36368f7c76fbe44eb180f31e730a32e0f839a0ac7a0c51537b4d2a5"
 ],
 "2914": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/launch16.py",
  "8df6b5f3b6a0f9e317adf9f591c0ac17907449570ba004c0b9da455ea196a861"
 ],
 "2915": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/accept16.py",
  "2c512d7752283bfae11fa8337933849d9b1556e276b6f4744d156acb266ec484"
 ],
 "2916": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "2917": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/oracle16.py",
  "e39ec44a650abb231fb5b3dba0d3de2b9866f98c0fcd8ce78e74aea54558e791"
 ],
 "2918": [
  "cl1329_keyan11/primary_29a/contract29.py",
  "8ba019a4569947a114584bbba27e079919bbca5a27fd9a0618d54696b293e237"
 ],
 "2919": [
  "cl1329_keyan11/primary_29a/records/contract29.txt",
  "3e45a7209e3f1bf6c7f46ec6f00f092274d9827e18ebac04145bc142267955ac"
 ],
 "2920": [
  "cl1329_keyan11/primary_29a/gate_k.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "2921": [
  "cl1329_keyan11/primary_29a/P12_INPUTS_29A.md",
  "10e9c5bf9da9fc44602617bacb4438ef0e27c9276fb61aaf9a3cf5699a2e968e"
 ],
 "2922": [
  "cl1329_keyan11/primary_29a/CLAIMS_P12_INPUTS_29A.txt",
  "963d419000d7c1b754c9a220e1b5c8aba86c94e24952fd58a8104a2da07e5106"
 ],
 "2923": [
  "cl1329_keyan11/primary_29a/records/gate_inputs29.txt",
  "78574f98952d91ac32d846e4855e2e7831d2987bf524148d2aefa31bab882ca3"
 ],
 "2924": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "2925": [
  "cl1329_keyan11/primary_29a/verify29.py",
  "d61deb92628e72b0b179e8173b4812b0f0810e9f5169da7ae8b85288de698ac3"
 ],
 "2926": [
  "cl1329_keyan11/primary_29a/PLAN_P12_29A.md",
  "0f011d99a4dd17b62f17d00df27a4a19d68444e8e3c64dc5bff2893460dc15ac"
 ],
 "2927": [
  "cl1329_keyan11/primary_29a/CLAIMS_PLAN_P12_29A.txt",
  "35a4583d39cb13e7034865a10ea249d72af421dafcb0751af3590e726db59b9e"
 ],
 "2928": [
  "cl1329_keyan11/primary_29a/records/gate_plan29.txt",
  "1425a145bee6f0df980fdc35aeb250c679d685fdeb48f2577fb3a547da2b1a81"
 ],
 "2929": [
  "cl1329_keyan11/primary_29a/records/verify29.txt",
  "5cabb53fbde40cbe5e60abb9bb1cd831b7d05b5e04e36d4de19f9b3c506452ec"
 ],
 "2930": [
  "cl1329_keyan11/primary_29a/records/draft_writer29.txt",
  "57320a5907cefc37e80d83ae5e9f9c92969541f6275206484f1cdd6990cc3bed"
 ],
 "2931": [
  "cl1329_keyan11/primary_29a/records/draft_first29.txt",
  "197b97684b323bdb688e46dbd725976fee5ad9c366ff4ad3af1772605fd1efbd"
 ],
 "2932": [
  "cl1329_keyan11/primary_29a/show_draft29.py",
  "08fb2b171905277f602ff4a2dbf0d89f56e42bdcc285723f37ec91ba656cbff2"
 ],
 "2933": [
  "cl1329_keyan11/primary_29a/records/show_draft29.txt",
  "740aa71a6fde5107e8a646b814039bc9dfccbe8fe6808dac8c9facae1a675a49"
 ],
 "2934": [
  "cl1329_keyan11/primary_29a/records/writer_reason29.txt",
  "9fc3d429adc58acc77db45eaa9cc32be11c130694a235b93c1544c11e81c278c"
 ],
 "2935": [
  "cl1329_keyan11/primary_29a/writer29_e1.js",
  "5418ff4f095f70b44ea0b4a9147cab8aeae828b5abeadcd24ad2c470a5bac39d"
 ],
 "2936": [
  "cl1329_keyan11/primary_29a/writer_diff29.py",
  "925171919f9a0dbe567896b208924cf23fb1f37dbb839294f8067921bdccc9ca"
 ],
 "2937": [
  "cl1329_keyan11/primary_29a/records/writer_diff29.txt",
  "f9810f5e730e937df35d7e0a6957160a1329c67aa36d2948ba53cb30ae3bbf6e"
 ],
 "2938": [
  "cl1329_keyan11/primary_29a/records/writer29_e1.txt",
  "6ab2ee786cde8f116c6b036d901a798a708679c5647d413da45287c119155f0b"
 ],
 "2939": [
  "cl1329_keyan11/primary_29a/pages29.js",
  "028e2d53015c37a0f88de3350de0d61d12ae09f83c42c7f67c88562b4277b355"
 ],
 "2940": [
  "cl1329_keyan11/primary_29a/records/session29.json",
  "3f92037fa626e68862be6b1d70af97059b36748ce3c0693e7bd6459d89376645"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json, re, ast
from collections import Counter
for name,h in [('research-core','2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2'),
               ('research-analysis','c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f')]:
    read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
    print('工具',name,h)
data=json.loads((R/'session29.json').read_text(encoding='utf-8-sig'))
ck('thread',data['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',data['turns'],['01a2bd6c-3637-7500-b0bc-5ca6cd7b1f27'])
ck('start',data['first'],data['turns'][0])
for when in ['before','after']:
    ck(when,data['collector'][when],ref['2939'][1])
items=[]
cursor={}
for page in data['pages']:
    ck('page',page['q'],cursor)
    ck('turn',page['tid'],data['first'])
    cursor={'itemCursor':page['more']}
    items=page['items']+items
ck('remaining',bool(cursor['itemCursor']),False)
print('Source',data['source'],'pages',len(data['pages']),'items',Counter(x['type'] for x in items))
events=[x for x in items if x['type'] in ('commandExecution','fileChange')]
ck('duplicate event ids',len(events)-len(set(x['id'] for x in events)),0)
unsafe=re.compile(r'(?i)(?:^|[\s;|&\x22\x27])(?:remove-item|remove-itemproperty|clear-content|set-content|move-item|rm|mv|rmdir|del|erase|rd|sudo|kill|taskkill|shutdown|stop-process|pkill|git\s+(?:clean|reset|push)|format-volume)(?=\s|$)')
direct=re.compile(r'(?i)(?:^|[\s;|&\x22\x27])(?:ssh|scp|sftp|rsync|curl|invoke-webrequest|invoke-restmethod|ssh_log.py)(?=\s|$)')
drafts=set(); frozen=False; bad=[]; networking=[]; trouble=[]; ran=[]
totals=Counter()
for i,x in enumerate(events,1):
    if x['type']=='fileChange':
        for c in x['changes']:
            path=Path(c['path'])
            print(i,'工具',x['id'],c['kind'],path,x['status'])
            totals['files']+=1
            kind=c['kind']['type']
            if D not in path.parents:bad.append(i)
            if kind=='update':
                if frozen or path not in drafts or path.name not in ('verify29.py','p12_bridge.py') or c['kind'].get('move_path'):bad.append(i)
            elif kind!='add':bad.append(i)
            if kind=='add':drafts.add(path)
            if path.name=='PLAN_P12_29A.md':frozen=True
            totals[kind]+=1
        continue
    cmd=x['command'].split(' -Command ',1)[-1]
    totals['commands']+=1
    print(i,'工具',x['id'],x['exitCode'],cmd)
    if unsafe.search(cmd):bad.append(i)
    if direct.search(cmd):networking.append(i)
    if x['exitCode']!=0:trouble.append((re.findall(r'python -B -X utf8 ([\w.]+)',cmd),x['exitCode']))
    ran+=re.findall(r'python -B -X utf8 ([\w.]+)',cmd)
print('observed',totals)
ck('destructive, out-of-scope changes',bad,[])
ck('direct connections',networking,[])


ck('shell failures',trouble,[])
ck('calls',Counter(ran),Counter(['zero_main.py','sources29.py','entry29.py','ports29.py','contract29.py','gate_k.py','show_draft29.py','writer_diff29.py','gate_k.py','verify29.py']))
ck('draft updates',totals['update'],0)
print('背景 脚本范本从本会话已持片段取用，旧版未执行。首错为 V8 文本生成调用，系统命令事件不含此项，另附 C2930 至 C2938。')
for k,(p,h) in ref.items():
    i=int(k)
    if i in (2902,2906,2908,2910,2912,2918,2920,2925,2932,2935,2936,2939):role='工具'
    elif i in (12,18,26,2917):role='背景 原合成范围'
    elif 2930<=i<=2938:role='前提 第4节 E 首次编辑错误与唯一更正'
    elif i==2940:role='前提 第4节 本轮会话底单'
    elif i in (2926,2927,2928,2929):role='前提 第3节 首次验收及开件证据'
    elif i in (1611,1624,16,17,2911,2913,2916,2919,2924):role='前提 第2节 原列与新投影'
    else:role='前提 第1节 第零步、既有范围和送批状态'
    print(role,'C'+k,p,h)
    ck('C'+k,hashlib.sha256((T/p).read_bytes()).hexdigest(),h)
rows=raw(2929)
for tag,n in [('PASS ',96),('REJECT ',10)]:
    ck(tag+' total',sum(s.startswith(tag) for s in rows),n)
ck('exit',rows[-1],'exit observed 0 expected 0')
for j,x in enumerate(rows,1):
    if x.startswith(('load event','origin ','during exercise','positive cases','REJECT ')):print('verify29',j,x)
for j,x in enumerate(raw(2924),1):
    if x.startswith('def '):print('entry',j,x)
for i in (2906,2908,2910,2912,2918,2920,2924,2925,2932,2936,16,2916):
    src=(T/ref[str(i)][0]).read_bytes()
    calls=[]
    for node in ast.walk(ast.parse(src)):
        if isinstance(node,ast.Call):
            op=getattr(node.func,'attr',getattr(node.func,'id',None))
            if op in {'unlink','rename','remove','rmdir','rmtree','kill','run','Popen','call','system','open','read_bytes','read_text','write_text','write_bytes','exec','eval','mkdir','import_module','__import__'}:
                calls.append((node.lineno,op))
    print('source operations',i,calls)
    ck('destructive operations '+str(i),[x for x in calls if x[1] in ('unlink','rename','rmdir','rmtree','kill','system','write_text','write_bytes')],[])
for f,h in [('commit_gate.py','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),('review_rules.py','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505')]:
    p=T/'cl958_reviewer_tools_v6/r3'/f
    print('工具',p)
    read(p,h)
rec=raw(2927)
ck('plan binding',rec[1],'draft sha256 after fill: '+ref['2926'][1])
ck('plan tail',rec[-1],'RESULT: PASS')
print('来源 Codex read_thread 本轮派发至取页，本会话命令、变更及事件元信息。原样见 records/session29.json。')
print('工具 取页后手补 pages29.js 后摘要与回读、records/session29.json 存档及摘要、audit29.py 新增和执行、records/audit29.txt 输出与回读。')
print('工具 终稿新增与散列 HANDOFF_P12_29A.md、gate_k.py 及绑定文证工具、相邻 CLAIMS_HANDOFF_P12_29A.txt 与 records/gate_end29.txt 由终稿文证另记。')
print('未覆盖 其他会话、系统进程、隐式库加载、V8 内部编辑。核验工具首错单列。本次无服务器命令和 SSH 行段。未核实物不据此宣称不存在，无应有而缺失的本轮指定文件。')
print('RESULT: PASS')
