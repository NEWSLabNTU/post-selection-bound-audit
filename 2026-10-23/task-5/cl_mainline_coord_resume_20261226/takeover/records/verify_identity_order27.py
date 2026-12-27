# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"1804":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],"1805":["cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.txt","8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c"],"1808":["cl1329_keyan11\\b2_1226\\pc_handover_1226_01\\STEP1_WOMD_R5_20261226.md","ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f"],"1809":["cl1329_keyan11\\b2_1226\\pc_handover_1226_01\\CLAIMS_STEP1_WOMD_R5_20261226.txt","783bea99242a19a63297bb0ef17e00c8b006c40123beafb26b8bb33c33a2619b"],"1816":["cl_mainline_coord_resume_20261226\\takeover\\CLOSE_CUSTODY_PC_20261227.md","b42f4407444af6473106ddd39dee520ed2a590001177a92d1b2a49475c3802fc"],"1817":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CLOSE_CUSTODY_PC_20261227.txt","2ad1e58f082c64b67cfc8de11421c87ae810a62750830d95941b4015104603a5"],"1855":["cl1329_keyan11\\b2_1226\\pc_fields_four_1227\\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md","23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358"],"1856":["cl1329_keyan11\\b2_1226\\pc_fields_four_1227\\CLAIMS_HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.txt","39404c34845d77ace4414c72caef5e519cef1f2461586b5843adeffce66f5285"],"1920":["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_WHAT_TO_CHECK_ON_241_20261227.md","130114aba0bf143a6da3e96c45cea22293b49af8b0803968f5d522f8f6ed7445"],"1921":["cl_mainline_second_use_20261226\\CLAIMS_NOTE_TO_COORDINATOR_WHAT_TO_CHECK_ON_241_20261227.txt","59542b74a661f0f2397a56abb2a6d22410b65604939c9e601cdbc10ff3434636"],"1922":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md","7cafeb8f3f482e7512023d9fbb2fd59216c3f5cbf84438187e42350af17cadce"],"1923":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.txt","9fcb59bc90e61c04508f47faaa55e2bb14d7a804ecdb5301419289777e75f4ba"],"1924":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_WOMD_IDENTITY_241_20261227.json","080f1740c6068cc827719a9fd4e2393820120b07aa7b16beb1525201be14e2db"],"1925":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"1926":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_DENSE_DONOR_OWNER_ONCE_20261226_r2.md","65937b8854798065cdb986002395a707dc227bd2370d8e7c83148db8485f3cd0"],"1927":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_DENSE_DONOR_OWNER_ONCE_20261226_r2.txt","334e721a6d514de786cecf6c87a5a94135427b21f223cd63e6d7f8f6474d3f57"]}
buf={}
for i,(f,h) in pins.items():
    b=Path(f).read_bytes()
    check(i,sha(b),h)
    buf[int(i)]=b
def lines(k):
    return buf[k].decode('utf-8-sig').strip().splitlines()
def rc(k):
    s=lines(k+1)
    check('receipt:'+str(k),s[1].split()[-1],pins[str(k)][1])
    check('result:'+str(k),s[-2:],['flags: 0','RESULT: PASS'])
def mark(i,l,term):
    check(str(i)+':'+str(l)+' '+term,term in buf[i].decode('utf-8-sig').splitlines()[l-1],True)
for i in [1920,1922,1855,1804,1808,1816,1926]:rc(i)
a=json.loads(buf[1924])
check('owner',a['userMessage'],'01a2b7bd-651c-71d0-8f3a-358da9a945d2')
q=json.loads(a['raw'].splitlines()[1])[0]
check('request',q['question'],"我建议做一次 241 只读核对。上次只授权本机清点，新便条第 5 行把接站决定留给你。是否授权我现在代转给统筹，由科研（11）按原权限安排？只查首读程序、账本、特征与折、配置和获准的身份摘要。含逐窗数或标签的文件只用既有凭据，不打开、不重算摘要。DenseTNT 由原保管人核，原停点不变。")
check('scope',q['answer'],'同意，代转这次只读核对')
for k,j,w in [(1920,5,'要不要接站由负责人批'),(1920,33,'首读私表'),(1920,35,'原受限账户'),(1804,88,'与首读私表逐窗相等'),(1804,147,'旧臂的重算只用来核对身份'),(1922,5,'四格五臂均缺证明整列位移已存'),(1855,47,'逐颗边界')]:
    mark(k,j,w)
check('audited wrapper',any(s.startswith('C17 | exec |') and s.endswith(pins['1925'][1]) for s in lines(1926)),True)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
