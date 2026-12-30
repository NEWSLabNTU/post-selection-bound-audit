"""29B, documentary comparison. Never resolve a path from a document.
No remote code, username lookup, file enumeration, registration lookup or log access.
"""
from pathlib import Path
import json,re,sys
from intake_b import checked,eq,receipt,t5,here
pins={
1: ["cl_mainline_coord_resume_20261226\\takeover\\ORDER_ONCE_BY_KEEPER_29B.md","54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647"],
4: ["cl_mainline_coord_resume_20261226\\takeover\\AUX_35_ASSIGNMENTS_28K_r2.md","5fdbcc2c990d30cce114ba1006cef88a6573d3bf27b53888c217cb27a3af9b5a"],
5: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\HANDOFF_MTR_WOMD_28K.md","a4d061e777454972ae0fb9055aa647aad9419813b510dfb15dca77e046720299"],
10: ["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],
11: ["cl_mainline_coord_resume_20261226\\takeover\\records\\pending_owner_28k.json","1f53cae4ea945fb06bc9c6abdf1c7b45231a1005338c7403da5c5e0545192172"],
12: ["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_AUX_28K_r2.md","af7014d38578c747a7ceea8d3ec8321b8ff21c32e8503ef8d1fe190586d74ec3"],
13: ["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_main_29.json","6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"],
16: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\HANDOFF_REMAINING_28.md","d37643b6cc2ae7125403743e227eafc393cc2e21a77853dbf5eae8e189a8fa8e"],
21: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\HANDOFF_MTR_WOMD_28J.md","5b389baf7aac62f156ac1bc5d0dbfcb969aa9bde6e07ca65ae2c094e5f3e0a46"],
23: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\ROOT_VERSION_HANDOFF_28.md","264f021164b08259ae0e468b570f5d454122164f715cb3c43b432dffc119fda3"],
25: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\RELAY_AND_PATH_28.md","3397e9f51d306ee42c98b30b1b5b9d532fad74633e8879cb1e5c55607dfe880f"],
27: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SPEED_FRONT_PC_20261228.md","0dcedb9d21d2bb6a8d97fdc9d06a8d9f288d56f26e560a5322a1dedd4d52f369"],
30: ["cl_mainline_coord_resume_20261226\\takeover\\CUSTODY_AND_ROOT_CONTINUE_20261228.md","20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b"],
31: ["cl_mainline_coord_resume_20261226\\takeover\\MT241_ISSUANCE_AND_CHECKPOINT_PC_20261228.md","029141929ed4619c60b17e59a42274c6a8c8a79ddd25872e3d2ec50a9c28ed7b"],
35: ["cl1347_coordinator_20261226\\HANDOVER_TO_CODEX_COORDINATOR_20261226.md","07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1"],
37: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\records\\authority_k.txt","c6941fc60e7f863fd540c6c2894bfef2151de26d2411908357dd267076439666"],
38: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md","104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec"],
40: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SCG_RESUME_ONCE_20261227.md","8a4594044deeb126e3df9505ced228d2c5c4fcde8966107406edeb8a1a9c29de"],
41: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_MAIN_AFTER_RESTORE_20261227.md","05d3dbb169471eb3abbff85e245c2414996c687bf017aafd8eed63d5ec70f35a"],
42: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\ACCEPTANCE_PLAN_PRE06_20261225_r2.md","26557dd4302e867a09a81175c7a36cdb563f3844d6b7f389b32b672332700c2d"],
43: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\records\\lineage_j.txt","0ca9a24f361494a6b5dc7d44106a6b79da113c4197427a14dbb8e0a8a314b67e"],
45: ["cl_mainline_coord_resume_20261226\\takeover\\MAIN_HELD_PC_CUSTODY_20261227.md","53ed20a56eb4de24d92f85c5bc4c9f5d313834550df036e2f014cd8c3073ac69"],
48: ["cl_mainline_mtr_correction_20261225\\NOTE_TO_MTR_SESSION_PRE06_RUN_20261225.md","6bcb8c2f654bd2a187722558e54892885fc997d4cc63b131eee23f96277a282c"],
49: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md","bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952"],
50: ["cl_mainline_threeway_20261226\\DECISION_LOCAL_ACL_20261226.md","3a3ff4b13b4ef384fbb3c44b427b5d7d28234ec9f521f1b7256c1652a3e9b7d7"],
51: ["cl1341_mtr_first_read_prep\\DISPATCH_MTR_FIRST_READ_PREP_20261223.md","8326dc288b175cd50c537676748637dddf7e7d9ce2b2678bb3fa7e0432c9a3ff"],
52: ["cl1341_mtr_first_read_prep\\SUPP01_MTR_FIRST_READ_PREP_20261223.md","49d8f150877d61a1c0415801ab58e069373f6b827f722f9c187c221a0f147c43"],
}

def line(i,n):
    return docs[i][n-1]

def term(i,n,text):
    eq('C%d L%d clause'%(i,n),text if text in line(i,n) else '<absent>',text)

def claim(i,n,key,kind='sha'):
    parts=line(i,n).split(' | ')
    eq(f'C{i} L{n} claim shape',len(parts),4)
    eq(f'C{i} L{n} label',parts[:2],[key,kind])
    eq(f'C{i} L{n} digest format',bool(re.fullmatch('[0-9a-f]{64}',parts[3])),True)
    return parts[2].replace('/','\\'),parts[3]

def xref(i,n,key,j):
    eq(f'C{i} L{n} -> C{j}',claim(i,n,key),('T5\\'+pins[j][0],pins[j][1]))

def member(n,name):
    m=re.fullmatch(re.escape(name)+r" observed= ([0-9a-f]{64}) expected= ([0-9a-f]{64})",line(43,n))
    eq(f'C43 L{n} stored pair',bool(m),True)
    obs,want=m.groups()
    eq(name+' archived',obs,want)
    return obs

def changed(h):
    return ('0' if h[0]!='0' else '1')+h[1:]

def clause_scope(source):
    task=re.search(r'MTR (WOMD|nuPlan)',source)
    return task.group(1) if task else None

def mainlog(s):
    # Compare the document's literal name without ever opening it.
    value=re.findall(r'\x60([^\x60]+[.]md)\x60',s)
    return value[0] if len(value)==1 else None

def scan_refs(title,ids,terms):
    print('DISCOVERY',title,'documents',len(ids),'expected=record candidate line numbers only, no presumption of existence')
    for i in ids:
        hit={}
        for key,pattern in terms.items():
            found=[j for j,v in enumerate(docs[i],1) if re.search(pattern,v,re.I)]
            if found:hit[key]=found
        print('inventory',title,'C'+str(i),'observed=',hit,'expected=unconstrained location report')

def inspect():
    user=json.loads('\n'.join(docs[13]))['user']
    eq('owner message',user['id'],'01a2bd66-d33a-77f1-852a-4f3a2413a5e7')
    for t in ['主线优先','同意按岗合并，各补一次','先 A19、A20、A21、A22、A16','停止追查','只缺签收手续']:
        eq('scope',t in user['content'][0]['text'],True)
    xref(12,51,'C3656',5)
    xref(12,87,'C3725',4)
    xref(12,95,'C3735',11)
    term(1,6,'A16 核 b02 发出号、部署、两方交接和余次')
    term(1,8,'无合法行政路径就直报')
    term(12,19,'三处引用为一份交班')
    term(4,48,'待 A16 原发出号、部署、双角色交接及余次')
    print('MAIN P06 | compare historical assignment and scope only')
    xref(49,210,'C03',51)
    xref(49,211,'C04',52)
    term(51,6,'收件：MTR WOMD（241）')
    term(51,85,'由你的会话写，不由程序写')
    term(49,191,'由我的会话写，程序不写')
    term(49,233,'由你的会话写，不由程序写')
    grant=mainlog(line(51,85))
    confirmation=mainlog(line(49,191))
    eq('two named records, equal literal',bool(grant) and confirmation==grant,True)
    eq('document scope',clause_scope(line(49,6)),clause_scope(line(51,6)))
    eq('scope of assignment',clause_scope(line(51,6)),'WOMD')
    eq('different key: nuPlan cannot inherit WOMD grant',
       clause_scope(line(49,6).replace('MTR WOMD','MTR nuPlan',1))==clause_scope(line(51,6)),False)
    wrapper=claim(45,19,'C920')
    for ref,at,label in ((41,100,'C920'),(40,177,'C1514')):
        eq(f'common tool reference only C{ref}',claim(ref,at,label,'exec')==wrapper,True)
    term(45,7,'不只当前用户可读')
    term(41,7,'普通日志只存请求、元信息和索引')
    term(40,14,'原始流只由原岗核，不扩给其他会话')
    scan_refs('P06',[1,4,5,10,12,35,40,41,45,49,50,51,52],
      {'specific':r'P06|nuPlan.{0,28}(?:保管|日志)|(?:保管|日志).{0,28}nuPlan',
       'keeper':r'(共用|共享|公共|统一)(访问|原口|调用|SSH)?日志|日志.{0,18}(?:负责|保管|权限|归属|移交|谁写)|(?:保管|负责).{0,12}日志'})
    print('A16 | 06-before order -> archived reader and producer, no material read')
    xref(38,161,'C01',48)
    xref(38,186,'C34',42)
    term(48,5,'收件：MTR WOMD（241）')
    term(48,15,'各走一颗（06）')
    term(48,16,'植入的一份')
    term(48,17,'不植入的一份')
    term(38,6,'这份不是放行')
    official,manifest=claim(48,33,'C02')
    eq('assembly file',official.split('\\')[-1],'PROGRAMS_MTR_WOMD_20261225_r3.json')
    eq('scope sentence mentions named revision',manifest[:8] in line(48,15),True)
    for num,k,label,name in [(92,119,'C70','read54.py'),(94,120,'C71','pre06_54.py')]:
        f,h=claim(21,k,label)
        eq(name+' name',f.split('\\')[-1],name)
        eq(name+' prior readback',member(num,name),h)
    pinpair=re.findall("PINNED = '([0-9a-f]{64})'",line(43,272))
    eq('order equals two stored template constants',pinpair,[manifest,manifest])
    eq('one different template digest',[changed(pinpair[0]),pinpair[1]]==[manifest,manifest],False)
    print('A16 | documentary candidate only')
    pack=[]
    for n in range(3):
        whole=claim(23,100+n,'C'+str(3340+n))
        part=claim(23,103+n,'C'+str(3343+n))
        eq('fragment claim across handoffs',part,claim(21,121+n,'C'+str(74+n)))
        pack.append(whole)
    chosen=member(96,'b02_45301.part')
    part=claim(23,103,'C3343')
    eq('design candidate archived fragment',chosen,part[1])
    eq('described full candidate basename',pack[0][0].split('\\')[-1],'b02_run_45301.sh')
    eq('single change from full to fragment digest',(pack[0][0],chosen)==pack[0],False)
    term(21,18,'只有 b02_45301.part 四处相符')
    term(23,17,'未证具体发出了哪份')
    term(23,18,'原域询证未发')
    term(25,24,'当前仍缺两造数批独立凭据')
    term(16,27,'原口未发')
    term(27,8,'不能先取投影后又取一次')
    term(30,11,'原诊断次数不续')
    term(31,7,'不得用同名替代全长与实际身份')
    term(37,101,'检查件和交接件各限一次')
    term(37,105,'仅读原植入行政独立副本一遍')
    term(37,106,'空白实件未开')
    # These are ordinary authorized text only. No following links into a log, product or table.
    scan_refs('A16',[1,4,5,12,16,21,23,25,27,30,31,35,38,40,41,42,48,49,51,52],
      {'ticket':r'b02|发出号|实发号|发件号|发出编号|部署号|原令号',
       'use':r'剩余次数|余次|两方交接|两角色交接|各限一次|各至多一次|次数不续',
       'document-type':r'DESIGN_ORDER_2|FILL_LOCK_20261225',
       'whole-claim':r'(?<![0-9a-f])(?:'+'|'.join(pair[1] for pair in pack)+r')(?![0-9a-f])'})
    print('Coverage restricted to named records. Findings about missing credentials require manual classification.')

if __name__=='__main__':
    me,plan,proof=sys.argv[1:]
    checked(Path(__file__),me)
    receipt(checked(here/'CLAIMS_PLAN_ORIGIN_29B_r2.txt',proof),plan)
    checked(here/'PLAN_ORIGIN_29B_r2.md',plan)
    docs={i:checked(t5/p,h).decode('utf-8-sig').splitlines() for i,(p,h) in pins.items()}
    print('Documents',len(docs))
    inspect()
    checked(Path(__file__),me)
    print('LOCAL DOCUMENTARY LINKS 29B PASS')
